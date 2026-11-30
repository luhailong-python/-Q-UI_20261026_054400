"""Bind thirty real PNGs and their actual referenced calls; never modify earlier art."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, os, re, shutil
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ART = ROOT.parents[1]
PROJECT = ART.parent
BOOKS = {
 'three-kingdoms': ('三国演义', ['liu-bei','guan-yu','zhang-fei','zhao-yun','zhuge-liang','cao-cao','sun-quan','lu-bu','zhou-yu','diao-chan']),
 'water-margin': ('水浒传', ['song-jiang','wu-yong','chao-gai','li-kui','wu-song','lin-chong','lu-zhishen','yan-qing','gong-sun-sheng','hu-sanniang']),
 'journey-west': ('西游记', ['sun-wukong','tang-sanzang','zhu-bajie','sha-wujing','xiao-bai-long','guan-yin','niu-mo-wang','tie-shan-gong-zhu','hong-hai-er','bai-gu-jing'])}


def read(p): return json.loads(p.read_text(encoding='utf-8-sig'))


def sha(p):
 with p.open('rb') as stream: return hashlib.file_digest(stream,'sha256').hexdigest()


def rel(p): return os.path.relpath(p,ROOT).replace('\\','/')


def write(p,v): p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')


def inspect(row, group, is_new):
 p=Path(row['file']).resolve()
 assert p.is_relative_to(PROJECT) and p.is_file() and sha(p)==row['sha256']
 with Image.open(p) as im:
  im.load(); assert im.mode=='RGBA'
  a=im.getchannel('A'); assert a.getextrema()[0]==0 and a.getextrema()[1]>240
  w,h=im.size
  assert max(a.crop(b).getextrema()[1] for b in [(0,0,w,1),(0,h-1,w,h),(0,0,1,h),(w-1,0,w,h)])==0
  size=list(im.size)
 record=Path(row['generationRecord']); native=Path(row['nativeSource'])
 assert record.is_relative_to(PROJECT) and native.is_relative_to(PROJECT)
 assert sha(record)==row['generationRecordSha256'] and sha(native)==row['nativeSha256']
 gen=read(record); args=gen['actualSubmittedToolArguments']; assert gen['actualCallCompleted']
 actual=args['referenced_image_paths']; assert isinstance(actual,list) and actual
 refs=[]
 for ref in row['actualReferenceImages']:
  file=ref.get('file',ref.get('path')); q=Path(file)
  assert file in actual and q.resolve().is_relative_to(PROJECT) and sha(q)==ref['sha256']
  refs.append({'file':file,'purpose':ref.get('purpose',ref.get('role','见真实调用记录')),'sha256':ref['sha256']})
 assert set(actual)=={r['file'] for r in refs}
 return dict(row,novelGroup=group,novel=BOOKS[group][0],relativeFile=rel(p),size=size,
             generationRecord=str(record),generationRecordSha256=sha(record),actualReferenceImages=refs,
             newInThisBatch=is_new,technicalChecksPassed=True,userVisualAccepted=False,inExistingRuntime242=False)


def main():
 selected={}; ledgers=[]; group_reports=[]
 previous=read(ROOT.parent/'classic-heroes-expansion-20261130/candidate-manifest.json')
 first=read(ROOT.parent/'classic-heroes-v1-20261129/candidate-manifest.json')
 for old in previous['existingAssets']+previous['newAssets']:
  row=dict(old); group=next(k for k,v in BOOKS.items() if row['id'] in v[1])
  if row['id'] in {'guan-yu','wu-song','sun-wukong'}:
   row['nativeSource']=first['nativeFile'];row['nativeSha256']=first['nativeSha256']
   row['generationRecord']=row['generationEvidence'];row['generationRecordSha256']=sha(Path(row['generationEvidence']))
   row['actualReferenceImages']=read(Path(row['generationEvidence']))['references']
  else:
   row['generationRecord']=row['nativeGenerationRecord'];row['generationRecordSha256']=row['nativeGenerationRecordSha256']
   row['actualReferenceImages']=row['actualReferenceImagesForLastNativeAICall']
  selected[row['id']]=inspect(row,group,False)
 assert len(selected)==12
 for group in BOOKS:
  path=ROOT/group/'assets.json'; data=read(path); assert len(data['assets'])==6 and data['allTechnicalChecksPassed']
  group_reports.append({'file':str(path),'sha256':sha(path),'count':6,'originalDataPreserved':True})
  for row in data['assets']:
   assert row['id'] not in selected
   selected[row['id']]=inspect(row,group,True)
  for path in sorted((ROOT/group).rglob('*.json')):
   d=read(path)
   if isinstance(d,dict) and d.get('actualCallCompleted') is True and isinstance(d.get('actualSubmittedToolArguments'),dict):
    ledgers.append({'file':str(path),'sha256':sha(path),'startedAtUtc':d.get('startedAtUtc'),
                    'completedAtUtc':d.get('completedAtUtc'),'actualSubmittedToolArguments':d['actualSubmittedToolArguments']})
 assert len(selected)==30 and len(ledgers)==8
 ordered=[selected[i] for title,ids in BOOKS.values() for i in ids]
 base=read(ART/'records/picture-delivery-acceptance-20261129.json')
 assert base['pictureDeliverablesCompleteForConfiguredScope']
 assert sha(ART/'records/runtime-art-manifest-v3.json')==base['runtimeManifest']['sha256']
 manifest={'createdAtUtc':datetime.now(timezone.utc).isoformat(),'scope':'Thirty selected principal-character static picture candidates;10 per novel;18new+12byte-identical previous exports.',
  'combinedCount':30,'newCount':18,'reusedCount':12,'actualNewAICallsCompleted':len(ledgers),'actualModel':None,'actualQuality':None,
  'assets':ordered,'groupReports':group_reports,'actualNewCallRecords':ledgers,'allThirtyPngsDecodedAndHashMatched':True,
  'allSelectedNativeCallsHadRealImageInputs':True,'allNovelCharactersClaimedComplete':False,'allUserVisualAccepted':False,
  'baseConfiguredPictureScopeComplete':True,'baseRuntimeIdCountUnchanged':242,'frozenUiCountUnchanged':131,
  'wholeGameOrNewCharacterAnimationClaimed':False,'historical41NativeCallEvidenceGapPreserved':True}
 write(ROOT/'main-cast-manifest.json',manifest)
 with (ROOT/'main-cast-files.csv').open('w',encoding='utf-8-sig',newline='') as stream:
  writer=csv.DictWriter(stream,['id','name','novel','file','sha256','newInThisBatch','actualReferenceImages']);writer.writeheader()
  for row in ordered: writer.writerow({k:json.dumps(row[k],ensure_ascii=False) if isinstance(row[k],list) else row[k] for k in writer.fieldnames})
 lines=['# 三国、水浒、西游记 · 30名主要人物静态原画候选','',
  '本批为每部10名的主要人物选择，共30张透明静态人物图：18张本轮新制，12张先前成图原字节复用。不是三部小说所有人物清单，也不是新增完整动作套组；未自动加入原242个运行ID，用户视觉采用待确认。','',
  '原游戏配置所需242项正式资源、131张UI、原11身份44帧的图片范围已完成；本批只扩展人物图片，不以玩法/设备终验作为还欠图片。原UI、旧PNG、已绑定Unity清单和冻结ZIP未改动。','',
  '本轮真实完成8次内置附图调用：6张人物母图加水浒A透明背景修复、西游B外缘柔晕修复。原问题稿和实际空/错误Alpha事实保留，修正同样实际打开并附入目标原图；没有代码抠语义背景。实际型号/质量未披露，记录null。','',
  '统一沿用本项目道家Q版的2.5头身、玉绿/象牙/暖金与细腻手绘衣纹，保留各自小说身份、典型持物；没有使用三国志11或现成游戏影视角色素材。代码只做记录明确的技术切片、预乘Alpha缩放/留白、Alpha<=1尾值处理。','',
  '关于“所有图都有参考”：本批30张所选母图最近AI调用的真实附图均已核对；不能把这句话扩大为所有历史母图当年都附图。旧41项已验复用素材的原始调用证据仍未全证，另8项只到当时会话说明，5项为程序资源；见 [旧素材参考追溯](../../records/reference-evidence-recheck-20261129/README.md)。131张UI为有实际依赖的技术排版，不虚构131次独立生图。','',
  '## 每张成图的实际参考图与用途','']
 for row in ordered:
  lines += ['### '+row['novel']+' · '+row['name'],'',f'成图：`{row["file"]}`；尺寸{row["size"]}；SHA `{row["sha256"]}`。',
   f'所选原生母图：`{row["nativeSource"]}`；真实调用：`{row["generationRecord"]}`。','',
   '参考图（所选母图最近一次AI调用真正附入，本PNG为技术派生，不是另一次独立生图）：']
  for ref in row['actualReferenceImages']: lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
  ancestors=row.get('ancestralStyleReferencesNotSimultaneousLastInputs',row.get('ancestralReferenceImages',[]))
  if row['id']=='zhu-bajie':ancestors=[{'file':str(ART/'candidates/reference-refresh-all-20261128/ui-environment/21-hero-roster.png'),'purpose':'上一母图调用中的祖先风格输入，不是最后修正调用的同时输入'}]
  if row['id'] in {'guan-yu','wu-song','sun-wukong'}:ancestors=[{'file':row['ancestralStyleInputForFirstAICall'],'purpose':'祖先母图调用的比例色材输入，不冒称本次同时输入'}]
  if ancestors:
   lines += ['','祖先参考（上游调用，非最后一次同时输入）：']
   for ref in ancestors: lines.append(f'- `{ref.get("file",ref.get("path"))}`：{ref.get("purpose","见祖先真实调用记录")}。')
  lines += ['','检查：真实RGBA、独立解码、尺寸/来源/输出SHA、四边Alpha0通过；同组浅深底与人物身份/完整持物已实际打开检查。'+('本轮新增。' if row['newInThisBatch'] else '先前成图按字节复用。'),'']
 (ROOT/'README.md').write_text('\n'.join(lines).rstrip()+'\n',encoding='utf-8',newline='\n')
 source=ROOT.parent/'classic-heroes-expansion-20261130/index.html'; page=source.read_text(encoding='utf-8')
 books=[]
 for group,(title,ids) in BOOKS.items():
  books.append({'id':group,'title':title,'subtitle':'10名主要人物静态候选','people':[[i,selected[i]['name'],selected[i]['relativeFile'],'本批新增' if selected[i]['newInThisBatch'] else '先前候选'] for i in ids]})
 start=page.index('  const books = [');end=page.index('  const roster =',start)
 page=page[:start]+'  const books = '+json.dumps(books,ensure_ascii=False,indent=2)+';\n'+page[end:]
 page=page.replace('十二位名著人物候选','三十位名著主要人物候选').replace('三部名著，十二位人物','三部名著，三十位主要人物').replace('正在检查 12 张候选图','正在检查 30 张候选图')
 page=page.replace('${ready} / 12 张','${ready} / ${cards.length} 张').replace('ready < 12 ?', 'ready < cards.length ?')
 page=re.sub(r'(<p class="intro">).*?(</p>)',r'\g<1>每部10名，共30名主要人物的独立静态候选：本轮18张新图加12张原样复用。尚待用户视觉采用；未自动并入原242个运行资源，不是新增动作套组。\2',page,count=1,flags=re.S)
 page=re.sub(r'<p>已有首组三人的逐图来源：.*?</p>','<p>每张成图实际参考、来源与检查：<a href="README.md">逐图参考清单</a>。</p>',page,count=1,flags=re.S)
 (ROOT/'index.html').write_text(page,encoding='utf-8',newline='\n');shutil.copyfile(source.parent/'preview.css',ROOT/'preview.css')
 font=ImageFont.truetype(str(ART/'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'),20)
 titlefont=ImageFont.truetype(str(ART/'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'),25)
 for suffix,bg,ink in [('light',(245,240,226),(27,75,61)),('dark',(20,48,45),(241,226,186))]:
  canvas=Image.new('RGB',(1100,1740),bg);draw=ImageDraw.Draw(canvas)
  for block,(group,(title,ids)) in enumerate(BOOKS.items()):
   y0=block*580;draw.text((22,y0+8),title+' · 10人',font=titlefont,fill=ink)
   for k,ident in enumerate(ids):
    row=selected[ident];im=Image.open(row['file']).convert('RGBA');im=im.crop(im.getchannel('A').getbbox());im.thumbnail((194,215),Image.Resampling.LANCZOS)
    x=(k%5)*220;y=y0+48+(k//5)*264
    canvas.paste(im,(x+(220-im.width)//2,y+(220-im.height)),im);draw.text((x+110,y+240),row['name'],font=font,fill=ink,anchor='mm')
  canvas.save(ROOT/('overview-30-'+suffix+'.jpg'),quality=94)
 print(json.dumps({'verifiedRealPngs':30,'new':18,'reused':12,'actualNewCalls':len(ledgers),'allReferencesAndNativeHashesPassed':True},ensure_ascii=False))


if __name__=='__main__':main()
