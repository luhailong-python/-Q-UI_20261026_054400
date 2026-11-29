"""Approved referenced atlas -> runtime cutouts. Deterministic crop/scale/anchor only."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
import numpy as np
from PIL import Image,ImageDraw

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
SRC=ROOT/'candidates/reference-refresh-all-20261128/ui-environment'
OUT=HERE/'assets/ui-icons';OUT.mkdir(parents=True,exist_ok=True)
BASE={r['id']:r for r in json.loads((ROOT/'records/complete-art-manifest.json').read_text('utf-8-sig'))['assets']}
assets=[]

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def visible(i):return i.getchannel('A').point(lambda v:255 if v>=16 else 0).getbbox()
def premult_resize(i,size):return i.convert('RGBa').resize(size,Image.Resampling.LANCZOS).convert('RGBA')

def export(group,key,name,rect,shared_scale=None):
    old=BASE[name];source=SRC/(key+'.png');record=SRC/(key+'.generation.json')
    im=Image.open(source).convert('RGBA');region=im.crop(rect)
    raw=np.array(region);tail=int(((raw[:,:,3]>0)&(raw[:,:,3]<=1)).sum());raw[raw[:,:,3]<=1]=0
    region=Image.fromarray(raw);bbox=visible(region);assert bbox
    # Preserve a soft fringe up to8px beyond the visible alpha16 shape.
    crop=(max(0,bbox[0]-8),max(0,bbox[1]-8),min(region.width,bbox[2]+8),min(region.height,bbox[3]+8))
    clipped=region.crop(crop);oldim=Image.open(ROOT/old['file']).convert('RGBA');targetbb=visible(oldim)
    scale=shared_scale or min((targetbb[2]-targetbb[0])/(bbox[2]-bbox[0]),(targetbb[3]-targetbb[1])/(bbox[3]-bbox[1]))
    # Whole-image uniform technical sampling. No artwork repaint or inferred detail.
    dims=(max(1,round(clipped.width*scale)),max(1,round(clipped.height*scale)))
    piece=premult_resize(clipped,dims)
    # Match the old visible center; chest states share the old foot baseline.
    x=round((targetbb[0]+targetbb[2])/2-((bbox[0]+bbox[2])/2-crop[0])*scale)
    if group==18:y=round(targetbb[3]-(bbox[3]-crop[1])*scale)
    else:y=round((targetbb[1]+targetbb[3])/2-((bbox[1]+bbox[3])/2-crop[1])*scale)
    canvas=Image.new('RGBA',tuple(old['size']));canvas.alpha_composite(piece,(x,y))
    a=np.array(canvas)[:,:,3];bb=visible(canvas)
    assert bb and min(bb[0],bb[1],canvas.width-bb[2],canvas.height-bb[3])>=0
    f=OUT/(name+'.png');canvas.save(f)
    args=json.loads(record.read_text('utf-8-sig'))
    refs=[{'file':r['path'],'purpose':r['purpose'],'sha256':r['sha256'],'actualInputForNativeCandidate':True} for r in args['references']]
    boundary=np.concatenate([raw[0,:,3],raw[-1,:,3],raw[:,0,3],raw[:,-1,3]])
    row={'id':name,'file':f.relative_to(ROOT).as_posix(),'sha256':sha(f),'size':old['size'],'mode':'RGBA',
         'pivot':old['pivot'],'borderLeftBottomRightTop':old['borderLeftBottomRightTop'],
         'baselineFile':old['file'],'baselineSha256':old['sha256'],
         'nativeCandidate':str(source),'nativeCandidateSha256':sha(source),'sourceGroup':group,
         'nativeGenerationRecord':str(record),'nativeGenerationRecordSha256':sha(record),
         'actualReferenceImagesForNativeCandidate':refs,'userAdoptionApproved':True,
         'approvalEvidence':'2026-11-28 explicit user reply confirming26candidate visual direction and formal integration.',
         'operation':'Measured semantic crop; uniform premultiplied-alpha Lanczos sampling; prior visible center/foot baseline registration; alpha<=1 numerical tails cleared.',
         'transform':{'atlasRegion':list(rect),'visibleBBoxAlpha16InRegion':list(bbox),'fringeCropInRegion':list(crop),
                      'scale':scale,'resizedSize':list(dims),'offsetTopLeft':[x,y],'clearedAlpha1PixelCount':tail,
                      'nativeDetailIncreased':False,'sourceRegionEdgeAlpha16Count':int((boundary>=16).sum())},
         'measurements':{'alphaRange':[int(a.min()),int(a.max())],'visibleBBoxAlpha16':list(bb),
                         'outerEdgeAlphaMax':int(np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]).max())},
         'normalizationComplete':True,'runtimeSourceStatus':'adopted-user-approved-reference-refresh',
         'unityImportVerified':False,'realCombatGameplayVerified':False}
    assets.append(row)

def grid(group,key,names,cols,rows):
    i=Image.open(SRC/(key+'.png'))
    for index,name in enumerate(names):
        if name is None:continue
        col=index%cols;row=index//cols
        rect=(round(i.width*col/cols),round(i.height*row/rows),round(i.width*(col+1)/cols),round(i.height*(row+1)/rows))
        export(group,key,name,rect)

grid(1,'01-ability-pack-a',['abilities__ability_molotov','abilities__ability_grenade','abilities__ability_lifesteal','abilities__ability_bat','abilities__ability_dagger','abilities__ability_shuriken'],3,2)
grid(2,'02-ability-pack-b',['abilities__ability_machine_gun','abilities__ability_book','abilities__ability_aoe_upgrade','abilities__ability_cooldown_upgrade','abilities__ability_damage_upgrade','abilities__ability_ice_skate'],3,2)
for name,rect in [('ability_knockback_upgrade',(0,0,512,512)),
                  ('ability_projectile_count_upgrade',(512,0,1000,512)),
                  ('ability_projectile_speed_upgrade',(1000,0,1536,512)),
                  ('ability_lightsaber',(0,512,512,1024)),
                  ('ability_machete',(512,512,1024,1024))]:
    export(3,'03-ability-pack-c','abilities__'+name,rect)
grid(17,'17-base-ability-icons',['original-base__icon_sword','original-base__icon_protection','original-base__icon_gourd','original-base__icon_thunder'],2,2)
for kind in ['sword','protection','gourd','thunder']:
    source=next(a for a in assets if a['id']=='original-base__icon_'+kind)
    name='abilities__icon_'+kind;old=BASE[name];f=OUT/(name+'.png');f.write_bytes((ROOT/source['file']).read_bytes())
    copy=dict(source,id=name,file=f.relative_to(ROOT).as_posix(),baselineFile=old['file'],baselineSha256=old['sha256'],operation='Byte-identical reuse of the new referenced original-base icon; no second generation.')
    assets.append(copy)
key='18-chest-states';im=Image.open(SRC/(key+'.png')).convert('RGBA');cw=im.width/3
old=Image.open(ROOT/BASE['original-base__chest_closed']['file']).convert('RGBA');ob=visible(old)
nb=visible(im.crop((0,0,round(cw),im.height)));scale=(ob[2]-ob[0])/(nb[2]-nb[0])
for index,state in enumerate(['closed','opening','open']):
    export(18,key,'original-base__chest_'+state,(round(cw*index),0,round(cw*(index+1)),im.height),scale)
for name in ['original-base__panel_surface','original-base__panel_small']:
    im=Image.open(SRC/'19-clean-panel.png');export(19,'19-clean-panel',name,(0,0,im.width,im.height))
grid(20,'20-consumable-icons',['original-base__item_bomb','original-base__item_magnet','original-base__item_heal','original-base__item_regen'],2,2)
im=Image.open(SRC/'22-ui-kit.png');assert im.size==(1536,1024)
regions=[('panel_main',(0,0,610,754)),('card_normal',(610,0,1055,754)),('card_selected',(1055,0,1536,754)),
         ('title_plate',(0,754,610,1024)),('button_primary',(610,754,1055,1024)),('button_secondary',(1055,754,1536,1024))]
for name,rect in regions:export(22,'22-ui-kit','original-base__'+name,rect)
assert len(assets)==40 and len({a['id'] for a in assets})==40
warnings=[{'id':a['id'],'regionEdgeAlpha16Count':a['transform']['sourceRegionEdgeAlpha16Count']} for a in assets if a['transform']['sourceRegionEdgeAlpha16Count']]
result={'schemaVersion':1,'createdAtUtc':datetime.now(timezone.utc).isoformat(),'scope':'40 approved referenced ability/UI/consumable/chest runtime outputs; frozen baseline preserved.',
        'assets':assets,'sourceCropBoundaryWarnings':warnings,'visualContactReviewComplete':False,'unityVerified':False}
(HERE/'ui-icons-overrides.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
for theme,color in [('light',(238,234,219,255)),('dark',(35,42,47,255))]:
    sheet=Image.new('RGB',(1200,8*200),color[:3]);draw=ImageDraw.Draw(sheet)
    for index,row in enumerate(assets):
        i=Image.open(ROOT/row['file']).convert('RGBA');i.thumbnail((210,160));b=Image.new('RGBA',i.size,color);b.alpha_composite(i)
        x=index%5*240;y=index//5*200;sheet.paste(b.convert('RGB'),(x+(240-i.width)//2,y+24));draw.text((x+6,y+5),row['id'].split('__')[-1],fill='white' if theme=='dark' else 'black')
    sheet.save(HERE/('ui-icons-contact-'+theme+'.jpg'),quality=88)
(HERE/'ui-icons-contact-provenance.json').write_text(json.dumps({'purpose':'QA-only composite, no generation or repaint','contacts':[str(HERE/('ui-icons-contact-'+s+'.jpg')) for s in ['light','dark']],'originals':[{'file':str(ROOT/a['file']),'sha256':a['sha256']} for a in assets]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'outputs':len(assets),'boundaryWarnings':warnings},ensure_ascii=False))
