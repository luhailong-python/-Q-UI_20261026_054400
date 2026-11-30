"""Lightweight thirty-character PNG delivery; full native sources stay in Git."""
from pathlib import Path
import hashlib, json, zipfile

ROOT=Path(__file__).resolve().parent
ART=ROOT.parents[1]


def sha(data): return hashlib.sha256(data).hexdigest()


def main():
 m=json.loads((ROOT/'main-cast-manifest.json').read_text(encoding='utf-8'))
 qa=json.loads((ROOT/'qa-final.json').read_text(encoding='utf-8'))
 assert m['combinedCount']==30 and len(m['assets'])==30 and qa['allThirtyPassed']
 out=ART/'delivery/yifu_zhen_wanyao_classic_main_cast_30_candidates_20261130.zip'
 if out.exists():raise FileExistsError('Keep frozen ZIP')
 members={}; pictures=[]; page=(ROOT/'index.html').read_text(encoding='utf-8')
 for row in m['assets']:
  name='PNG/'+row['novel']+'/'+row['name']+'.png';payload=Path(row['file']).read_bytes()
  assert sha(payload)==row['sha256'];members[name]=payload
  page=page.replace(row['relativeFile'],name)
  pictures.append({'id':row['id'],'name':row['name'],'novel':row['novel'],'file':name,'sha256':row['sha256'],'size':row['size'],'status':'透明静态候选，待用户目验'})
 members['index.html']=page.replace('href="README.md"','href="参考图清单.md"').encode('utf-8')
 members['preview.css']=(ROOT/'preview.css').read_bytes()
 for mode in ['light','dark']:members['30人总览-'+mode+'.jpg']=(ROOT/('overview-30-'+mode+'.jpg')).read_bytes()
 members['图片清单.json']=(json.dumps({'count':30,'new':18,'reusedUnchanged':12,'allNovelCharactersClaimedComplete':False,'assets':pictures},ensure_ascii=False,indent=2)+'\n').encode('utf-8')
 note='# 三部名著30名道家Q版主要人物\n\n直接打开index.html，或从PNG下的三个名著文件夹取图。30张独立透明静态候选，本轮18张新图加12张原字节复用；三部各10名。\n\n这是图片轻量包，不重复原生母图和输入参考PNG。完整原稿、实际调用参数/时间/来源与验收截图保留在项目Git的classic-main-cast-30-v1-20261130以及上一批目录；本包保存逐图实际参考绝对路径/用途和调用记录。尚未自动加入原242运行ID，不声称新增完整动作套组或三部小说所有人物完成。\n\n'
 refs=(ROOT/'README.md').read_text(encoding='utf-8').replace('../../records/reference-evidence-recheck-20261129/README.md','历史素材追溯说明.md')
 members['参考图清单.md']=(note+refs).encode('utf-8')
 members['历史素材追溯说明.md']=(ART/'records/reference-evidence-recheck-20261129/README.md').read_bytes()
 records={Path(r['file']) for r in m['actualNewCallRecords']}
 records.update(Path(r['generationRecord']) for r in m['assets'])
 records.add(ROOT.parent/'classic-heroes-v1-20261129/generation.json')
 for p in sorted(records):members['制作记录/'+p.relative_to(ART/'candidates').as_posix()]=p.read_bytes()
 prefix='classic-main-cast-30-candidates/'
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as package:
  for name,payload in sorted(members.items()):package.writestr(prefix+name,payload)
 with zipfile.ZipFile(out) as package:
  assert package.testzip() is None
  for name,payload in members.items():assert sha(package.read(prefix+name))==sha(payload)
 digest=sha(out.read_bytes());out.with_suffix('.zip.sha256').write_text(digest+'  '+out.name+'\n',encoding='ascii')
 report={'file':str(out),'bytes':out.stat().st_size,'sha256':digest,'pngCount':30,'entryCount':len(members),'allEntryCrcAndShaPassed':True,
         'portableIndexPathsRewrittenToPackagedPngs':True,'mastersAndOriginalReferencePngsStayInGit':True,
         'entries':[{'file':prefix+n,'sha256':sha(b),'bytes':len(b)} for n,b in sorted(members.items())]}
 (ART/'records/classic-main-cast-30-package-20261130.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
 print(json.dumps({k:report[k] for k in ['file','bytes','sha256','pngCount','entryCount']},ensure_ascii=False))


if __name__=='__main__':main()
