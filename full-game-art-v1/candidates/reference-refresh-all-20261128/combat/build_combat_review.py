from __future__ import annotations
import hashlib,json
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
AUDIT=json.loads((ROOT/'records/history-reference-review/audit.json').read_text('utf-8-sig'))
GROUPS={g['group']:g for g in AUDIT['groups']}
SELECT=[('fx_explosion',4),('fx_firefield',5),('particles-v2',6),('pickups',7),('projectiles_a',8),('projectiles_b',9),('weapons',10)]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def metrics(path,rows,cols,items):
 im=Image.open(path).convert('RGBA');a=np.asarray(im)[:,:,3];w,h=im.size
 edges=np.concatenate([a[0,:],a[-1,:],a[:,0],a[:,-1]])
 cells=[]
 for n in range(rows*cols):
  x0=round((n%cols)*w/cols);x1=round((n%cols+1)*w/cols);y0=round((n//cols)*h/rows);y1=round((n//cols+1)*h/rows)
  c=a[y0:y1,x0:x1];ed=np.concatenate([c[0,:],c[-1,:],c[:,0],c[:,-1]]);yy,xx=np.where(c>=16)
  bbox=[int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)] if len(xx) else None
  cells.append({'index':n,'expectedOccupied':n<items,'rect':[x0,y0,x1,y1],'alpha16BoundsWithinCell':bbox,'edgeAlphaMax':int(ed.max()),'edgePixelsAlphaAbove16':int((ed>16).sum()),'solidPixelsAlphaAtLeast128':int((c>=128).sum())})
 return {'nativeSize':[w,h],'mode':im.mode,'alphaRange':[int(a.min()),int(a.max())],'fullyTransparentPixelPercent':round(float((a==0).mean()*100),4),'outerEdgeAlphaMax':int(edges.max()),'outerEdgePixelsAlphaAbove16':int((edges>16).sum()),'nativeGrid':[cols,rows],'cells':cells,'trueAlpha':int(a.min())==0 and int(a.max())>0,'cellBoundaryAlphaAbove16':sum(c['edgePixelsAlphaAbove16'] for c in cells),'interpretation':'Numerical evidence only; does not prove pivots, playback or game approval.'}
records=[]
for stem,group_no in SELECT:
 request=json.loads((HERE/(stem+'.request.json')).read_text('utf-8'));review=json.loads((HERE/(stem+'.review.json')).read_text('utf-8'))
 g=GROUPS[group_no];p=HERE/(stem+'-candidate.png');refs=[]
 for idx,path in enumerate(request['refs']):
  if path.endswith('hero_daotong.png'):purpose='已采用道童的玉绿/象牙/暖金、手绘材质和柔和轮廓；不把人物画入道具图。'
  elif 'dagger-horizontal-v2' in path:purpose='用户已确认的象牙缠柄、玉绿云护手、朱砂刃槽匕首设计；覆盖旧母图匕首身份。'
  elif stem=='particles-v2' and idx==0:purpose='实际打开的初版候选作为精确编辑目标，保留六粒子和布局、收紧光雾。初版有旧粒子母图及道童的真实输入链。'
  else:purpose='本项目已采用同类原母图，锁定身份、格子、数量、顺序、朝向、语义色和美术连续性。'
  refs.append({'path':path,'sha256':sha(path),'purpose':purpose,'actuallyViewedBeforeCall':True,'viewEvidence':'view_image tool image actually opened before corresponding builtin call','viewRecordedAfterAtUtc':request['viewedAtUtc'],'actuallyAttached':True})
 rows=3 if stem=='pickups' else 2
 rec={'schemaVersion':1,'group':group_no,'id':stem,'status':'candidate-awaiting-user-visual-review','file':str(p),'sha256':sha(p),'sourceGroup':'combat','oldSource':g['source'],'oldSourceSha256':sha(g['source']),'historicalSourceInputKind':'text-only-no-attached-image','historicalRecordsModified':False,'formalDerivedAssets':g['formalDerivedAssets'],'generation':{'tool':'image_gen.imagegen','route':'builtin','operation':'image-reference-guided-edit','requestedConfig':{'model':'gpt-image-2.5-sunburst','quality':'max'},'actualModel':None,'actualQuality':None,'unverifiedReason':'Builtin exposes no model/quality selector or metadata.','actualSubmittedToolArguments':request['args'],'startedAtUtc':request['startedAtUtc'],'completedAtUtc':review['completedAtUtc'],'generatedOriginal':review['generatedOriginal'],'originalOutputByteIdentical':sha(review['generatedOriginal'])==sha(p)},'references':refs,'technicalReview':metrics(p,rows,3,len(g['formalDerivedAssets'])),'visualReview':review['visualReview'],'userVisualApproval':False,'formalReplacement':False,'unityImported':False,'pivotRegistered':False,'animationPlaybackVerified':False}
 if stem=='particles-v2':rec.update(previousCandidate='particles-candidate.png',previousCandidateStatus='rejected-broad-alpha-haze')
 old=Image.open(g['source']).convert('RGBA');new=Image.open(p).convert('RGBA');rec['candidateSameBytesAsOld']=sha(p)==sha(g['source']);rec['sameNativeSizeAsOld']=old.size==new.size
 if old.size==new.size:rec['changedPixelPercentFromOld']=round(float(np.any(np.asarray(old)!=np.asarray(new),axis=2).mean()*100),4)
 (HERE/(stem+'.generation.json')).write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');records.append(rec)
rejected={'id':'particles-v1','file':str(HERE/'particles-candidate.png'),'sha256':sha(HERE/'particles-candidate.png'),'status':'rejected-broad-alpha-haze','technicalReview':metrics(HERE/'particles-candidate.png',2,3,6),'reason':'Transparent pixels7.63%, outer alpha max50; broad fog overlaps gutters. Actual imagegen edit v2 replaces it as selected candidate.','actualReferencesEvidence':'particles.request.json and particles.review.json','formalReplacement':False}
manifest={'schemaVersion':1,'recordedAtUtc':datetime.now(timezone.utc).isoformat(),'scope':'Seven historical combat source groups4–10, 44 formal derived file IDs. Candidates only.','selectedCandidateCount':7,'generatedImageCount':8,'formalDerivedFileIdCount':44,'allSelectedHaveActuallyViewedAndAttachedImageInputs':True,'allSelectedTrueAlpha':all(r['technicalReview']['trueAlpha'] for r in records),'allSelectedNativeSizeMatchesOld':all(r['sameNativeSizeAsOld'] for r in records),'allSelectedDifferFromOldBytes':all(not r['candidateSameBytesAsOld'] for r in records),'actualModel':None,'actualQuality':None,'userVisualApproval':False,'formalFilesChanged':False,'unityImported':False,'records':records,'rejectedCandidates':[rejected]}
(HERE/'combat-refresh-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',18)
for sheet_id,start in enumerate(range(0,len(records),4),1):
 subset=records[start:start+4];sheet=Image.new('RGB',(1590,len(subset)*390+70),'#e7e2d9');d=ImageDraw.Draw(sheet)
 d.text((20,12),'旧母图 / 新候选浅底 / 新候选深底（待目验，非正式替换）',fill='#1c3f37',font=font)
 for n,rec in enumerate(subset):
  top=70+n*390;d.text((20,top-26),f"组{rec['group']:02}  {rec['id']}",fill='#1c3f37',font=font)
  for col,(src,color) in enumerate([(rec['oldSource'],'#f4eee2'),(rec['file'],'#f4eee2'),(rec['file'],'#20342e')]):
   plate=Image.new('RGBA',(510,342),color);im=Image.open(src).convert('RGBA');im.thumbnail((500,332),Image.Resampling.LANCZOS)
   plate.alpha_composite(im,((510-im.width)//2,(342-im.height)//2));sheet.paste(plate.convert('RGB'),(20+col*520,top))
 sheet.save(HERE/f'combat-comparison-{sheet_id:02}.jpg',quality=93,subsampling=0)
tick=chr(96)
lines=['# 战斗七组实际附参考重制候选','','7个源组、44个现有正式派生文件ID。内置image_gen实际出图8次；粒子初版因过宽光雾未通过，v2替代它作为候选。','','新图等待用户目验，没有改写正式图、冻结ZIP、历史记录或Unity。配置目标gpt-image-2.5-sunburst/max；实际型号质量未返回，均为null。request JSON保存实际prompt/参数，generation JSON保存完整参考/源组/派生ID/技术证据。','','## 参考图（逐图实际输入）','']
for rec in records:
 lines += [f"### {rec['id']}",'',f"成图：{tick}{rec['file']}{tick}",f"尺寸：{rec['technicalReview']['nativeSize']}；SHA256：{tick}{rec['sha256']}{tick}",'']
 for ref in rec['references']:lines += [f"- {tick}{ref['path']}{tick} — {ref['purpose']} 已实际打开并作为referenced_image_paths附入；SHA256 {tick}{ref['sha256']}{tick}"]
 lines += ['',f"检查：{rec['visualReview']['finding']}",f"全透明像素{rec['technicalReview']['fullyTransparentPixelPercent']}%；Alpha{rec['technicalReview']['alphaRange']}；外缘最大Alpha{rec['technicalReview']['outerEdgeAlphaMax']}；单格边缘Alpha>16像素累计{rec['technicalReview']['cellBoundaryAlphaAbove16']}。真实Alpha不等于切片/轴点/Unity验收。",'']
lines += ['## 未选初版粒子的实际参考','',f"成图：{tick}{rejected['file']}{tick}；状态rejected-broad-alpha-haze；保留请求原始证据，不作为第8组。",'']
for path in json.loads((HERE/'particles.request.json').read_text('utf-8'))['refs']:lines += [f"- {tick}{path}{tick} — 旧粒子母图锁定六用途/布局，或道童锁定颜色材质；实际打开并作为图像输入；SHA256 {tick}{sha(path)}{tick}。"]
lines += ['','## 交付边界','','- 数量、顺序、轮廓已按实际成图检查。没有参考拼图输入；JPG只是对比预览。','- 发光图仍须具体切片和原场景播放。粒子v2收紧光雾，未冒称已通过运行验收。','- 武器母图的新匕首也属于新候选；用户批准的独立匕首由主代理接入。','- 没有把旧纯文母图补记为当时已附图。','']
(HERE/'README.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({k:manifest[k] for k in ['selectedCandidateCount','generatedImageCount','formalDerivedFileIdCount','allSelectedTrueAlpha','allSelectedNativeSizeMatchesOld','allSelectedDifferFromOldBytes']},ensure_ascii=False))
for r in records:print(r['id'],r['technicalReview']['outerEdgeAlphaMax'],r['technicalReview']['cellBoundaryAlphaAbove16'],r.get('changedPixelPercentFromOld'))
