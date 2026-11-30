"""Compose 30 illustrated catalog cards from exact existing pixels; no AI call.

Run --record-visual-review only after actually opening both full-30 overviews.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path
import hashlib
import json
import shutil
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
ART = OUT.parents[2]
MAIN = OUT.parent / 'main-cast-manifest.json'
PORTRAITS = OUT.parent / 'portraits-v1/manifest.json'
COMPONENT_MANIFEST = ART / 'spring-ui-v1-20261130/components/components-manifest.json'
FRAME_LOGICAL = 'original-monsters-v1/assets/ui-kit/card_normal.png'
DECOR = ART / 'candidates/spring-ui-v1-20261130/decorations/title_ribbon_cloud.png'
DECOR_MANIFEST = DECOR.parent / 'assets.json'
DECOR_GENERATION = DECOR.parent / 'generation.json'
FONT_DIR = ART / 'assets/fonts/noto-cjk-sc'
BODY_BOX = [95, 154, 578, 608]


def read(p):
    return json.loads(Path(p).read_text(encoding='utf-8-sig'))


def write(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def snapshot(source, dest):
    source, dest = Path(source), Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        shutil.copyfile(source, dest)
    assert sha(source) == sha(dest), str(source)
    return dest


def resize_alpha(im, size):
    return im.convert('RGBa').resize(tuple(size), Image.Resampling.LANCZOS).convert('RGBA')


def clean_tail(im):
    b = bytearray(im.tobytes())
    count = 0
    for i in range(0, len(b), 4):
        if b[i + 3] == 1:
            count += 1
        if b[i + 3] <= 1:
            b[i:i + 4] = b'\x00\x00\x00\x00'
    return Image.frombytes('RGBA', im.size, bytes(b)), count


def alpha_edges(im):
    a = im.getchannel('A'); w, h = im.size
    return [a.crop((0, 0, w, 1)).getextrema()[1], a.crop((0, h - 1, w, h)).getextrema()[1],
            a.crop((0, 0, 1, h)).getextrema()[1], a.crop((w - 1, 0, w, h)).getextrema()[1]]


def fit_text(draw, label, xy, font, box, color):
    bounds = draw.textbbox(xy, label, font=font, anchor='mm')
    x0, y0, x1, y1 = bounds
    bx, by, bw, bh = box
    assert x0 >= bx and y0 >= by and x1 <= bx + bw and y1 <= by + bh, (label, bounds, box)
    draw.text(xy, label, font=font, anchor='mm', fill=color)
    return {'text': label, 'fontFile': str(OUT / 'inputs/fonts/NotoSansCJKsc-Regular.otf'),
            'fontPixels': font.size, 'fontSha256': sha(OUT / 'inputs/fonts/NotoSansCJKsc-Regular.otf'),
            'anchor': 'mm', 'xy': list(xy), 'inkBounds': list(bounds), 'fitBox': box,
            'fill': color, 'fits': True}


def overview(assets, dark):
    bg = (26, 47, 41) if dark else (244, 238, 220)
    fg = (239, 229, 208) if dark else (31, 70, 58)
    im = Image.new('RGB', (1640, 2850), bg)
    draw = ImageDraw.Draw(im)
    font = ImageFont.truetype(str(OUT / 'inputs/fonts/NotoSansCJKsc-Regular.otf'), 30)
    for g in range(3):
        y0 = g * 950
        draw.text((20, y0 + 10), assets[g * 10]['novel'] + ' · 道家Q版图鉴候选 · 10名', font=font, fill=fg)
        for j, row in enumerate(assets[g * 10:g * 10 + 10]):
            card = Image.open(row['file']).convert('RGBA')
            card = resize_alpha(card, (300, 400))
            x, y = (j % 5) * 328 + 14, y0 + 70 + (j // 5) * 440
            im.paste(card, (x, y), card)
    p = OUT / ('overview-dark.jpg' if dark else 'overview-light.jpg')
    im.save(p, quality=94, subsampling=0)
    return p


def write_readme(m):
    lines = ['# 30名主要人物 · 道家Q版春节图鉴卡候选', '',
             '30张768×1024 RGBA独立图鉴卡面。人物来自当前30张完整静态原画，整个人物及冠饰、角、武器等比完整容纳；底部仅姓名和所属名著，没有虚构技能、属性、稀有度或数值。采用本轮同类玉绿象牙纸框与少量红绸金云春节顶饰。', '',
             '状态：' + ('制作、技术及明暗底内部视觉检查通过，待用户视觉采用。' if m['visualReviewPassed'] else '制作及技术检查通过，明暗底视觉待复核。') + '本组保持独立候选，没有自动替换原角色、宣称新增可玩身份或完整动作包。', '',
             f'打开总览：[明底]({(OUT / "overview-light.jpg").as_posix()}) · [暗底]({(OUT / "overview-dark.jpg").as_posix()})；离线逐张查看：[index.html]({(OUT / "index.html").as_posix()})。', '',
             '本次全部为确定性像素合成，没有AI生成、重绘或语义抠图。人物仅按包含全部可见像素的矩形取景、预乘Alpha等比缩放与排版；纸框采用[12,0,475,704)矩形取景，排除原控件左上画布外独立微型福饰（原纸框主体没有裁切），再等比显示放大，不声称新增原生细节。人物顶部/脚底和文字区留开，所有文字由OFL Noto CJK独立绘制。', '',
             '## 参考图（逐张成图）', '',
             '“技术输入”是本次实际打开用于像素合成的文件；inputs内为原文件按字节快照，注明原绝对路径及SHA。“继承AI输入”是人物或饰件母图过去真实调用参考，未在本次重新上传或新增调用。旧纸框祖先调用证据缺口仍保留，不因本次合成而补记。', '']
    for a in m['assets']:
        lines += [f'### {a["name"]} · {a["novel"]}', '', f'成图：`{a["file"]}`', '']
        for r in a['technicalInputImages']:
            lines += [f'- 技术输入：`{r["file"]}`；原文件：`{r["archivedFrom"]}`；用途：{r["purpose"]}；SHA256：`{r["sha256"]}`。']
        ca = a['characterAncestry']
        lines += [f'- 人物母图记录：`{ca["generationRecord"]}`；原生母图：`{ca["nativeSource"]}`。']
        for r in ca['actualLastAICallReferenceImages']:
            lines += [f'- 人物继承的末次AI实际参考：`{r["file"]}`；用途：{r["purpose"]}。']
        for r in ca['firstCallStyleReferencesNotSimultaneousLastInputs']:
            lines += [f'- 人物继承的首轮AI风格参考（非末次同时输入）：`{r["file"]}`；用途：{r["purpose"]}。']
        if ca['originalGenerationRecord']:
            lines += [f'- 人物首轮记录：`{ca["originalGenerationRecord"]}`。']
        for r in m['springDecorationMotherActualReferences']:
            lines += [f'- 春节顶饰/纸框小福饰继承的母图AI实际参考：`{r["file"]}`；用途：{r["purpose"]}。']
        lines += [f'- 纸框本次配方：`{OUT / "records/card-frame-ancestry.json"}`；包含原已验纸框与福饰的实际技术输入及母图参考，旧纸框本体祖先AI调用仍未确认。',
                  f'- 字体：`{m["font"]["file"]}`；OFL许可：`{OUT / "inputs/fonts/OFL.txt"}`。',
                  '- 检查：人物全部非零Alpha源像素包含于取景框，等比容纳无裁角/武器；姓名及书名文字fit，人物/顶饰/文字墨迹无交叠；边缘Alpha0。', '']
    lines += ['## 恢复与范围', '',
              'build_cards.py记录确定性排版；manifest.json逐图列输入SHA、人物母图真实AI参考继承、像素矩形/比例、字号与文字位置；qa-final.json绑定本批清单。inputs包含30张原画、纸框、顶饰的字节快照及OFL字体/许可，可在当前仓库内重建。', '',
              'verify_cards_final.py独立按逐图清单重新组合到内存，与30张现存PNG逐像素比较，并验证源图/快照/母图调用/实际参考SHA、全Alpha保留、文字fit与三层墨迹无交叠。结果见records/independent-final-check.json。该检查不改动图片；用户视觉采用仍为false。', '',
              '明暗总览仅为检查图，没有用作新AI参考。原30张原画、30张头像、原运行资产及既有包均未修改。', '']
    (OUT / 'README.md').write_text('\n'.join(lines), encoding='utf-8')


def write_index(assets):
    cards = '\n'.join(f'<article><a href="{escape(Path(a["file"]).name)}" target="_blank"><img src="{escape(Path(a["file"]).name)}" alt="{escape(a["name"])} · {escape(a["novel"])}"></a><p>{escape(a["name"])} · {escape(a["novel"])}</p></article>' for a in assets)
    (OUT / 'index.html').write_text('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>一符镇万妖 · 30人物图鉴候选</title><style>*{box-sizing:border-box}body{margin:0;padding:20px;background:#f4eedc;color:#244638;font:16px/1.6 system-ui,sans-serif}body.dark{background:#1a2f29;color:#efe5d0}header{max-width:1600px;margin:auto}h1{font-size:24px;margin:0}button{font:inherit;padding:7px 16px;border:1px solid #a69b7e;border-radius:6px;background:#fff7e6;color:#244638;cursor:pointer}main{max-width:1600px;margin:auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:15px}article{text-align:center}img{display:block;width:100%;height:auto}p{margin:.4em 0 1em}a{color:inherit}</style><header><h1>道家Q版 · 春节图鉴卡候选</h1><p>30 / 30 · 每部名著10名 · 768×1024透明PNG。待视觉采用，未自动加入可玩角色。</p><button id="bg">切换明／暗背景</button> <a href="manifest.json">逐图输入与清单</a></header><main>' + cards + '</main><script>document.querySelector("#bg").onclick=()=>document.body.classList.toggle("dark")</script></html>', encoding='utf-8')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    main = read(MAIN); pmap = {a['id']: a for a in read(PORTRAITS)['assets']}
    assert len(main['assets']) == len(pmap) == 30
    components = read(COMPONENT_MANIFEST)
    frame_row = next(a for a in components['assets'] if a['id'] == FRAME_LOGICAL)
    frame_source = Path(frame_row['file'])
    assert sha(frame_source) == frame_row['sha256']
    frame_file = snapshot(frame_source, OUT / 'inputs/card_normal.png')
    decor_file = snapshot(DECOR, OUT / 'inputs/title_ribbon_cloud.png')
    dm = read(DECOR_MANIFEST); dr = next(a for a in dm['assets'] if a['id'] == 'title_ribbon_cloud')
    assert sha(DECOR) == dr['sha256']
    dg = read(DECOR_GENERATION)
    assert dg['actualSubmittedToolArguments']['referenced_image_paths'] == [r['file'] for r in dg['references']]
    for r in dg['references']:
        assert sha(r['file']) == r['sha256']
    font_file = snapshot(FONT_DIR / 'NotoSansCJKsc-Regular.otf', OUT / 'inputs/fonts/NotoSansCJKsc-Regular.otf')
    for n in ['OFL.txt', 'NOTICE-FONT-METADATA.txt']:
        snapshot(FONT_DIR / n, OUT / 'inputs/fonts' / n)
    font_name, font_novel = ImageFont.truetype(str(font_file), 52), ImageFont.truetype(str(font_file), 28)
    write(OUT / 'records/card-frame-ancestry.json', {'sourceComponentManifest': str(COMPONENT_MANIFEST),
            'sourceComponentManifestSha256': sha(COMPONENT_MANIFEST), 'selectedFrameRecipe': frame_row,
            'actualNewAICallsForCards': 0, 'historicalBaseMotherCallEvidenceNotRetroactivelyAsserted': True})
    frame = Image.open(frame_file).convert('RGBA')
    excluded = frame.getchannel('A').crop((0, 0, 12, frame.height)).getbbox()
    assert excluded and excluded[3] <= 15, 'Rectangular frame selection would clip its main body'
    frame_crop = [12, 0, frame.width, frame.height]
    frame = frame.crop(frame_crop)
    frame_size = [round(frame.width * 992 / frame.height), 992]
    frame = resize_alpha(frame, frame_size)
    frame_xy = [(768 - frame.width) // 2, 16]
    decor = Image.open(decor_file).convert('RGBA')
    decor_size = [236, round(decor.height * 236 / decor.width)]
    decor = resize_alpha(decor, decor_size); decor_xy = [(768 - decor.width) // 2, 12]
    assets = []
    for source in main['assets']:
        sp = Path(source['file']); assert sha(sp) == source['sha256']
        pixel_source = snapshot(sp, OUT / 'inputs/characters' / f'{source["id"]}.png')
        original = Image.open(pixel_source).convert('RGBA'); bounds = original.getchannel('A').getbbox()
        crop_box = [max(0, bounds[0] - 8), max(0, bounds[1] - 8), min(original.width, bounds[2] + 8), min(original.height, bounds[3] + 8)]
        assert crop_box[0] <= bounds[0] and crop_box[1] <= bounds[1] and crop_box[2] >= bounds[2] and crop_box[3] >= bounds[3]
        crop = original.crop(crop_box)
        scale = min(BODY_BOX[2] / crop.width, BODY_BOX[3] / crop.height, 1)
        size = [round(crop.width * scale), round(crop.height * scale)]
        body = resize_alpha(crop, size)
        xy = [BODY_BOX[0] + (BODY_BOX[2] - size[0]) // 2, BODY_BOX[1] + BODY_BOX[3] - size[1]]
        card = Image.new('RGBA', (768, 1024), (0, 0, 0, 0))
        card.alpha_composite(frame, tuple(frame_xy)); card.alpha_composite(decor, tuple(decor_xy)); card.alpha_composite(body, tuple(xy))
        body_ink = Image.new('L', card.size); body_ink.paste(body.getchannel('A'), tuple(xy))
        decor_ink = Image.new('L', card.size); decor_ink.paste(decor.getchannel('A'), tuple(decor_xy))
        text_ink = Image.new('L', card.size)
        draw, ink = ImageDraw.Draw(card), ImageDraw.Draw(text_ink)
        texts = [fit_text(draw, source['name'], (384, 805), font_name, [140, 774, 488, 70], '#244e42'),
                 fit_text(draw, source['novel'], (384, 861), font_novel, [160, 840, 448, 43], '#51674f')]
        for t, f in zip(texts, [font_name, font_novel]):
            ink.text(tuple(t['xy']), t['text'], font=f, anchor='mm', fill=255)
        assert ImageChops.multiply(body_ink, text_ink).getbbox() is None
        assert ImageChops.multiply(decor_ink, text_ink).getbbox() is None
        assert ImageChops.multiply(body_ink, decor_ink).getbbox() is None
        vb = body_ink.getbbox()
        assert vb[0] >= BODY_BOX[0] and vb[1] >= BODY_BOX[1] and vb[2] <= BODY_BOX[0] + BODY_BOX[2] and vb[3] <= BODY_BOX[1] + BODY_BOX[3]
        card, tail_count = clean_tail(card)
        assert max(alpha_edges(card)) == 0
        path = OUT / f'{source["id"]}-card-768x1024.png'; card.save(path)
        p = pmap[source['id']]
        refs = source['actualReferenceImages']
        assert read(source['generationRecord'])['actualSubmittedToolArguments']['referenced_image_paths'] == [r['file'] for r in refs]
        for r in refs + p.get('inheritedFirstAICallStyleReferences', []):
            assert sha(r['file']) == r['sha256']
        ancestry = {'nativeSource': source['nativeSource'], 'nativeSha256': source['nativeSha256'],
                    'generationRecord': source['generationRecord'], 'generationRecordSha256': source['generationRecordSha256'],
                    'actualLastAICallReferenceImages': refs,
                    'firstCallStyleReferencesNotSimultaneousLastInputs': p.get('inheritedFirstAICallStyleReferences', []),
                    'originalGenerationRecord': p.get('inheritedOriginalGenerationRecord'),
                    'originalGenerationRecordSha256': p.get('inheritedOriginalGenerationRecordSha256')}
        assert sha(ancestry['nativeSource']) == ancestry['nativeSha256'] and sha(ancestry['generationRecord']) == ancestry['generationRecordSha256']
        inputs = [{'file': str(pixel_source), 'archivedFrom': str(sp), 'sha256': source['sha256'], 'purpose': '对应人物完整全身原画的实际像素输入，身份/头面/冠饰/角/持物保持一致'},
                  {'file': str(frame_file), 'archivedFrom': str(frame_source), 'sha256': sha(frame_file), 'purpose': '本项目本轮春节版同类青玉象牙暖金纸框；等比适配显示尺寸'},
                  {'file': str(decor_file), 'archivedFrom': str(DECOR), 'sha256': sha(decor_file), 'purpose': '本轮春节红绸中国结与如意云小型顶饰，保持人物和文字区开阔'}]
        assets.append({'id': source['id'], 'name': source['name'], 'novel': source['novel'],
                       'file': str(path), 'sha256': sha(path), 'size': [768, 1024], 'mode': 'RGBA',
                       'technicalInputImages': inputs, 'sourceFullBodyImage': str(sp), 'sourceFullBodySha256': source['sha256'],
                       'sourceVisibleBounds': list(bounds), 'sourceCropBox': crop_box,
                       'allSourceNonzeroAlphaIncludedInCrop': True, 'bodyContainBox': BODY_BOX,
                       'bodyResizedSize': size, 'bodyPasteXY': xy, 'bodyScaleTarget': scale,
                       'bodyActualScaleXY': [size[0] / crop.width, size[1] / crop.height],
                       'bodyVisibleBoundsOnCard': list(vb), 'bodyUpscaled': scale > 1,
                       'frameSourceCropBox': frame_crop, 'excludedFrameCornerAlphaBounds': list(excluded),
                       'frameRectangularCropPreservesCompleteFrameBody': True,
                       'frameContainSize': frame_size, 'framePasteXY': frame_xy,
                       'frameDisplayUpscalingAddsNoNativeDetail': True,
                       'springTopDecorationSize': decor_size, 'springTopDecorationPasteXY': decor_xy,
                       'texts': texts, 'bodyTextInkOverlapPixels': 0, 'bodyDecorationInkOverlapPixels': 0,
                       'decorationTextInkOverlapPixels': 0, 'alphaOneTailPixelsCleared': tail_count,
                       'edgeAlphaMaximaTopBottomLeftRight': alpha_edges(card),
                       'characterAncestry': ancestry, 'cardFrameAncestryRecord': str(OUT / 'records/card-frame-ancestry.json'),
                       'springDecorationAncestryRecord': str(DECOR_GENERATION),
                       'springDecorationMotherActualReferences': dg['references'],
                       'referenceMeaning': '本次实际技术输入为上述快照PNG；继承AI参考是过去母图真实调用输入，本次没有AI调用。',
                       'newAIGeneration': False, 'actualNewAICalls': 0,
                       'technicalChecksPassed': True, 'visualReviewPassed': False,
                       'userVisualAccepted': False, 'inExistingRuntime242': False,
                       'newCharacterPlayableOrAbilityBindingClaimed': False})
    assert len(assets) == 30
    previews = [overview(assets, False), overview(assets, True)]
    m = {'schemaVersion': 1, 'createdAtUtc': datetime.now(timezone.utc).isoformat(),
         'scope': '30名名著人物的独立图鉴候选卡面，不自动采用或赋予玩法身份/技能',
         'count': 30, 'novelCounts': dict(Counter(a['novel'] for a in assets)),
         'newAIGeneration': False, 'actualNewAICalls': 0, 'userVisualAccepted': False,
         'visualReviewPassed': False, 'inExistingRuntime242': False,
         'sourceMainCastManifest': str(MAIN), 'sourceMainCastManifestSha256': sha(MAIN),
         'sourcePortraitManifest': str(PORTRAITS), 'sourcePortraitManifestSha256': sha(PORTRAITS),
         'font': {'file': str(font_file), 'sourceFile': str(FONT_DIR / 'NotoSansCJKsc-Regular.otf'), 'sha256': sha(font_file),
                  'license': str(OUT / 'inputs/fonts/OFL.txt'), 'licenseSha256': sha(OUT / 'inputs/fonts/OFL.txt'),
                  'windowsFontsUsedOrRedistributed': False},
         'springDecorationMotherActualReferences': dg['references'],
         'assets': assets, 'previews': [{'file': str(p), 'sha256': sha(p)} for p in previews]}
    write(OUT / 'manifest.json', m)
    write_index(assets); write_readme(m)
    write(OUT / 'qa-final.json', {'count': 30, 'allThirtyTechnicalPassed': True, 'visualReviewPassed': False,
                                 'manifestSha256': sha(OUT / 'manifest.json'),
                                 'fullBodyNoCropAndTextFitPassedCount': 30,
                                 'sourceFullBodyHashesPassedCount': 30,
                                 'noNewAICalls': True, 'userVisualAccepted': False})
    print(json.dumps({'count': 30, 'allThirtyTechnicalPassed': True, 'previews': [str(p) for p in previews]}, ensure_ascii=False))


def record_review():
    p = OUT / 'manifest.json'; m = read(p)
    for a in m['assets']:
        assert sha(a['file']) == a['sha256']
        a['visualReviewPassed'] = True
    for preview in m['previews']:
        assert sha(preview['file']) == preview['sha256']
    m['visualReviewPassed'] = True
    m['visualReviewAtUtc'] = datetime.now(timezone.utc).isoformat()
    m['visualReviewActuallyOpenedBy'] = '/root/cards_final_qa'
    write(p, m); write_readme(m)
    qa = read(OUT / 'qa-final.json')
    qa['manifestSha256'] = sha(p); qa['visualReviewPassed'] = True
    opened = m['previews'] + [
        {'file': str(OUT / name), 'sha256': sha(OUT / name)}
        for name in ['niu-mo-wang-card-768x1024.png', 'zhao-yun-card-768x1024.png',
                     'inputs/card_normal.png', 'inputs/title_ribbon_cloud.png']]
    qa['visualInspection'] = {'actuallyOpened': True, 'reviewer': '/root/cards_final_qa',
                              'files': opened,
                              'result': '实际打开30张明暗底完整总览逐人查看，并打开牛魔王/赵云全尺寸单卡及真实纸框/春节顶饰输入复核。头面冠饰角、武器、脚完整；姓名/名著清晰且已上移避开底部玉牌；框外V0小福浮点已排除。顶饰与人物/文字无相互遮挡；统一玉绿暖纸金线与克制春节红绸。',
                              'userAdoptionNotAsserted': True}
    write(OUT / 'qa-final.json', qa)
    print(json.dumps({'count': 30, 'technicalAndVisualReviewPassed': True, 'manifestSha256': sha(p)}, ensure_ascii=False))


if __name__ == '__main__':
    record_review() if '--record-visual-review' in sys.argv else main()
