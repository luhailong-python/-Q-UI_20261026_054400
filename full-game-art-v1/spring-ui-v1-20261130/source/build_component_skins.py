"""Code-native UI component assembly from approved frames and referenced Spring art.

No new AI calls, semantic background removal, or changes to accepted inputs.
"""
from pathlib import Path
import hashlib,json,shutil
from PIL import Image,ImageOps,ImageDraw,ImageFont

VERSION=Path(__file__).resolve().parents[1]
ART=VERSION.parent
PROJECT=ART.parent
DECOR=ART/'candidates/spring-ui-v1-20261130/decorations'
OUT=VERSION/'components'
BUTTONS=ART/'candidates/spring-ui-v1-20261130/buttons'


def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
 with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def write(p,data):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')


def main():
 OUT.mkdir(parents=True,exist_ok=True)
 native=DECOR/'native.png';generation=DECOR/'generation.json';gen=read(generation)
 assert gen['actualCallCompleted'] and sha(native)==gen['output']['sha256']
 refs=gen['references'];actual=gen['actualSubmittedToolArguments']['referenced_image_paths']
 assert {r.get('file',r.get('path')) for r in refs}==set(actual)
 for r in refs:assert sha(Path(r.get('file',r.get('path'))))==r['sha256']
 raw=Image.open(native).convert('RGBA');parts={};part_rows=[]
 for name,box in [('fu',(1040,0,1536,512)),('lantern-left',(620,0,828,512)),('lantern-right',(828,0,1040,512))]:
  im=raw.crop(box);a=im.getchannel('A');w,h=im.size
  edge=max(a.crop(b).getextrema()[1] for b in [(0,0,w,1),(0,h-1,w,h),(0,0,1,h),(w-1,0,w,h)])
  assert edge<=16,'Would clip a strong decorative silhouette'
  tail=a.histogram()[1];im.putalpha(a.point(lambda v:0 if v<=1 else v));bbox=im.getchannel('A').getbbox();im=im.crop(bbox)
  pad=Image.new('RGBA',(im.width+16,im.height+16));pad.alpha_composite(im,(8,8));p=OUT/'ingredient-crops'/(name+'.png');p.parent.mkdir(parents=True,exist_ok=True);pad.save(p)
  parts[name]=pad;part_rows.append({'id':name,'file':str(p),'sha256':sha(p),'source':str(native),'sourceSha256':sha(native),'cropBox':list(box),'trimBoxWithinCrop':list(bbox),'padding':8,'weakSourceCutEdgeAlphaMax':edge,'alphaOneTailPixelsCleared':tail,'generationRecord':str(generation),'generationRecordSha256':sha(generation),'actualNativeImageReferences':refs,'newAIGeneration':False})
 audit=read(ART/'records/spring-ui-audit-20261130/production-audit.json')
 button_manifest=read(BUTTONS/'assets.json') if (BUTTONS/'assets.json').exists() else None
 button_rows={x['id']:x for x in button_manifest['assets']} if button_manifest else {}
 assert not button_rows or len(button_rows)==8
 items={row['projectRelative']:row for row in audit['controlInputs']+audit['extraStateReviewImageInputs']}
 assert len(items)==31
 outputs=[];overrides={}
 for logical,row in sorted(items.items()):
  src=PROJECT/logical;assert sha(src)==row['sha256'];base=Image.open(src).convert('RGBA');w,h=base.size;old=base.copy();stem=src.stem;decor_layer=Image.new('RGBA',(w,h))
  placements=[]
  def place(name,size,xy,opacity=255):
   art=ImageOps.contain(parts[name],tuple(map(int,size)),Image.Resampling.LANCZOS)
   if opacity<255:art.putalpha(art.getchannel('A').point(lambda v:v*opacity//255))
   x,y=map(int,xy)
   assert 0<x and 0<y and x+art.width<w and y+art.height<h
   base.alpha_composite(art,(x,y));decor_layer.alpha_composite(art,(x,y));placements.append({'part':name,'inputFile':str(OUT/'ingredient-crops'/(name+'.png')),'inputSha256':next(x['sha256'] for x in part_rows if x['id']==name),'rectTopLeft':[x,y,art.width,art.height],'opacity':opacity})
  button=button_rows.get(logical)
  treatment='inherited approved jade/ivory/gold micro-control; preserve recognition without decorative clutter'
  if stem.startswith('title'):
   ht=min(h-12,88);left=ImageOps.contain(parts['lantern-left'],(48,ht),Image.Resampling.LANCZOS);right=ImageOps.contain(parts['fu'],(52,ht),Image.Resampling.LANCZOS)
   place('lantern-left',(48,ht),(6,4));place('fu',(52,ht),(w-right.width-6,4));treatment='left red lantern + right Fu corner outside centered title field'
  elif stem.startswith('button'):
   if button:
    assert sha(Path(button['file']))==button['sha256']
    assert sha(Path(button['decorationMaskFile']))==button['decorationMaskSha256']
    base=Image.open(button['file']).convert('RGBA');assert base.size==(w,h)
    decor_layer=Image.open(button['decorationMaskFile']).convert('RGBA')
    treatment='referenced native Spring '+button['kind']+' '+button['state']+'; proportional decorated ends + horizontally adapted blank center; original canvas/target nine-slice values retained, original pixels not retained'
   else:
    opacity=64 if 'disabled' in stem else 190 if 'pressed' in stem else 255
    place('fu',(14,14),(3,3),opacity);treatment='small Fu edge accent; normal/pressed/disabled original body colors preserved'
  elif stem.startswith('panel'):
   size=30 if stem=='panel_main' else 14;place('fu',(size,size),(4,4));treatment='Spring Fu panel corner, leaving central content unchanged'
  elif stem in ['card_paper','card_normal','card_selected','section_plate','tab_vertical_normal','tab_vertical_selected','item_slot_tile','slot_selection']:
   place('fu',(9,9),(2,2));treatment='restrained red-gold corner accent inside existing frame contract'
  target=OUT/logical;target.parent.mkdir(parents=True,exist_ok=True)
  if button:shutil.copy2(button['file'],target)
  elif placements:base.save(target)
  else:shutil.copy2(src,target)
  boundary_equal=all(base.crop(box).tobytes()==old.crop(box).tobytes() for box in [(0,0,w,1),(0,h-1,w,h),(0,0,1,h),(w-1,0,w,h)])
  if not button:assert boundary_equal
  mask=OUT/'decoration-masks'/logical;mask.parent.mkdir(parents=True,exist_ok=True);decor_layer.save(mask)
  overrides[logical]=str(target)
  entry={'id':logical,'file':str(target),'sha256':sha(target),'size':[w,h],'decorationMaskFile':str(mask),'decorationMaskSha256':sha(mask),'originalInput':str(src),'originalSha256':row['sha256'],'borderContract':row.get('borders',[]),'originalBoundaryPixelsPreserved':boundary_equal if not button else False,'sameDimensionsAndNineSliceContract':True,'springTreatment':treatment,'decorativePlacements':placements,'actualTechnicalImageInputs':[{'file':str(src),'sha256':row['sha256'],'purpose':'已验同类控件原框、材质、状态与九宫格边界'}]+[{'file':p['inputFile'],'sha256':p['inputSha256'],'purpose':'真实附参考生成的春节红金装饰，作为UI组合输入'} for p in placements],'newAIGeneration':False,'historicalBaseMotherCallEvidenceNotRetroactivelyAsserted':True,'userVisualAccepted':False}
  if button:
   entry.update({'newReferencedNativeButtonVariant':True,'buttonNormalizationRecord':str(BUTTONS/'assets.json'),'buttonNormalizationRecordSha256':sha(BUTTONS/'assets.json'),'actualTechnicalImageInputs':[{'file':button['file'],'sha256':button['sha256'],'purpose':'本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入'}],'actualNativeAIReferenceImages':button['actualNativeAIReferenceImages'],'nativeGenerationRecord':button['nativeGenerationRecord'],'nativeGenerationRecordSha256':button['nativeGenerationRecordSha256'],'nativeNormalization':button['normalization'],'decorationMaskMethod':button['decorationMaskMethod'],'conservativeFrameGuardWidths':button['conservativeFrameGuardWidths'],'recommendedRenderBorder':button['recommendedRenderBorder'],'recommendedRenderBorderOrder':button['recommendedRenderBorderOrder'],'recommendedBorderChangesOnlyRenderingNotLayoutOrHitArea':True,'minimumCenterWidthAtNativeCanvas':button['minimumCenterWidthAtNativeCanvas'],'originalNineSliceBorderIsOnlyTargetContractNotProofOfNewOrnamentContainment':True})
  outputs.append(entry)
 background=read(ART/'candidates/spring-ui-v1-20261130/backgrounds/assets.json')
 runtime_input_file=VERSION/'runtime-input-overrides.json'
 selected_runtime=read(runtime_input_file) if runtime_input_file.exists() else None
 if selected_runtime:
  additions=selected_runtime['assetOverrides']
  assert selected_runtime['count']==len(additions)==15
  assert not set(additions).intersection(overrides),'Selected runtime logical inputs must not silently replace component overrides'
  selected_assets={row['logicalProjectRelative']:row for row in selected_runtime['assets']}
  for logical,file in additions.items():
   assert Path(file).is_file()
   assert file==selected_assets[logical]['file'] and sha(Path(file))==selected_assets[logical]['sha256']
   assert Image.open(file).size==Image.open(PROJECT/logical).size
  overrides.update(additions)
 config={'enabled':True,'backgrounds':{x['orientation']:x['file'] for x in background['assets']},'assetOverrides':overrides,'componentManifest':str(OUT/'components-manifest.json'),'decorations':[],'fontFiles':{},'notes':'31 component overrides plus 15 selected approved-v3 actor/ability/item logical inputs when available. Eight buttons are new referenced native variants, so original pixels are not retained; source-end geometry and recommended render borders are separately recorded. Original layout/hit areas remain. Composition is not a new AI call. Six-state light/dark and real text-ink checks remain explicit.'}
 if selected_runtime:config.update({'runtimeInputManifest':str(runtime_input_file),'runtimeInputManifestSha256':sha(runtime_input_file),'selectedRuntimeInputOverrideCount':len(selected_runtime['assetOverrides'])})
 write(OUT/'components-manifest.json',{'count':len(outputs),'assets':outputs,'ingredientCrops':part_rows,'actualSpringDecorationNativeGeneration':str(generation),'actualDecorationNativeReferenceImages':refs,'newAICallsForComponentAssembly':0,'originalBoundaryChecksPassedForUnreplacedFrames':True,'newReferencedButtonVariantCount':sum(bool(x.get('newReferencedNativeButtonVariant')) for x in outputs),'allOriginalBoundaryPixelsPreserved':False if button_rows else True})
 write(VERSION/'theme-components.json',config)
 font=ImageFont.truetype(str(ART/'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'),20)
 labels=['normal','pressed','disabled'];canvas=Image.new('RGB',(1020,405),(244,239,224));draw=ImageDraw.Draw(canvas)
 for col,kind in enumerate(['primary','secondary']):
  for i,state in enumerate(labels):
   key='assets/common/button_'+kind+('' if state=='normal' else '_'+state)+'.png';im=Image.open(Path(overrides[key])).convert('RGBA');im.thumbnail((430,90),Image.Resampling.LANCZOS)
   x=col*510+16;y=i*135+32;canvas.paste(im,(x,y),im);draw.text((x,i*135+5),kind+' / '+state,font=font,fill=(24,65,52))
 canvas.save(OUT/'buttons-six-states.jpg',quality=94)
 lines=['# 春节UI组件技术组合','', '31个精确logical输入：原27种布局控件+pressed两图/vertical tab两图。8按钮改用本轮真实附图生成的主/副三态母图；保留原画布与目标九宫格数值，两端等比保形、只改无字中段宽，原边界像素不再保留。其余23控件按已有规则保留原尺寸/九宫格/边界，小红金春节饰件避让文字中心；微小箭头滑块原样继承已验青玉/象牙/暖金。','', '这些是技术组合，不是31次AI。按钮实际2次母图调用记录在candidates/spring-ui-v1-20261130/buttons；其它装饰母图调用在decorations/generation.json。旧母图未证不补造；按钮新源两端比旧九宫格边宽时另有几何保护mask，最终文字ink由重放器实际复核。','']
 for row in outputs:
  lines += ['## '+row['id'],'',f'成图：`{row["file"]}`；SHA `{row["sha256"]}`。','本次实际技术图像输入：']
  for ref in row['actualTechnicalImageInputs']:lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
  if row.get('newReferencedNativeButtonVariant'):
   lines += ['按钮母图最近AI调用实际参考（不是本组件另一次AI）：']
   for ref in row['actualNativeAIReferenceImages']:
    lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
    for inc in ref.get('includedOriginalImages',[]):lines.append(f'  - 拼图所含原图：`{inc["archivedByteIdenticalCopy"]}`：{inc["purpose"]}；创建拼图时原路径 `{inc["originalFileAtCompositeCreation"]}`。')
  if row['decorativePlacements']:
   lines += ['装饰母图最近AI调用实际参考（不是本组件另一次新AI）：']
   for ref in refs:lines.append(f'- `{ref.get("file",ref.get("path"))}`：{ref.get("purpose",ref.get("role","见真实母图调用"))}。')
  lines += [('检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。' if row.get('newReferencedNativeButtonVariant') else '检查：PNG解码、原尺寸/九宫格、原边界像素保持。')+'最终每实例文字ink保护与131页检查由重放器另记。','']
 (OUT/'README.md').write_text('\n'.join(lines).rstrip()+'\n',encoding='utf-8',newline='\n')
 print(json.dumps({'components':len(outputs),'modifiedFrames':sum(bool(x['decorativePlacements']) for x in outputs),'themeConfig':str(VERSION/'theme-components.json')},ensure_ascii=False))


if __name__=='__main__':main()
