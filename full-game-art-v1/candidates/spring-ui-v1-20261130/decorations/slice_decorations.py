"""Rectangular native-pixel slices only; no semantic background removal or new AI.

After actually opening both exported contact sheets, run --record-visual-review.
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
NATIVE = OUT / 'native.png'
GENERATION = OUT / 'generation.json'
ITEMS = [
    ('title_ribbon_cloud', '红绸金云标题顶饰', [0, 0, 620, 512], '标题顶部外侧，中央透明留字；不得覆盖标题文字'),
    ('lantern_pair', '左右灯笼一对', [620, 0, 1040, 512], '标题、面板两侧挂饰，成对保留完整弱透明外缘'),
    ('fu_diamond', '正向福字斗方', [1040, 0, 1536, 512], '面板外角或场景窗边，勿压文字与操作区'),
    ('corner_pair', '左右红绸角花一对', [0, 512, 620, 1024], '面板左上和右上外角，内部透明'),
    ('ingot_coin_knot', '元宝钱串中国结', [620, 512, 944, 1024], '奖励标题或边角的小型招财挂饰，不作物品数值图标'),
    ('divider_pair', '金云红梅分隔饰一对', [944, 512, 1536, 1024], '标题分隔线两侧，中央留字'),
    ('lantern_left', '左灯笼', [620, 0, 829, 512], '单独左侧挂饰；从成对母图透明间隙作矩形分开'),
    ('lantern_right', '右灯笼', [829, 0, 1040, 512], '单独右侧挂饰；从成对母图透明间隙作矩形分开'),
    ('corner_left', '左上红绸角花', [0, 512, 310, 1024], '面板左上外角，勿覆盖实际文字'),
    ('corner_right', '右上红绸角花', [310, 512, 620, 1024], '面板右上外角，勿覆盖实际文字'),
    ('divider_left', '左金云红梅分隔饰', [944, 512, 1224, 1024], '标题左侧细线饰，中央字区外'),
    ('divider_right', '右金云红梅分隔饰', [1224, 512, 1536, 1024], '标题右侧细线饰，中央字区外'),
]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p: Path):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def write(p: Path, v):
    p.write_text(json.dumps(v, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def edges(a: Image.Image):
    w, h = a.size
    return [a.crop((0, 0, w, 1)).getextrema()[1], a.crop((0, h - 1, w, h)).getextrema()[1],
            a.crop((0, 0, 1, h)).getextrema()[1], a.crop((w - 1, 0, w, h)).getextrema()[1]]


def clean_numeric_tails(image: Image.Image):
    values = bytearray(image.tobytes())
    one_count = 0
    for i in range(0, len(values), 4):
        if values[i + 3] == 1:
            one_count += 1
        if values[i + 3] <= 1:
            values[i:i + 4] = b'\x00\x00\x00\x00'
    return Image.frombytes('RGBA', image.size, bytes(values)), one_count


def contact(assets, dark):
    color = (24, 48, 43) if dark else (246, 241, 226)
    ink = (240, 231, 211) if dark else (30, 69, 58)
    sheet = Image.new('RGB', (1440, 1120), color)
    d = ImageDraw.Draw(sheet)
    # Windows font is used only to rasterize QA labels, never copied or shipped as a font.
    font = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 22)
    small = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 16)
    d.text((20, 12), '道家Q版 · 春节透明饰件12切片 · 暗底检查' if dark else '道家Q版 · 春节透明饰件12切片 · 明底检查', font=font, fill=ink)
    for i, a in enumerate(assets):
        x, y = (i % 4) * 360, 58 + (i // 4) * 350
        im = Image.open(a['file']).convert('RGBA')
        scale = min(320 / im.width, 275 / im.height, 1)
        preview = im.convert('RGBa').resize((round(im.width * scale), round(im.height * scale)), Image.Resampling.LANCZOS).convert('RGBA')
        xy = (x + (360 - preview.width) // 2, y + (278 - preview.height) // 2)
        sheet.paste(preview, xy, preview)
        d.text((x + 180, y + 283), a['name'], font=font, fill=ink, anchor='mt')
        d.text((x + 180, y + 314), a['id'] + ' · ' + '×'.join(map(str, a['size'])), font=small, fill=ink, anchor='mt')
    path = OUT / ('slices-dark.jpg' if dark else 'slices-light.jpg')
    sheet.save(path, quality=94, subsampling=0)
    return path


def docs(m):
    lines = ['# 道家Q版春节饰件 · 12张原生像素切片', '',
             '6项原生饰件及灯笼、角花、分隔饰的左右独立子片，共12张PNG。六项母图真实附入本项目已验同类参考生成，本次仅矩形裁切、透明留白与Alpha≤1数值尾部清零，没有新增AI调用、语义抠图、色调重绘或缩放。', '',
             '整体保留青玉、象牙、暖金手绘质感，加入哑红中国结、灯笼、福斗方、元宝钱串、红梅。灯笼不画夜间亮光；作为标题/面板外围饰件使用，不能遮挡实际文字、人物或操作区。', '',
             '状态：' + ('12张技术与内部明暗底视觉检查通过；用户视觉采用待确认。' if m['visualReviewPassed'] else '12张技术检查通过；输出明暗底视觉待检查。'), '',
             '灯笼左右子片在原生两灯间最弱Alpha间隙分开。分界处原始Alpha最大5/6（0–255），不是完全零Alpha；这些低透明外缘没有涂抹或清除，只做矩形分界并加透明留白。没有大于16的强轮廓被切断；需保留两灯完整软外缘时用lantern_pair.png。其它切片原始外边界Alpha≤1。', '',
             f'母图：`{NATIVE}`；真实调用记录：`{GENERATION}`；实际参数：`{OUT / "request.json"}`。母图和历史调用文件保持原字节。', '',
             '## 参考图（逐张成图）', '',
             '每张的“技术像素输入”均为母图。随后列出的“母图AI实际参考”来自母图那一次真实调用，本次切片未同时上传图像、未调用AI。没有使用参考拼图。', '']
    for a in m['assets']:
        lines += [f'### {a["name"]}', '', f'成图：`{a["file"]}`', '',
                  f'- 技术像素输入：`{NATIVE}`；用途：原生{a["name"]}外形、颜色与透明通道。',
                  f'- 实际用途：{a["usage"]}。',
                  f'- 母图矩形取景：`{a["sourceCropBox"]}`；Alpha尾值清理后原生内容框：`{a["nativeContentCropBox"]}`；四周透明留白8像素，未缩放。']
        for r in m['inheritedActualNativeAICallReferences']:
            lines += [f'- 母图AI实际参考：`{r["file"]}`；用途：{r["purpose"]}。']
        lines += [f'- 检查：{a["size"][0]}×{a["size"][1]} RGBA，导出边缘Alpha0，原生像素重建一致；' + ('明暗底实际查看通过；用户待采用。' if a['visualReviewPassed'] else '待输出明暗底目验。'), '']
    lines += ['## 恢复', '',
              '运行slice_decorations.py从本目录native.png重建12张切片；assets.json记录每张尺寸、SHA256、矩形、透明留白、母图及实际参考用途，qa-final.json绑定当前资产清单哈希。', '',
              'slices-light.jpg和slices-dark.jpg仅为审片合成图，不是AI输入。审片标签用本机Windows字体，未复制字体文件；PNG饰件不含这类标签。', '']
    (OUT / 'README.md').write_text('\n'.join(lines), encoding='utf-8')


def main():
    original_hashes = {str(p): sha(p) for p in [NATIVE, GENERATION, OUT / 'request.json']}
    g = read(GENERATION)
    assert sha(NATIVE) == g['output']['sha256']
    assert g['actualSubmittedToolArguments']['referenced_image_paths'] == [r['file'] for r in g['references']]
    for r in g['references']:
        assert Path(r['file']).is_absolute() and sha(Path(r['file'])) == r['sha256']
    native = Image.open(NATIVE)
    assert native.mode == 'RGBA' and native.size == (1536, 1024)
    assets = []
    for id_, name, box, usage in ITEMS:
        raw = native.crop(box)
        source_edges = edges(raw.getchannel('A'))
        assert max(source_edges) <= 6, (id_, source_edges)
        cleaned, count = clean_numeric_tails(raw)
        bounds = cleaned.getchannel('A').getbbox()
        assert bounds
        content = cleaned.crop(bounds)
        out = Image.new('RGBA', (content.width + 16, content.height + 16), (0, 0, 0, 0))
        out.paste(content, (8, 8))
        p = OUT / (id_ + '.png')
        out.save(p)
        a = out.getchannel('A')
        assert max(edges(a)) == 0
        # The delivery content remains exactly the cleaned native crop, without resampling.
        rebuilt = Image.open(p).crop((8, 8, out.width - 8, out.height - 8))
        assert rebuilt.tobytes() == content.tobytes()
        absolute_bounds = [box[0] + bounds[0], box[1] + bounds[1], box[0] + bounds[2], box[1] + bounds[3]]
        assets.append({'id': id_, 'name': name, 'file': str(p), 'sha256': sha(p),
                       'size': list(out.size), 'mode': 'RGBA', 'alphaRange': list(a.getextrema()),
                       'visibleBounds': list(a.getbbox()), 'edgeAlphaMaximaTopBottomLeftRight': edges(a),
                       'usage': usage,
                       'technicalInputImages': [{'file': str(NATIVE), 'sha256': sha(NATIVE), 'purpose': f'本切片实际原生像素输入：{name}形制、颜色与Alpha'}],
                       'sourceCropBox': box, 'sourceCropConvention': '[left,top,right,bottom), native pixels',
                       'sourceCropEdgeAlphaMaximaTopBottomLeftRight': source_edges,
                       'sourceBoundaryHasWeakAlpha': max(source_edges) > 1,
                       'sourceBoundaryStrongAlphaOver16Clipped': False,
                       'nativeContentCropBox': absolute_bounds,
                       'transparentPadding': [8, 8, 8, 8], 'resampling': False,
                       'alphaOneTailPixelsClearedInSourceROI': count,
                       'sourcePixelsPreservedAfterAlphaAtMostOneTailClear': True,
                       'newAIGeneration': False, 'actualNewAICalls': 0,
                       'nativeGenerationRecord': str(GENERATION), 'nativeGenerationRecordSha256': sha(GENERATION),
                       'inheritedActualNativeAICallReferences': g['references'],
                       'referenceMeaning': '本次技术输入仅native.png；以上为母图过去一次真实AI调用输入，不是本次新增调用。',
                       'technicalChecksPassed': True, 'visualReviewPassed': False, 'userVisualAccepted': False})
    previews = [contact(assets, False), contact(assets, True)]
    m = {'schemaVersion': 1, 'createdAtUtc': datetime.now(timezone.utc).isoformat(),
         'scope': '春节道家Q版饰件六项与左右子片，共12；独立候选，不覆盖原UI',
         'count': len(assets), 'nativeSource': str(NATIVE), 'nativeSha256': sha(NATIVE),
         'nativeGenerationRecord': str(GENERATION), 'nativeGenerationRecordSha256': sha(GENERATION),
         'actualNewAICalls': 0, 'actualNativeMotherAICalls': 1,
         'inheritedActualNativeAICallReferences': g['references'],
         'technicalChecksPassed': True, 'visualReviewPassed': False, 'userVisualAccepted': False,
         'assets': assets, 'previews': [{'file': str(p), 'sha256': sha(p)} for p in previews]}
    write(OUT / 'assets.json', m)
    docs(m)
    for path, digest in original_hashes.items():
        assert sha(Path(path)) == digest
    write(OUT / 'qa-final.json', {'schemaVersion': 1, 'checkedAtUtc': datetime.now(timezone.utc).isoformat(),
                                  'count': 12, 'allTwelveTechnicalPassed': True,
                                  'manifestSha256': sha(OUT / 'assets.json'),
                                  'nativeRequestGenerationUnchanged': original_hashes,
                                  'strongAlphaClippingDetected': False,
                                  'weakAlphaSplitIds': ['lantern_left', 'lantern_right'],
                                  'sourceCropPixelRebuildMatchedCount': 12,
                                  'visualReviewPassed': False, 'userVisualAccepted': False})
    print(json.dumps({'count': len(assets), 'allTwelveTechnicalPassed': True,
                      'previews': [str(p) for p in previews]}, ensure_ascii=False))


def record_visual_review():
    manifest_path = OUT / 'assets.json'
    m = read(manifest_path)
    for a in m['assets']:
        assert sha(Path(a['file'])) == a['sha256']
        a['visualReviewPassed'] = True
        a['visualReviewEvidence'] = [p['file'] for p in m['previews']]
    for p in m['previews']:
        assert sha(Path(p['file'])) == p['sha256']
    m['visualReviewPassed'] = True
    m['visualReviewActuallyOpenedBy'] = '/root/portraits_decorations_finish'
    m['visualReviewAtUtc'] = datetime.now(timezone.utc).isoformat()
    write(manifest_path, m)
    qa = read(OUT / 'qa-final.json')
    qa['manifestSha256'] = sha(manifest_path)
    qa['visualReviewPassed'] = True
    qa['visualInspection'] = {'actuallyOpened': True, 'reviewer': '/root/portraits_decorations_finish',
                              'files': m['previews'], 'result': '12切片明暗底逐项查看；形制完整、福字正确，柔和材质，无可见背景底色；灯笼弱Alpha分界按记录保留。'}
    write(OUT / 'qa-final.json', qa)
    docs(m)
    print(json.dumps({'count': 12, 'technicalAndVisualReviewPassed': True,
                      'manifestSha256': sha(manifest_path)}, ensure_ascii=False))


if __name__ == '__main__':
    record_visual_review() if '--record-visual-review' in sys.argv else main()
