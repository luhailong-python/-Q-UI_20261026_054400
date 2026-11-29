"""43 referenced combat cutouts plus previously approved independent dagger."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
import numpy as np
from PIL import Image,ImageDraw

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
SRC=ROOT/'candidates/reference-refresh-all-20261128/combat';OUT=HERE/'assets/combat';OUT.mkdir(parents=True,exist_ok=True)
BASE={r['id']:r for r in json.loads((ROOT/'records/complete-art-manifest.json').read_text('utf-8-sig'))['assets']}
GROUPS=[(4,'fx_explosion',3,2,['fx_explosion_'+str(n).zfill(2) for n in range(6)]),
        (5,'fx_firefield',3,2,['fx_firefield_'+str(n).zfill(2) for n in range(6)]),
        (6,'particles-v2',3,2,['particle_ivory_cloud','particle_gold_spark','particle_jade_leaf','particle_cinnabar_flame','particle_jade_glow','charge_warning_brush']),
        (7,'pickups',3,3,['xp_white_1','xp_blue_2','xp_green_10','xp_red_50','money_bronze_1','money_silver_2','money_gold_5','money_pouch_30','money_bag_50']),
        (8,'projectiles_a',3,2,['proj_wind_blade','proj_jade_bolt','proj_thunder_dart','throw_grenade','proj_jade_fragment','throw_fire_flask']),
        (9,'projectiles_b',3,2,['boom_jade_ring','boom_flying_knife','orbit_dao_book','enemy_paper_dart','enemy_return_disc','enemy_lob_orb_pending']),
        (10,'weapons',3,2,['weapon_sword','weapon_mace','weapon_dagger','emitter_talisman_case','emitter_thunder_launcher',None])]

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bb(i):return i.getchannel('A').point(lambda v:255 if v>=16 else 0).getbbox()
def cut(weights,nominal):
    lo=max(1,nominal-80);hi=min(len(weights)-1,nominal+81)
    return min(range(lo,hi),key=lambda x:(int(weights[x]),abs(x-nominal)))

assets=[];warnings=[]
for group,key,cols,rows,names in GROUPS:
    source=SRC/(key+'-candidate.png');gen=SRC/(key+'.generation.json');data=json.loads(gen.read_text('utf-8-sig'))
    image=Image.open(source).convert('RGBA');alpha=np.array(image)[:,:,3];visible=alpha>=16
    ys=[0]+[cut(visible.sum(axis=1),round(image.height*n/rows)) for n in range(1,rows)]+[image.height]
    rectangles=[];crops=[]
    for row in range(rows):
        xs=[0]+[cut(visible[ys[row]:ys[row+1]].sum(axis=0),round(image.width*n/cols)) for n in range(1,cols)]+[image.width]
        for col in range(cols):
            rect=(xs[col],ys[row],xs[col+1],ys[row+1]);rectangles.append(rect)
            im=image.crop(rect);a=np.array(im);a[a[:,:,3]<=1]=0;im=Image.fromarray(a);crops.append(im)
    common=None
    if group in [4,5]:
        widths=[bb(i)[2]-bb(i)[0] for i in crops];heights=[bb(i)[3]-bb(i)[1] for i in crops]
        targetwidth=414 if group==4 else 443
        common=min(targetwidth/max(widths),(417 if group==4 else 299)/max(heights))
    for index,name in enumerate(names):
        if name is None:continue
        ident='combat__'+name
        if name=='weapon_dagger':
            row=dict(json.loads((ROOT/'runtime-overrides-v2/manifest.json').read_text('utf-8-sig'))['assets'][0]);row['sourceGroup']=10
            row['operation']='Retain separately user-approved v2 dagger and its exact registered grip; do not substitute the new atlas dagger.';assets.append(row);continue
        old=BASE[ident];im=crops[index];bounds=bb(im);assert bounds
        crop=(max(0,bounds[0]-8),max(0,bounds[1]-8),min(im.width,bounds[2]+8),min(im.height,bounds[3]+8))
        subject=im.crop(crop);targetbb=bb(Image.open(ROOT/old['file']).convert('RGBA'))
        scale=common or min((targetbb[2]-targetbb[0])/(bounds[2]-bounds[0]),(targetbb[3]-targetbb[1])/(bounds[3]-bounds[1]))
        dims=(max(1,round(subject.width*scale)),max(1,round(subject.height*scale)))
        piece=subject.convert('RGBa').resize(dims,Image.Resampling.LANCZOS).convert('RGBA')
        sourceanchor=((bounds[0]+bounds[2])/2,(bounds[1]+bounds[3])/2)
        targetanchor=((targetbb[0]+targetbb[2])/2,(targetbb[1]+targetbb[3])/2)
        if group==4:targetanchor=(256,256)
        if group==5:sourceanchor=((bounds[0]+bounds[2])/2,bounds[3]);targetanchor=(256,434)
        if name in ['weapon_sword','weapon_mace']:
            sourceanchor=(bounds[0]+(bounds[2]-bounds[0])*.14,(bounds[1]+bounds[3])/2)
            targetanchor=(old['pivot'][0]*old['size'][0],(1-old['pivot'][1])*old['size'][1])
        pos=(round(targetanchor[0]-(sourceanchor[0]-crop[0])*scale),round(targetanchor[1]-(sourceanchor[1]-crop[1])*scale))
        canvas=Image.new('RGBA',tuple(old['size']));canvas.alpha_composite(piece,pos)
        out=OUT/(name+'.png');canvas.save(out);a=np.array(canvas)[:,:,3]
        edge=np.concatenate([np.array(im)[:,:,3][0],np.array(im)[:,:,3][-1],np.array(im)[:,:,3][:,0],np.array(im)[:,:,3][:,-1]])
        edgecount=int((edge>=16).sum())
        if edgecount:warnings.append({'id':ident,'sourceVisibleEdgeCount':edgecount})
        refs=[]
        for ref in data['references']:
            refs.append({'file':ref.get('file',ref.get('path')),'purpose':ref.get('purpose',ref.get('role')),
                         'sha256':ref.get('sha256'),'actualInputForNativeCandidate':True,'evidence':str(gen)})
        assets.append({'id':ident,'file':out.relative_to(ROOT).as_posix(),'sha256':sha(out),'size':old['size'],'mode':'RGBA',
                       'pivot':old['pivot'],'borderLeftBottomRightTop':old['borderLeftBottomRightTop'],
                       'baselineFile':old['file'],'baselineSha256':old['sha256'],'nativeCandidate':str(source),
                       'nativeCandidateSha256':sha(source),'nativeGenerationRecord':str(gen),'nativeGenerationRecordSha256':sha(gen),
                       'actualReferenceImagesForNativeCandidate':refs,'sourceGroup':group,'userAdoptionApproved':True,
                       'approvalEvidence':'User explicitly confirmed26 visual directions and requested formal slicing/integration on2026-11-28.',
                       'operation':'Measured low-alpha gutters, semantic cells, uniform premultiplied-alpha Lanczos sampling, registered center/ground-base/grip. Alpha<=1 numerical tail cleanup. FX share one scale per animation.',
                       'transform':{'sourceAtlasRegion':list(rectangles[index]),'fringeCropInRegion':list(crop),'visibleBBoxAlpha16InRegion':list(bounds),
                                    'uniformScale':scale,'sharedAnimationScale':common,'resizedSize':list(dims),'sourceAnchorXY':list(sourceanchor),
                                    'outputAnchorTopLeftXY':list(targetanchor),'offsetTopLeft':list(pos),'nativeDetailIncreased':False},
                       'measurements':{'alphaRange':[int(a.min()),int(a.max())],'visibleBBoxAlpha16':list(bb(canvas)),
                                       'sourceVisibleEdgeCount':edgecount,'outerEdgeAlphaMax':int(np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]).max())},
                       'normalizationComplete':True,'runtimeSourceStatus':'adopted-user-approved-reference-refresh','realCombatGameplayVerified':False})
assert len(assets)==44 and len(list(OUT.glob('*.png')))==43
result={'schemaVersion':1,'createdAtUtc':datetime.now(timezone.utc).isoformat(),'scope':'43 new referenced combat outputs plus retained independently approved v2 dagger; immutable baseline unchanged.',
        'assets':assets,'sourceVisibleCropEdgeWarnings':warnings,'nativeGenerationCallsInThisNormalization':0,'unityVerified':False}
(HERE/'combat-overrides.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
for theme,color in [('light',(238,234,219,255)),('dark',(35,42,47,255))]:
    sheet=Image.new('RGB',(1200,9*180),color[:3]);draw=ImageDraw.Draw(sheet)
    for index,row in enumerate(assets):
        i=Image.open(ROOT/row['file']).convert('RGBA');i.thumbnail((210,145));back=Image.new('RGBA',i.size,color);back.alpha_composite(i)
        x=index%5*240;y=index//5*180;sheet.paste(back.convert('RGB'),(x+(240-i.width)//2,y+22));draw.text((x+6,y+4),row['id'].split('__')[-1],fill='white' if theme=='dark' else 'black')
    sheet.save(HERE/('combat-runtime-contact-'+theme+'.jpg'),quality=88)
print(json.dumps({'runtimeIds':len(assets),'newPngs':43,'sourceCropWarnings':warnings},ensure_ascii=False))
