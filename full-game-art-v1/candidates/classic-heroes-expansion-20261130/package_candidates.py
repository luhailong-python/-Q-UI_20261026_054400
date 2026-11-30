"""Make a portable picture-only package with twelve PNGs, previews and provenance."""
from pathlib import Path
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parent
ART = ROOT.parents[1]
BOOKS = {'three-kingdoms':'三国演义','water-margin':'水浒传','journey-west':'西游记'}
OLD_GROUPS = {'guan-yu':'three-kingdoms','wu-song':'water-margin','sun-wukong':'journey-west'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    manifest = json.loads((ROOT/'candidate-manifest.json').read_text(encoding='utf-8'))
    assert manifest['newCount'] == 9 and manifest['combinedCount'] == 12
    archive = ART/'delivery/yifu_zhen_wanyao_classic_heroes_12_candidates_20261130.zip'
    if archive.exists():
        raise FileExistsError('Preserve existing delivery ZIP')
    members = {}
    entries = []
    page = (ROOT/'index.html').read_text(encoding='utf-8')
    for row in manifest['existingAssets']+manifest['newAssets']:
        group = row.get('novelGroup', OLD_GROUPS.get(row['id']))
        name = 'PNG/'+BOOKS[group]+'/'+row['name']+'.png'
        payload = Path(row['file']).read_bytes()
        assert sha(payload) == row['sha256']
        members[name] = payload
        page = page.replace(row['relativeFile'], name)
        entries.append({'name':row['name'],'novel':BOOKS[group],'file':name,'sha256':sha(payload),'size':row['size'],'alphaRange':row['alphaRange']})
    page = page.replace('../classic-heroes-v1-20261129/README.md','参考图清单.md')
    members['index.html'] = page.encode('utf-8')
    members['preview.css'] = (ROOT/'preview.css').read_bytes()
    members['12人总览.jpg'] = (ROOT/'overview-12.jpg').read_bytes()
    members['图片清单.json'] = (json.dumps({'count':12,'new':9,'reusedUnchanged':3,'status':'独立透明静态候选，待用户目验','notAllCharactersOfThreeNovels':True,'assets':entries},ensure_ascii=False,indent=2)+'\n').encode('utf-8')
    note = '# 十二名道家Q版人物透明图\n\n直接打开index.html，或按PNG下的三国演义/水浒传/西游记文件夹取图。12张均为独立透明PNG；本轮9张新增、3张原样复用。\n\n这是轻量图片交付包。实际参考绝对路径与用途见下文；原生母图、输入参考原文件、完整生成请求和验收截图保留在同项目Git的candidates/classic-heroes-expansion-20261130与上一批目录。包内不重复原稿，不代表人物完整动画或已接入原242运行资源。\n\n'
    members['参考图清单.md'] = (note+(ROOT/'README.md').read_text(encoding='utf-8')).encode('utf-8')
    for group in BOOKS:
        for p in (ROOT/group).glob('*generation.json'):
            members['制作记录/'+group+'/'+p.name] = p.read_bytes()
    for name in ['generation.json','spacing-generation.json']:
        members['制作记录/首组三人/'+name] = (ROOT.parent/'classic-heroes-v1-20261129'/name).read_bytes()
    prefix = 'classic-heroes-12-candidates/'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as package:
        for name,payload in sorted(members.items()):
            package.writestr(prefix+name,payload)
    with zipfile.ZipFile(archive) as package:
        assert package.testzip() is None
        for name,payload in members.items():
            assert sha(package.read(prefix+name)) == sha(payload)
    digest = sha(archive.read_bytes())
    archive.with_suffix('.zip.sha256').write_text(digest+'  '+archive.name+'\n',encoding='ascii')
    report = {'file':str(archive),'bytes':archive.stat().st_size,'sha256':digest,'pngCount':12,'entryCount':len(members),
              'allEntriesCrcAndShaVerified':True,'standalonePreviewPathsRewrittenToPackagedPngs':True,
              'rawSourcesRemainInProjectGit':True,'entries':[{'file':prefix+n,'sha256':sha(b),'bytes':len(b)} for n,b in sorted(members.items())]}
    (ART/'records/classic-heroes-12-candidate-package-20261130.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({k:report[k] for k in ['file','bytes','sha256','pngCount','entryCount']},ensure_ascii=False))


if __name__ == '__main__':
    main()
