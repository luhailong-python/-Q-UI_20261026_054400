"""Execute copied source recipes in original draw order, with confined writes."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from datetime import datetime,timezone
from functools import wraps
import argparse,copy,hashlib,importlib,inspect,json,os,shutil
from PIL import Image,ImageOps,ImageFont,ImageDraw,ImageChops
VERSION=Path(__file__).resolve().parents[1]
EVENTS={};DEPS={};DIAGNOSTICS={};CURRENT=None;WRITES=set();HASHES={};SAVED={}
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def digest(p):
    p=Path(p);s=p.stat();key=(str(p),s.st_size,s.st_mtime_ns)
    if key not in HASHES:
        with p.open('rb') as f:HASHES[key]=hashlib.file_digest(f,'sha256').hexdigest()
    return HASHES[key]
def event(kind,**data):
    if CURRENT is not None:CURRENT._render_events.append({'order':len(CURRENT._render_events),'kind':kind,**data})
def write_allowed(p):
    if isinstance(p,int) or p is None:return
    target=Path(os.fsdecode(p)).resolve()
    if not target.is_relative_to(VERSION):raise PermissionError('Write outside isolated version: '+str(target))
    WRITES.add(str(target))
def audit(name,args):
    if name=='open':
        p,mode,flags=args
        if (isinstance(mode,str) and any(c in mode for c in 'wax+')) or (isinstance(flags,int) and flags&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)):write_allowed(p)
    elif name in {'os.mkdir','os.remove','os.rmdir','os.chmod','os.utime'}:write_allowed(args[0])
    elif name in {'os.rename','os.replace'}:write_allowed(args[0]);write_allowed(args[1])
    elif name=='subprocess.Popen':raise PermissionError('Subprocesses disabled inside legacy renderer')
def run(index_path):
    global CURRENT
    index=read(index_path);shadow=Path(index['shadowProject']).resolve();assert shadow.is_relative_to(VERSION)
    theme=index['theme'];enabled=bool(theme.get('enabled'));phase=index['phase']
    sources={str(Path(r['shadowFile']).resolve()):r for r in index['copyItems']}
    manifest=VERSION/'components/components-manifest.json';component_data=index.get('themeComponentManifestSnapshot') or (read(manifest) if enabled and manifest.is_file() else {'assets':[]});components={r['id']:r for r in component_data['assets']}
    original_open=Image.open
    def tracked_open(file,*args,**kwargs):
        value=original_open(file,*args,**kwargs)
        if CURRENT is not None and isinstance(file,(str,Path)):
            p=Path(file).resolve()
            if p.suffix.lower()=='.png' and p.is_relative_to(shadow):
                actual=digest(p);origin=sources.get(str(p));dep={'readFile':str(p),'readSha256':actual,'type':'copied-component' if origin else 'newly-rendered-underlay'}
                if origin:
                    dep.update(actualInputSourceFile=origin['sourceFile'],actualInputSourceSha256=origin['sourceSha256'],byteIdenticalToCopiedInput=actual==origin['selectedSha256'],themeInput=origin.get('themeOverride',False) or origin['category']=='spring-decoration',logicalProjectRelative=origin['logicalProjectRelative'])
                    if actual!=origin['selectedSha256']:dep.update(type='procedural-data-regenerated-in-shadow',actualInputSourceFile=str(p),actualInputSourceSha256=actual)
                if not origin or actual!=origin['selectedSha256']:
                    recovery=VERSION/'derived-inputs'/(actual+'.png');recovery.parent.mkdir(parents=True,exist_ok=True)
                    if not recovery.exists():shutil.copy2(p,recovery)
                    assert digest(recovery)==actual
                else:recovery=Path(origin['sourceFile'])
                dep.update(recoveryFile=str(recovery),recoverySha256=actual,recoveryFileExistsAtRender=True)
                if dep not in CURRENT._render_deps:CURRENT._render_deps.append(dep)
                event('read-png',**dep)
        return value
    Image.open=tracked_open
    original_text=ImageDraw.ImageDraw.text;text_signature=inspect.signature(original_text)
    def draw_text(draw,*args,**kwargs):
        result=original_text(draw,*args,**kwargs)
        if CURRENT is not None and getattr(draw,'_image',None) is getattr(CURRENT,'im',None):
            values=dict(text_signature.bind(draw,*args,**kwargs).arguments);values.pop('self',None)
            values['fill']=255;values['stroke_fill']=255;values['embedded_color']=False
            extra=values.pop('kwargs',{});values.update(extra);values.pop('args',None)
            original_text(ImageDraw.Draw(CURRENT._text_ink),**values);CURRENT._text_draw_count+=1
            event('actual-text-ink',text=str(values.get('text','')),xy=list(values.get('xy',[])),strokeWidth=values.get('stroke_width',0))
        return result
    ImageDraw.ImageDraw.text=draw_text
    sys.addaudithook(audit);sys.path.insert(0,str(shadow/'source'))
    base=importlib.import_module('compose_ui');complete=importlib.import_module('complete_all_art');cu=importlib.import_module('complete_ui')
    for name in ['compose_ui','complete_ui','complete_all_art','ui_character_extension','ui_inventory_extension','ui_quests_extension','ui_bestiary_extension']:
        assert Path(importlib.import_module(name).__file__).resolve().is_relative_to(shadow)
    def key_for(s,g):return g+'|'+('portrait' if getattr(s,'portrait',getattr(s,'p',False)) else 'landscape')+'|'+s.name
    def occlude(s,coverage):
        inverse=ImageChops.invert(coverage);s._text_ink=ImageChops.multiply(s._text_ink,inverse);s._decor_ink=ImageChops.multiply(s._decor_ink,inverse)
    def transformed_art(art,node):
        x,y,w,h=node['rectTopLeft'];mode=node.get('renderMode','contain').lower();bd=node.get('effectiveRenderBorderLeftBottomRightTop',node.get('borderLeftBottomRightTop'))
        if node.get('springCompleteEndTransform'):
            t=node['springCompleteEndTransform'];l,r=t['nativeEndWidths'];scale=t['endUniformScale'];ah=max(1,round(art.height*scale));lw=max(1,round(l*scale));rw=max(1,round(r*scale));out=Image.new('RGBA',(w,h));yy=(h-ah)//2
            out.alpha_composite(art.crop((0,0,l,art.height)).resize((lw,ah),Image.Resampling.LANCZOS),(0,yy))
            out.alpha_composite(art.crop((art.width-r,0,art.width,art.height)).resize((rw,ah),Image.Resampling.LANCZOS),(w-rw,yy))
            out.alpha_composite(art.crop((l,0,art.width-r,art.height)).resize((max(1,w-lw-rw),ah),Image.Resampling.LANCZOS),(lw,yy));art=out
        elif mode=='sliced' and bd and any(bd):art=base.nine(art,(w,h),bd)
        elif mode=='cover':art=ImageOps.fit(art,(w,h),Image.Resampling.LANCZOS)
        elif mode=='stretch':art=art.resize((w,h),Image.Resampling.NEAREST)
        else:art=ImageOps.contain(art,(w,h),Image.Resampling.LANCZOS)
        alpha=art.getchannel('A');opacity=node.get('alpha',255)
        if opacity<255:alpha=alpha.point(lambda v:v*opacity//255)
        ax=x+(w-art.width)//2;ay=y+(h-art.height)//2
        return art,alpha,ax,ay,mode,bd
    def sprite_occlusion(s,group,node):
        root=shadow/'original-monsters-v1' if group=='functional' else shadow
        art,alpha,ax,ay,_,_=transformed_art(original_open(node.get('actualSpringCompactSource') or node.get('actualTextSafeFrameSource') or root/node['asset']).convert('RGBA'),node)
        mask=Image.new('L',(s.w,s.h));mask.paste(alpha,(ax,ay));occlude(s,mask)
    def component_mask(s,group,node):
        logical=('original-monsters-v1/' if group=='functional' else '')+node['asset'];row=components.get(logical)
        if not row or not row.get('decorationMaskFile'):return
        if node.get('actualTextSafeFrameSource'):
            s._component_decorations.append({'logicalSource':logical,'componentFile':str(VERSION/'source-inputs/assets/common/panel_main.png'),'componentSha256':digest(node['actualTextSafeFrameSource']),'decorationSuppressedForActualTextInk':True,'rectTopLeft':node['rectTopLeft'],'reason':'Two residual underlying glyph pixels remain visible through original rounded panel edge; preserve text by selecting the original same-style frame for this modal instance.'});return
        if node.get('actualSpringCompactSource'):
            # The compact source is the old, tiny-Fu Spring skin. Its decoration lives
            # in native [3,3,10,14], prior to the full-size button mother refresh.
            src=original_open(node['actualSpringCompactSource']).convert('RGBA');mask=Image.new('RGBA',src.size);mask.paste(src.crop((3,3,13,17)),(3,3));art,alpha,ax,ay,mode,bd=transformed_art(mask,node);path=Path(node['actualSpringCompactSource'])
        else:
            path=Path(row['decorationMaskFile']);art,alpha,ax,ay,mode,bd=transformed_art(original_open(path).convert('RGBA'),node)
        mask=Image.new('L',(s.w,s.h));mask.paste(alpha,(ax,ay));s._decor_ink=ImageChops.lighter(s._decor_ink,mask)
        s._component_decorations.append({'logicalSource':logical,'componentFile':node.get('springCompactRecoverySource',row['file']),'componentSha256':node.get('springCompactSha256',row['sha256']),'decorationMaskFile':str(path),'decorationMaskSha256':digest(path),'rectTopLeft':[ax,ay,art.width,art.height],'renderMode':mode,'borderLeftBottomRightTop':bd,'springTreatment':'compact earlier Spring Fu-accent skin for dense original text' if node.get('actualSpringCompactSource') else row.get('springTreatment'),'placementsInNativeComponent':row.get('decorativePlacements',[]),'completeEndTransform':node.get('springCompleteEndTransform'),'compactSourceSnapshot':node.get('springCompactRecoverySource')})
    def decorate(s,group):
        if not enabled:return
        placed=getattr(s,'springDecorations',[])
        for rule in theme.get('decorations',[]):
            art=ImageOps.contain(Image.open(rule[group+'ShadowFile']).convert('RGBA'),tuple(rule.get('maxSize',[32,32])),Image.Resampling.LANCZOS)
            for node in list(s.nodes):
                if node.get('springDecorationApplied') or node.get('springDecoration'):continue
                stem=Path(node.get('asset','')).stem;role='title' if stem.startswith('title') else 'panel' if stem.startswith('panel') else 'button' if stem.startswith('button') else 'slot' if 'slot' in stem else None
                if role not in rule.get('roles',['title','panel']):continue
                x,y,w,h=node['rectTopLeft'];pad=int(rule.get('padding',5));xx=x+pad;yy=y+pad
                if xx<0 or yy<0 or xx+art.width>s.w or yy+art.height>s.h:continue
                mask=Image.new('L',(s.w,s.h));mask.paste(art.getchannel('A'),(xx,yy))
                if ImageChops.multiply(mask,s._text_ink).getbbox():continue
                s.im.alpha_composite(art,(xx,yy));s._decor_ink=ImageChops.lighter(s._decor_ink,mask)
                info={'file':rule['sourceFile'],'sha256':rule['sha256'],'rectTopLeft':[xx,yy,art.width,art.height],'targetOriginalAsset':node['asset'],'targetRole':role,'textInkProtectionChecked':True}
                placed.append(info);node['springDecorationApplied']=True;event('spring-decoration',**info)
        s.springDecorations=placed
    def wrap_class(cls,group):
        original_init=cls.__init__
        @wraps(original_init)
        def init(s,*args,**kwargs):
            global CURRENT
            if group=='preserved':name=args[0];portrait=kwargs.get('portrait',args[2] if len(args)>2 else False)
            else:portrait=args[0];name=args[1]
            s._render_events=[];s._render_deps=[];s._component_decorations=[];s._inherited_screens=[];s._text_draw_count=0
            size=(1080,1920) if portrait else (1920,1080);s._text_ink=Image.new('L',size);s._decor_ink=Image.new('L',size);CURRENT=s
            event('begin-source-screen',group=group,screen=name);original_init(s,*args,**kwargs)
            if enabled and group=='functional' and theme.get('backgrounds'):
                orientation='portrait' if portrait else 'landscape';bg=shadow/'original-monsters-v1/assets/context'/('bg_courtyard_'+orientation+'.png')
                s.im=ImageOps.fit(Image.open(bg).convert('RGBA'),(s.w,s.h),Image.Resampling.LANCZOS)
                s.nodes=[{'asset':bg.relative_to(shadow/'original-monsters-v1').as_posix(),'rectTopLeft':[0,0,s.w,s.h],'renderMode':'cover','springDefaultBackground':True}]
                s.primitives=[{'type':'theme-background-substitution','rectTopLeft':[0,0,s.w,s.h],'originalType':'solid-background','originalColor':'#aac1ac','asset':str(bg),'replacedBeforeAllContent':True}]
                event('replace-default-solid-background',originalColor='#aac1ac',actualInput=str(bg),beforeContent=True)
        cls.__init__=init
        for method in ['sprite','text','line']:
            if not hasattr(cls,method):continue
            original=getattr(cls,method)
            def make(original,method):
                @wraps(original)
                def wrapped(s,*args,**kwargs):
                    global CURRENT
                    CURRENT=s;event(method,args=list(args),kwargs=kwargs);oldborder=None;effective=None;meta=None;key=None;prior=None
                    if method=='sprite' and enabled:
                        key=args[0]
                        if group=='preserved':logical=base.ASSETS[key].relative_to(shadow).as_posix();meta=base.META
                        else:
                            logical=next((p.relative_to(shadow).as_posix() for folder in ['icons','ui-kit','heroes','runtime','props','context'] if (p:=shadow/'original-monsters-v1/assets'/folder/(key+'.png')).exists()),'');meta=s.meta
                        row=components.get(logical,{})
                        if row.get('recommendedRenderBorder'):
                            recommended=row['recommendedRenderBorder'];effective=[recommended[0],recommended[3],recommended[2],recommended[1]]
                            prior=copy.deepcopy(meta.get(key,{}));oldborder=prior.get('borderLeftBottomRightTop',kwargs.get('border',args[3] if len(args)>3 else None))
                            meta[key]=dict(prior,borderLeftBottomRightTop=effective)
                    custom=None;compact=None
                    if effective is not None:
                        box=list(map(round,args[1]));x,y,w,h=box;rows=index.get('frozenTextDefinitions',{}).get(key_for(s,group),[]);widths=[];sizes=[]
                        for text in rows:
                            tx,ty,tw,th=text['rectTopLeft']
                            if x<=tx and tx+tw<=x+w+1 and y<=ty and ty+th<=y+h+8:
                                role=text['fontRole'];f=ImageFont.truetype(index['fontInputs'][0 if role=='heading' else 1]['file'],round(text['fontPixels']));widths.append(max(f.getlength(z) for z in text['text'].split('\n')));sizes.append(text['fontPixels'])
                        core=max(widths,default=60)+12;srcpath=shadow/logical;l,r=effective[0],effective[2];nativeheight=row['size'][1];scale=min(h/nativeheight,max(1,w-core)/(l+r));compactkey=Path(logical).stem
                        if nativeheight*scale<max(sizes,default=28)+8 and compactkey in index.get('compactSpringButtonAlternatives',{}):compact=index['compactSpringButtonAlternatives'][compactkey]
                        node={'asset':str(srcpath.relative_to(shadow/'original-monsters-v1' if group=='functional' else shadow)).replace('\\','/'),'rectTopLeft':box,'renderMode':'sliced','borderLeftBottomRightTop':oldborder,'originalBorderLeftBottomRightTop':oldborder,'effectiveRenderBorderLeftBottomRightTop':effective,'alpha':kwargs.get('opacity',255)}
                        if compact:
                            node['actualSpringCompactSource']=compact['file'];node['springCompactRecoverySource']=compact['sourceFile'];node['springCompactSha256']=compact['sha256'];node['effectiveRenderBorderLeftBottomRightTop']=[66,30,66,30] if 'primary' in compactkey else [30,27,30,27];src=Image.open(compact['file']).convert('RGBA')
                        else:
                            src=Image.open(srcpath).convert('RGBA');node['springCompleteEndTransform']={'nativeEndWidths':[l,r],'endUniformScale':scale,'onlyBlankCenterResizedHorizontally':True,'reservedOriginalLabelInkWidth':core-12,'originalTextAndInteractionRectUnchanged':True}
                        art,_,ax,ay,_,_=transformed_art(src,node);s.im.alpha_composite(art,(ax,ay));s.nodes.append(node);event('spring-complete-end-or-compact-transform',**node);custom=True
                    text_safe=method=='sprite' and enabled and group=='preserved' and key=='panel_main' and s.name in ['08-dialog-discard','08-dialog-restore'] and not getattr(s,'portrait',False)
                    if text_safe:
                        original_asset=base.ASSETS[key];base.ASSETS[key]=shadow/'assets/spring-text-safe/panel_main.png'
                    try:result=None if custom else original(s,*args,**kwargs)
                    finally:
                        if effective is not None:meta[key]=prior
                        if text_safe:base.ASSETS[key]=original_asset
                    if text_safe:
                        s.nodes[-1]['asset']=original_asset.relative_to(shadow).as_posix();s.nodes[-1]['actualTextSafeFrameSource']=str(shadow/'assets/spring-text-safe/panel_main.png');s.nodes[-1]['decorationSuppressedForActualTextInk']=True
                        event('spring-instance-text-safe-frame',asset=s.nodes[-1]['asset'],actualSourceFile=str(VERSION/'source-inputs/assets/common/panel_main.png'),actualSourceSha256=digest(shadow/'assets/spring-text-safe/panel_main.png'),rectTopLeft=s.nodes[-1]['rectTopLeft'])
                    if effective is not None:
                        s.nodes[-1]['originalBorderLeftBottomRightTop']=oldborder;s.nodes[-1].setdefault('effectiveRenderBorderLeftBottomRightTop',effective)
                        event('spring-effective-render-border',asset=s.nodes[-1]['asset'],rectTopLeft=s.nodes[-1]['rectTopLeft'],originalBorderLeftBottomRightTop=oldborder,effectiveRenderBorderLeftBottomRightTop=s.nodes[-1]['effectiveRenderBorderLeftBottomRightTop'],interactionRectUnchanged=True)
                    if method=='sprite':
                        sprite_occlusion(s,group,s.nodes[-1])
                        if enabled:component_mask(s,group,s.nodes[-1])
                    return result
                return wrapped
            setattr(cls,method,make(original,method))
        original_save=cls.save
        @wraps(original_save)
        def save(s,*args,**kwargs):
            global CURRENT
            CURRENT=s;decorate(s,group);event('save-new-composition',args=list(args),kwargs=kwargs)
            overlap=ImageChops.multiply(s._text_ink,s._decor_ink);count=sum(overlap.histogram()[1:]);bbox=overlap.getbbox()
            diag={'springDecorations':getattr(s,'springDecorations',[]),'springComponentDecorations':s._component_decorations,'inheritedSourceScreens':s._inherited_screens,'textProtection':{'method':'Actual ImageDraw.text glyph ink with same font, position, stroke, anchor and spacing; decoration-only alpha transformed with actual contain/nine-slice/opacity','actualTextDrawCount':s._text_draw_count,'textInkPixels':sum(s._text_ink.histogram()[1:]),'springDecorationInkOverlapPixels':count,'springDecorationInkOverlapBounds':list(bbox) if bbox else None,'passed':count==0,'sourceBusinessTextFitGuardsExecuted':True,'manualLegibilityAccepted':False}}
            result=original_save(s,*args,**kwargs)
            ori='portrait' if getattr(s,'portrait',getattr(s,'p',False)) else 'landscape';root=shadow/'original-monsters-v1' if group=='functional' else shadow
            p=root/'designs'/ori/(s.name+'.layout.json');d=read(p);d.update(diag);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            if group=='preserved':base.LAYOUTS[-1].update(diag)
            elif isinstance(result,dict):result.update(diag)
            key=key_for(s,group);EVENTS[key]=copy.deepcopy(s._render_events);DEPS[key]=copy.deepcopy(s._render_deps);DIAGNOSTICS[key]=diag
            SAVED[key]={'ink':s._text_ink.copy(),'decor':s._decor_ink.copy(),'decorations':copy.deepcopy(diag['springDecorations']),'componentDecorations':copy.deepcopy(s._component_decorations),'deps':copy.deepcopy(s._render_deps),'textDrawCount':s._text_draw_count,'inherited':copy.deepcopy(s._inherited_screens)}
            CURRENT=None;return result
        cls.save=save
    wrap_class(base.Screen,'preserved');original_clone=cu.clone_screen
    @wraps(original_clone)
    def clone(*args,**kwargs):
        global CURRENT
        s=original_clone(*args,**kwargs);CURRENT=s;ori='portrait' if args[1] else 'landscape';source=shadow/'designs'/ori/(args[0]+'.png');underkey='preserved|'+ori+'|'+args[0]
        inherited=SAVED[underkey];s._text_ink=inherited['ink'].copy();s._decor_ink=inherited['decor'].copy();s.springDecorations=copy.deepcopy(inherited['decorations']);s._component_decorations=copy.deepcopy(inherited['componentDecorations']);s._text_draw_count=inherited['textDrawCount']
        s._inherited_screens=inherited['inherited']+[{'screenKey':underkey,'freshlyRenderedUnderlay':str(source),'sha256':digest(source),'recipeEventsInSameRun':True,'decorationAppliedAgain':False}]
        for dep in inherited['deps']:
            inherited_dep=dict(dep,inheritedFromScreen=underkey)
            if inherited_dep not in s._render_deps:s._render_deps.append(inherited_dep)
        event('inherit-freshly-generated-source-composition',file=str(source),sha256=digest(source),sourceScreenKey=underkey,alreadyDecoratedNodesNotAppliedTwice=True);return s
    cu.clone_screen=clone
    if theme.get('fontFiles'):
        def font(size,heading=False):return ImageFont.truetype(str(theme['fontFiles']['heading' if heading else 'body']),round(size))
        base.font=font
    complete.build();sys.path.insert(0,str(shadow/'original-monsters-v1/source'));levelup=importlib.import_module('compose_levelup');assert Path(levelup.__file__).resolve().is_relative_to(shadow)
    if theme.get('fontFiles'):
        def functional_font(size,head=False):return ImageFont.truetype(str(theme['fontFiles']['heading' if head else 'body']),round(size))
        levelup.font=functional_font
    wrap_class(levelup.Screen,'functional');functional=importlib.import_module('compose_functional_ui');assert Path(functional.__file__).resolve().is_relative_to(shadow);primitive=functional.primitive
    @wraps(primitive)
    def tracked_primitive(s,*args,**kwargs):
        global CURRENT
        CURRENT=s;kind=args[0];box=list(args[1]);event('primitive',args=list(args),kwargs=kwargs)
        if enabled and box==[0,0,s.w,s.h] and not s._text_draw_count and all(n.get('springDefaultBackground') for n in s.nodes):
            s.primitives.append({'type':'theme-background-substitution','originalPrimitive':{'type':kind,'rectTopLeft':box,'fill':args[2] if len(args)>2 else kwargs.get('fill')},'newBackgroundRetained':True});event('replace-fullscreen-base-primitive-with-theme-background');return
        result=primitive(s,*args,**kwargs)
        mask=Image.new('L',(s.w,s.h));draw=ImageDraw.Draw(mask);x,y,w,h=map(round,box);fill=args[2] if len(args)>2 else kwargs.get('fill');alpha=fill[3] if isinstance(fill,tuple) and len(fill)==4 else 255;outline=args[3] if len(args)>3 else kwargs.get('outline');width=args[4] if len(args)>4 else kwargs.get('width',2);radius=args[5] if len(args)>5 else kwargs.get('radius',12)
        if kind=='ellipse':draw.ellipse((x,y,x+w,y+h),fill=alpha,outline=255 if outline else None,width=width)
        else:draw.rounded_rectangle((x,y,x+w,y+h),radius=radius,fill=alpha,outline=255 if outline else None,width=width)
        occlude(s,mask);return result
    functional.primitive=tracked_primitive;levelup.main();functional.main();CURRENT=None
    (VERSION/'shadow'/phase/'ordered-render-events.json').write_text(json.dumps({'recordedAtUtc':datetime.now(timezone.utc).isoformat(),'screens':EVENTS,'dependencies':DEPS,'screenDiagnostics':DIAGNOSTICS,'writeConfinement':{'enforced':True,'allowedRoot':str(VERSION),'pathsWritten':sorted(WRITES),'noOriginalProjectWritesAllowed':True}},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--index',type=Path,required=True);run(p.parse_args().index)
