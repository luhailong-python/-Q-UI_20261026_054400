"""Package the completed Spring Festival pictures without duplicating PNGs in Git.

The PNGs remain locally usable.  The lossless ZIP is their Git/LFS recovery copy;
HTML, manifests, recipes, native inputs and previews are tracked independently.
This is a review-stage package, never an automatic visual approval.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
from html import escape
from urllib.parse import quote
import hashlib
import json
import os
import zipfile

from PIL import Image, ImageDraw, ImageFont

VERSION = Path(__file__).resolve().parents[1]
ART = VERSION.parent
PROJECT = ART.parent
CAST = ART / 'candidates/classic-main-cast-30-v1-20261130/portraits-v1'
CARDS = CAST.parent/'cards-v1'
CANDIDATES = ART / 'candidates/spring-ui-v1-20261130'
DELIVERY = ART / 'delivery/yifu_zhen_wanyao_spring_ui_and_portraits_stage_20261130.zip'


def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def sha(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def write(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def url(p):
    return quote(os.path.relpath(p, VERSION).replace('\\', '/'), safe='/')


def review_html(rows):
    cards = []
    for i, row in enumerate(rows):
        p = Path(row['file'])
        layout = read(p.with_suffix('.layout.json'))
        label = f"{row['group']} / {row['screen']} / {row['orientation']}"
        refs = '\n'.join(f"{r['file']} — {r['purpose']}" for r in row['references'])
        cards.append(
            f'<article data-orientation="{escape(row["orientation"])}" data-group="{escape(row["group"])}" '
            f'data-search="{escape(label + " " + str(layout.get("state", "")))}">'
            f'<a href="{url(p)}" target="_blank"><img loading="lazy" src="{url(p)}" alt="{escape(label)}"></a>'
            f'<h2>{i+1:03d} · {escape(label)}</h2><p>{escape(str(layout.get("state", "")))}</p>'
            f'<a href="{url(p.with_suffix(".layout.json"))}">布局与逐图输入记录</a>'
            f'<details><summary>参考图／实际合成输入</summary><pre>{escape(refs)}</pre></details></article>'
        )
    html = '''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>一符镇万妖 · 春节界面审图</title><style>
*{box-sizing:border-box}body{margin:0;background:#f5efdf;color:#244b43;font:16px/1.6 system-ui,sans-serif}
header{padding:22px;max-width:1500px;margin:auto}h1{margin:0;color:#8f3028;font-size:26px}p{margin:.4em 0}
nav{display:flex;gap:10px;flex-wrap:wrap;margin:15px 0}select,input{font:inherit;padding:8px;border:1px solid #b5b396;border-radius:7px;max-width:100%}
main{max-width:1500px;margin:auto;padding:0 20px 30px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(350px,100%),1fr));gap:18px}
article{border:1px solid #c4b48b;border-radius:10px;overflow:hidden;background:#fffaf0;padding-bottom:12px}article img{width:100%;height:290px;object-fit:contain;background:#dfd7c6;display:block}article h2{font-size:15px;margin:10px 12px 0}article p,article>a:not(:first-child),details{margin:5px 12px;font-size:13px}a{color:#245c51}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:11px}article[hidden]{display:none}
@media(max-width:500px){header{padding:14px}main{padding:0 12px 20px}article img{height:auto;max-height:520px}}
</style><header><h1>一符镇万妖 · 道家Q版春节界面</h1>
<p>131张界面与状态的无损原图。点击图片查看全尺寸；本批为待视觉验收的阶段成果。</p>
<p><a href="picture-references.json">逐张参考清单</a> · <a href="delivery-manifest.json">交付清单</a> · <a href="../candidates/classic-main-cast-30-v1-20261130/portraits-v1/overview-light.jpg">30名人物头像</a> · <a href="../candidates/classic-main-cast-30-v1-20261130/cards-v1/README.md">30张图鉴候选卡面</a></p>
<nav><select id="orientation"><option value="">全部方向</option><option value="landscape">横屏</option><option value="portrait">竖屏</option></select>
<select id="group"><option value="">全部界面</option><option value="preserved">原界面扩展</option><option value="functional">战斗及功能界面</option></select>
<input id="search" aria-label="搜索界面" placeholder="搜索名称或状态"><span id="count"></span></nav></header><main>'''
    html += '\n'.join(cards)
    html += '''</main><script>
const cards=[...document.querySelectorAll('article')],o=document.querySelector('#orientation'),g=document.querySelector('#group'),s=document.querySelector('#search');
function filter(){let n=0;for(const c of cards){c.hidden=!!((o.value&&c.dataset.orientation!==o.value)||(g.value&&c.dataset.group!==g.value)||(s.value&&!c.dataset.search.toLowerCase().includes(s.value.toLowerCase())));if(!c.hidden)n++}document.querySelector('#count').textContent=n+' / '+cards.length;}
for(const e of [o,g,s])e.addEventListener('input',filter);filter();
</script></html>'''
    (VERSION/'index.html').write_text(html, encoding='utf-8', newline='\n')


def main():
    report_path = VERSION/'render-report-spring.json'
    report = read(report_path)
    assert report['passed'] and report['replayedScreens'] == 131
    assert report['originalFilesUnchanged'] and report['businessTextPreservedCount'] == 131
    assert report['springInputsConfigured'] and report['sourcePngSnapshotCount'] == 78
    components = read(VERSION/'components/components-manifest.json')
    assert components['count'] == 31
    portraits = read(CAST/'manifest.json')
    assert portraits['count'] == 30 and not portraits['newAIGeneration']
    cards=read(CARDS/'manifest.json')
    assert cards['count']==30 and not cards['newAIGeneration']
    fullbody_manifest=CAST.parent/'main-cast-manifest.json'
    fullbodies=read(fullbody_manifest)
    assert fullbodies['combinedCount']==30
    rows = []
    for output in report['outputs']:
        p=Path(output['file']); assert p.is_relative_to(VERSION/'designs/spring')
        assert sha(p)==output['sha256']
        protection=output['textProtection']
        assert protection['passed'] and protection['springDecorationInkOverlapPixels']==0, output['screen']
        layout=read(p.with_suffix('.layout.json'))
        original=read(Path(layout['legacyFrozenLayout']))
        for key in ['screen','orientation','state','canvas','content','texts']:
            assert layout.get(key)==original.get(key), (output['screen'],key)
        with Image.open(p) as im:
            im.load(); assert list(im.size)==output['size']
        references=[];seen=set()
        for dep in output['technicalImageInputs']:
            file=dep.get('actualInputSourceFile') or dep.get('readFile')
            digest=dep.get('actualInputSourceSha256') or dep.get('readSha256')
            if not file or (file,digest) in seen: continue
            recovery=dep.get('recoveryFile') or file
            recovery_digest=dep.get('recoverySha256') or digest
            source=Path(recovery); assert source.is_file() and sha(source)==recovery_digest==digest
            seen.add((file,digest))
            references.append({'file':file,'sha256':digest,'readFile':dep.get('readFile'),'recoveryFile':recovery,'recoverySha256':recovery_digest,
                               'purpose':'该界面的实际像素合成输入；非本界面单独AI调用。','themeInput':bool(dep.get('themeInput'))})
        assert references, output['screen']
        per_image=p.with_suffix('.references.json');assert per_image.is_file()
        rows.append(dict(output,references=references,layoutFile=str(p.with_suffix('.layout.json')),layoutSha256=sha(p.with_suffix('.layout.json')),
                         perImageReferenceFile=str(per_image),perImageReferenceSha256=sha(per_image)))
    counts=Counter(x['orientation'] for x in rows);assert counts=={'landscape':65,'portrait':66}
    for row in portraits['assets']:
        assert sha(Path(row['file']))==row['sha256']
    for row in cards['assets']:
        assert sha(Path(row['file']))==row['sha256']
    for row in fullbodies['assets']:
        assert sha(Path(row['file']))==row['sha256']
    refs={'scope':'131张春节UI逐图实际像素输入；AI母图实际输入另见native generation记录，旧图历史证据不足不补记。',
          'newAICallsForCompositions':0,'images':rows,'componentMotherReferencesFile':str(VERSION/'components/components-manifest.json'),
          'backgroundMotherGenerationFiles':[str(CANDIDATES/'backgrounds'/f'{o}-generation.json') for o in ['landscape','portrait']],
          'historicalEvidenceCaveat':'原242运行清单追溯中的41项旧AI调用附图证据仍未齐，另8项仅会话说明；这是此前运行资产审计范围，不能当作本轮78项UI输入中的缺证数量。已有采用事实保留，不补记历史附图。',
          'currentUiSourceSelection':{'acceptedSourcePngCount':78,'themeConfiguredSelectionCount':50,'historicalOriginalSelectionCount':28}}
    write(VERSION/'picture-references.json',refs)
    manifest={'createdAtUtc':datetime.now(timezone.utc).isoformat(),'status':'production-complete-awaiting-user-visual-review',
              'scope':'道家Q版春节UI131张、31控件、春节饰件、30名名著人物专用头像和图鉴候选卡面；保持独立版本，不自动替换冻结原图。',
              'counts':{'ui':131,'landscape':65,'portrait':66,'components':31,'characterFullBodyPictures':30,'characterPortraits':30,'characterCards':30},
              'renderReport':str(report_path),'renderReportSha256':sha(report_path),'ui':rows,'portraitsManifest':str(CAST/'manifest.json'),
              'portraitsManifestSha256':sha(CAST/'manifest.json'),'userVisualAccepted':False,'wholeGameFinalClaimed':False,
              'cardsManifest':str(CARDS/'manifest.json'),'cardsManifestSha256':sha(CARDS/'manifest.json'),
              'fullBodyManifest':str(fullbody_manifest),'fullBodyManifestSha256':sha(fullbody_manifest),
              'newCharactersPlayable':False,'windowsFontsRedistributed':False,
              'recovery':'ZIP内保存全部131张无损PNG和布局，解压到full-game-art-v1；无需重新渲染或安装字体即可使用图片。'}
    write(VERSION/'delivery-manifest.json',manifest)
    review_html(rows)
    (VERSION/'README.md').write_text('''# 一符镇万妖 · 春节UI与人物头像阶段交付

打开 index.html 审阅131张春节界面；点击图片查看完整PNG。30名人物全身原画、专用头像和图鉴候选卡面随包；头像和卡面在相邻 candidates/classic-main-cast-30-v1-20261130/portraits-v1 与 cards-v1。

原242张运行素材、131张已确认旧UI、44动作帧和冻结ZIP继续保留。此目录是春节新版本，尚待用户视觉确认；新增30名人物没有自动并入原角色配置。

## 参考图

picture-references.json 按131张图列实际输入绝对路径、SHA和用途；每张layout.json记录绘制顺序与技术输入。components/components-manifest.json、春节母图generation.json、头像manifest.json记录派生链和实际AI输入。UI是确定性合成，不是131次AI生成。旧41项原始AI调用附图证据未齐，保持原记录，不补记。

## 保存与恢复

全部131张无损PNG与layout保存在 delivery/yifu_zhen_wanyao_spring_ui_and_portraits_stage_20261130.zip。Git只存这批最终PNG的一份ZIP恢复副本，避免与逐张PNG重复上传；本机designs/spring原图保持可用。将ZIP解压到full-game-art-v1后，index.html及图片相对链接可离线使用。原生母图、源素材快照、代码、JSON、预览另行正常跟踪。

重放入口 source/safe_replay.py；隔离shadow和baseline为可再生检查缓存，不随包。重新逐像素渲染依赖原记录所列本机字体，未再分发Windows字体；直接使用包内PNG不依赖字体。
''',encoding='utf-8',newline='\n')
    include=[]
    for root in [VERSION/'designs/spring',VERSION/'components',VERSION/'source-inputs',VERSION/'selected-runtime-inputs',VERSION/'source',VERSION/'previews',CAST,CARDS,CANDIDATES,ART/'records/spring-ui-audit-20261130']:
        if root.exists():
            include.extend(p for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc')
    include.extend(p for p in VERSION.iterdir() if p.is_file() and p.suffix in ['.json','.html','.md'] and p.name!='render-report-baseline.json')
    include.append(fullbody_manifest)
    include.extend(Path(row['file']) for row in fullbodies['assets'])
    include.extend(Path(ref['recoveryFile']) for row in rows for ref in row['references'] if Path(ref['recoveryFile']).is_relative_to(VERSION/'derived-inputs'))
    include=sorted(set(include));names=set();payload=[]
    for p in include:
        assert p.resolve().is_relative_to(ART.resolve()) and not p.is_symlink()
        name=p.relative_to(ART).as_posix(); assert name not in names and '..' not in Path(name).parts
        names.add(name);payload.append({'file':name,'sha256':sha(p),'bytes':p.stat().st_size})
    DELIVERY.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(DELIVERY,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in include:z.write(p,p.relative_to(ART).as_posix())
    with zipfile.ZipFile(DELIVERY) as z:
        assert z.testzip() is None and len(z.infolist())==len(include)
        for row in payload: assert hashlib.sha256(z.read(row['file'])).hexdigest()==row['sha256']
    digest=sha(DELIVERY)
    DELIVERY.with_suffix('.zip.sha256').write_text(digest+'  '+DELIVERY.name+'\n',encoding='ascii')
    write(ART/'records/spring-ui-and-portraits-package-20261130.json',{'createdAtUtc':datetime.now(timezone.utc).isoformat(),
          'file':str(DELIVERY),'sha256':digest,'bytes':DELIVERY.stat().st_size,'entryCount':len(include),
          'allEntryHashesVerified':True,'crcPassed':True,'status':'review-stage','payload':payload,
          'uiLosslessPngCount':131,'fullBodyPngCount':30,'portraitPngCount':30,'cardPngCount':30,'userVisualAccepted':False})
    print(json.dumps({'ui':131,'portraits':30,'cards':30,'entries':len(include),'zipBytes':DELIVERY.stat().st_size,'sha256':digest}))


if __name__=='__main__':main()
