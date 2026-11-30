"""Replay131 UI recipes only inside a confined shadow, never in original folders."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, hashlib, json, os, shutil, subprocess, sys
from PIL import Image, ImageChops

VERSION = Path(__file__).resolve().parents[1]
ART = VERSION.parent
PROJECT = ART.parent
AUDIT = ART/'records/spring-ui-audit-20261130/production-audit.json'


def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    with p.open('rb') as stream: return hashlib.file_digest(stream,'sha256').hexdigest()
def write(p,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--theme-config',type=Path);parser.add_argument('--phase',choices=['baseline','spring']);parser.add_argument('--prepare-only',action='store_true');args=parser.parse_args()
    audit=read(AUDIT);assert not audit['errors']
    config=read(args.theme_config) if args.theme_config else {'enabled':False,'assetOverrides':{},'backgrounds':{},'decorations':[]}
    phase=args.phase or ('spring' if config.get('enabled') else 'baseline')
    shadow=(VERSION/'shadow'/phase/'project').resolve();assert shadow.is_relative_to(VERSION.resolve())
    shadow.mkdir(parents=True,exist_ok=True)
    snapshots=VERSION/'source/legacy-source';copies=[];originals={}
    records=audit['sourceScripts']+audit['minimumMetadataInputs']
    def copy_exact(src,dest,category,logical,expected=None):
        src=src.resolve();dest=dest.resolve();assert dest.is_relative_to(VERSION.resolve())
        actual=sha(src)
        if expected and actual!=expected: raise ValueError('Source changed: '+str(src))
        dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest)
        assert sha(dest)==actual
        entry={'logicalProjectRelative':logical,'sourceFile':str(src),'sourceSha256':actual,'shadowFile':str(dest),'category':category,'selectedSha256':actual}
        if dest.suffix.lower()=='.png':
            with Image.open(dest) as im: entry.update(size=list(im.size),mode=im.mode)
        copies.append(entry);return entry
    for row in records:
        logical=row['projectRelative'];original=PROJECT/logical;snapshot=snapshots/logical
        source=original if original.is_file() and sha(original)==row['sha256'] else snapshot
        if not source.is_file() or sha(source)!=row['sha256']:raise FileNotFoundError('Missing exact production input '+logical)
        if original.is_file():originals[str(original)]=sha(original)
        if not snapshot.exists():
            snapshot.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,snapshot)
        assert sha(snapshot)==row['sha256']
        copy_exact(snapshot,shadow/logical,'legacy-python' if logical.endswith('.py') else 'metadata',logical,row['sha256'])
    base=read(ART/'records/complete-art-manifest.json');fallback={}
    for row in base['assets']:
        candidate=ART/row['file']
        if candidate.is_file():fallback.setdefault(row['sha256'],candidate)
    overrides=dict(config.get('assetOverrides',{}))
    for orientation,path in config.get('backgrounds',{}).items():
        for prefix in ['assets/backgrounds/','original-monsters-v1/assets/context/']:
            overrides[prefix+'bg_courtyard_'+orientation+'.png']=path
    images=audit['actualImageDependencies']+audit['extraStateReviewImageInputs'];image_snapshots=[]
    for row in images:
        logical=row['projectRelative'];original=PROJECT/logical
        if original.is_file():originals[str(original)]=sha(original)
        snapshot=VERSION/'source-inputs'/logical
        accepted=original if original.is_file() and sha(original)==row['sha256'] else fallback.get(row['sha256'],snapshot)
        if not accepted.is_file() or sha(accepted)!=row['sha256']:raise FileNotFoundError('Missing accepted PNG snapshot '+logical)
        if not snapshot.exists():
            snapshot.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(accepted,snapshot)
        if sha(snapshot)!=row['sha256']:raise ValueError('Accepted PNG snapshot changed '+str(snapshot))
        with Image.open(snapshot) as im:
            im.load();image_snapshots.append({'logicalProjectRelative':logical,'file':str(snapshot),'sha256':sha(snapshot),'size':list(im.size),'mode':im.mode,'acceptedSourceFile':str(accepted),'originalAcceptedSource':str(original)})
        selected=Path(overrides[logical]) if logical in overrides and config.get('enabled') else snapshot
        if not selected.is_file():raise FileNotFoundError('Missing materialized PNG '+logical)
        selected=selected.resolve();assert selected.is_relative_to(PROJECT.resolve())
        entry=copy_exact(selected,shadow/logical,'image',logical,None if logical in overrides and config.get('enabled') else row['sha256'])
        entry.update(originalAcceptedSource=str(original),originalAcceptedSha256=row['sha256'],themeOverride=logical in overrides and bool(config.get('enabled')))
    decorations=[]
    for rule in config.get('decorations',[]) if config.get('enabled') else []:
        src=Path(rule['file']).resolve();assert src.is_relative_to(PROJECT.resolve()) and src.is_file()
        digest=sha(src);name=src.stem+'-'+digest[:10]+'.png';mapped=dict(rule,sourceFile=str(src),sha256=digest)
        for group,prefix in [('preserved',''),('functional','original-monsters-v1/')]:
            rel=prefix+'assets/spring-decor/'+name
            copy_exact(src,shadow/rel,'spring-decoration',rel,digest)
            mapped[group+'ShadowFile']=str(shadow/rel)
        decorations.append(mapped)
    font_inputs=[]
    for role,filename in config.get('fontFiles',{}).items():
        p=Path(filename).resolve();assert p.is_file() and p.is_relative_to(PROJECT.resolve())
        font_inputs.append({'role':role,'file':str(p),'sha256':sha(p)})
    if not font_inputs:
        for role,p in [('heading',Path('C:/Windows/Fonts/STKAITI.TTF')),('body',Path('C:/Windows/Fonts/msyh.ttc'))]:
            if not p.is_file():raise FileNotFoundError('Required local font dependency '+str(p))
            font_inputs.append({'role':role,'file':str(p),'sha256':sha(p),'redistributed':False,'requiredOnRebuildHost':True,'crossPlatformPixelIdentityClaimed':False})
    frozen=[];protection={};frozen_texts={}
    for row in base['screens']:
        p=ART/row['file'];layout=p.with_suffix('.layout.json')
        originals[str(p)]=sha(p);originals[str(layout)]=sha(layout)
        d=read(layout);group='functional' if '/functional/' in row['file'] else 'preserved'
        protection[group+'|'+d['orientation']+'|'+d['screen']]=[x['rectTopLeft'] for x in d['texts']]
        frozen_texts[group+'|'+d['orientation']+'|'+d['screen']]=d['texts']
        frozen.append({'file':str(p),'sha256':sha(p),'layout':str(layout),'layoutSha256':sha(layout)})
    theme_components=read(VERSION/'components/components-manifest.json') if config.get('enabled') and (VERSION/'components/components-manifest.json').is_file() else {'assets':[]}
    for row in theme_components['assets']:
        if row.get('decorationMaskFile'):
            src=Path(row['decorationMaskFile']);dest=shadow/'spring-component-masks'/row['id']
            copy_exact(src,dest,'spring-decoration-mask',row['id'],row.get('decorationMaskSha256'))
            row['originalDecorationMaskFile']=row['decorationMaskFile'];row['decorationMaskFile']=str(dest)
    compact={}
    if config.get('enabled'):
        original_panel=VERSION/'source-inputs/assets/common/panel_main.png';text_safe_panel=shadow/'assets/spring-text-safe/panel_main.png'
        copy_exact(original_panel,text_safe_panel,'text-safe-original-frame','assets/spring-text-safe/panel_main.png')
    for key in ['button_primary','button_primary_pressed','button_primary_disabled','button_secondary','button_secondary_pressed','button_secondary_disabled'] if config.get('enabled') else []:
        src=ART/'candidates/spring-ui-v1-20261130/buttons/reference/included-originals'/(key+'.png')
        if src.is_file():
            dest=shadow/'assets/spring-compact-buttons'/(key+'.png');entry=copy_exact(src,dest,'compact-spring-button','assets/spring-compact-buttons/'+src.name)
            entry['themeOverride']=True;compact[key]={'file':str(dest),'sourceFile':str(src),'sha256':sha(src),'purpose':'Earlier genuinely referenced Spring Fu-accent component; compact fallback for labels that leave no usable large-end ornament space.'}
    index={'createdAtUtc':datetime.now(timezone.utc).isoformat(),'phase':phase,'shadowProject':str(shadow),'copyItems':copies,'themeComponentManifestSnapshot':theme_components,
           'fontInputs':font_inputs,'acceptedImageSnapshots':image_snapshots,'theme':dict(config,decorations=decorations),'allOriginalGuardedFiles':originals,
           'frozenUi':frozen,'screenProtection':protection,'frozenTextDefinitions':frozen_texts,'compactSpringButtonAlternatives':compact,'excluded408FramesAndReferenceClone':True}
    write(VERSION/'source-input-index.json',index);write(VERSION/'shadow'/phase/'input-index.json',index)
    write(VERSION/'source-inputs/index.json',{'count':len(image_snapshots),'images':image_snapshots,'fontDependencies':font_inputs,'fontFilesRedistributed':False})
    for basepath in [shadow,shadow/'original-monsters-v1']:
        for name in ['records','designs','previews','assets/common']: (basepath/name).mkdir(parents=True,exist_ok=True)
    if args.prepare_only:
        print(json.dumps({'prepared':len(copies),'images':len(images),'shadow':str(shadow)},ensure_ascii=False));return
    env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1'
    worker_source=VERSION/'source/replay_worker.py';worker_hash=sha(worker_source);executed_worker=VERSION/'source'/('replay_worker.executed-'+worker_hash[:16]+'.py')
    if not executed_worker.exists():shutil.copy2(worker_source,executed_worker)
    assert sha(executed_worker)==worker_hash
    result=subprocess.run([sys.executable,str(executed_worker),'--index',str(VERSION/'shadow'/phase/'input-index.json')],cwd=shadow,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    worker_output={'stdout':result.stdout.decode('utf-8',errors='replace'),'stderr':result.stderr.decode('utf-8',errors='replace'),'exitCode':result.returncode}
    write(VERSION/'reports'/('worker-'+phase+'.json'),worker_output)
    unchanged=all(Path(p).is_file() and sha(Path(p))==h for p,h in originals.items())
    if result.returncode:
        write(VERSION/('render-report-'+phase+'.json'),{'passed':False,'phase':phase,'originalFilesUnchanged':unchanged,'worker':worker_output})
        raise RuntimeError(worker_output['stderr'][-3000:])
    events=read(VERSION/'shadow'/phase/'ordered-render-events.json');outputs=[];issues=[]
    for screen in base['screens']:
        old=Path(screen['sourceFile']);logical=old.relative_to(PROJECT);source=shadow/logical
        group='functional' if '/functional/' in screen['file'] else 'preserved'
        old_layout=read((ART/screen['file']).with_suffix('.layout.json'))
        layout=source.with_suffix('.layout.json');d=read(layout)
        dest=VERSION/'designs'/phase/Path(screen['file']).relative_to('designs');dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(source,dest)
        key=group+'|'+d['orientation']+'|'+d['screen'];ev=events['screens'].get(key,[])
        assert ev, 'Missing render events '+key
        text_equal=[x['text'] for x in d['texts']]==[x['text'] for x in old_layout['texts']]
        if not text_equal:issues.append('BusinessTextDiff:'+key)
        if d['state']!=old_layout['state']:issues.append('BusinessStateDiff:'+key)
        with Image.open(dest) as im:im.load();size=list(im.size)
        with Image.open(ART/screen['file']) as oldim,Image.open(dest) as newim:
            same_pixels=ImageChops.difference(oldim.convert('RGB'),newim.convert('RGB')).getbbox() is None
        d.update(file=dest.relative_to(VERSION).as_posix(),sha256=sha(dest),legacyFrozenLayout=str((ART/screen['file']).with_suffix('.layout.json')),
                 legacyRecipeExecutedInShadow=True,notASeparateAIGeneration=True,orderedRenderEvents=ev,
                 originalBusinessTextSequencePreserved=text_equal,phase=phase,springThemeClaimed=bool(config.get('enabled')),
                 technicalImageInputs=events['dependencies'].get(key,[]))
        diagnostics=events.get('screenDiagnostics',{}).get(key,{})
        d.update(diagnostics)
        if not d.get('textProtection',{}).get('passed',False):issues.append('SpringDecorationTextInkCollision:'+key)
        if size!=old_layout['canvas']:issues.append('DimensionDiff:'+key)
        write(dest.with_suffix('.layout.json'),d)
        outputs.append({'screen':d['screen'],'orientation':d['orientation'],'group':group,'file':str(dest),'sha256':sha(dest),'size':size,
                        'sameDecodedPixelsAsFrozen':same_pixels,'originalBusinessTextSequencePreserved':text_equal,'renderEventCount':len(ev),
                        'technicalImageInputs':d['technicalImageInputs'],'springDecorations':d.get('springDecorations',[]),'textProtection':d.get('textProtection',{}),'inheritedSourceScreens':d.get('inheritedSourceScreens',[])})
    report={'createdAtUtc':datetime.now(timezone.utc).isoformat(),'phase':phase,'replayedScreens':len(outputs),'passed':len(outputs)==131 and unchanged and not issues,
            'originalFilesUnchanged':unchanged,'imageInputsCopied':len(images),'codeAndMetadataCopies':len(records),'orderedSourceRecipesExecuted':True,
            'sameDecodedPixelsAsFrozenCount':sum(x['sameDecodedPixelsAsFrozen'] for x in outputs),'businessTextPreservedCount':sum(x['originalBusinessTextSequencePreserved'] for x in outputs),
            'springInputsConfigured':bool(config.get('enabled')),'springFinalAccepted':False,'userVisualAccepted':False,'unityVerified':False,'ordinaryReplayIsNotSpringCompletion':not config.get('enabled'),
            'sourcePngSnapshotCount':len(image_snapshots),'fontDependencies':font_inputs,'newAIGenerationCount':0,
            'executedWorkerFile':str(executed_worker),'executedWorkerSha256':worker_hash,
            'outputs':outputs,'issues':issues,'worker':worker_output,'workerWriteConfinement':events['writeConfinement']}
    write(VERSION/('render-report-'+phase+'.json'),report)
    print(json.dumps({k:report[k] for k in ['phase','replayedScreens','passed','originalFilesUnchanged','sameDecodedPixelsAsFrozenCount','businessTextPreservedCount','springInputsConfigured']},ensure_ascii=False))


if __name__=='__main__':main()
