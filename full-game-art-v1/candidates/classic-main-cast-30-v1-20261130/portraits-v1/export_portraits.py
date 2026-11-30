"""Reproducible technical portrait crops; no AI generation or semantic repaint."""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
SOURCE_MANIFEST = OUT.parent / 'main-cast-manifest.json'
FONT_PATH = Path('C:/Windows/Fonts/msyh.ttc')


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def crop_for(asset: dict) -> list[int]:
    x0, y0, x1, y1 = asset['visibleBounds']
    width, height = asset['size']
    return [max(0, x0 - 8), max(0, y0 - 8), min(width, x1 + 8),
            min(height, round(y0 + (y1 - y0) * 0.62))]


def make_overview(assets: list[dict], dark: bool) -> Path:
    bg = (29, 45, 42) if dark else (245, 240, 225)
    fg = (237, 231, 211) if dark else (31, 68, 58)
    sheet = Image.new('RGB', (1340, 1980), bg)
    draw = ImageDraw.Draw(sheet)
    title_font = ImageFont.truetype(str(FONT_PATH), 27)
    font = ImageFont.truetype(str(FONT_PATH), 22)
    small = ImageFont.truetype(str(FONT_PATH), 16)
    for g in range(3):
        group = assets[g * 10:(g + 1) * 10]
        y_base = g * 660
        draw.text((20, y_base + 6), group[0]['novel'] + ' · 10 人 · 头像候选', fill=fg, font=title_font)
        for j, asset in enumerate(group):
            x, y = 16 + (j % 5) * 266, y_base + 52 + (j // 5) * 300
            portrait = Image.open(asset['file']).convert('RGBA')
            portrait = portrait.convert('RGBa').resize((248, 248), Image.Resampling.LANCZOS).convert('RGBA')
            sheet.paste(portrait, (x, y), portrait)
            draw.text((x + 124, y + 248), asset['name'], fill=fg, font=font, anchor='mt')
            draw.text((x + 124, y + 277), asset['id'], fill=fg, font=small, anchor='mt')
    path = OUT / ('overview-dark.jpg' if dark else 'overview-light.jpg')
    sheet.save(path, quality=94, subsampling=0)
    return path


def export() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    source = json.loads(SOURCE_MANIFEST.read_text(encoding='utf-8'))
    crop_config = OUT / 'crop-config.json'
    if crop_config.exists():
        crops = json.loads(crop_config.read_text(encoding='utf-8'))
    else:
        crops = {a['id']: {'cropBox': crop_for(a), 'note': '完整可见上缘与上部约62%起步，待逐人视觉检查。'} for a in source['assets']}
        crop_config.write_text(json.dumps(crops, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    assets = []
    for asset in source['assets']:
        source_path = Path(asset['file'])
        assert sha(source_path) == asset['sha256'], source_path
        image = Image.open(source_path).convert('RGBA')
        box = crops[asset['id']]['cropBox']
        cut = image.crop(box)
        scale = min(480 / cut.width, 480 / cut.height)
        resized_size = (round(cut.width * scale), round(cut.height * scale))
        resized = cut.convert('RGBa').resize(resized_size, Image.Resampling.LANCZOS).convert('RGBA')
        output = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
        paste_xy = ((512 - resized.width) // 2, (512 - resized.height) // 2)
        output.paste(resized, paste_xy)
        pixels = output.load()
        tail_count = 0
        for y in range(512):
            for x in range(512):
                r, g, b, a = pixels[x, y]
                if a == 1:
                    tail_count += 1
                if a <= 1:
                    pixels[x, y] = (0, 0, 0, 0)
        output_path = OUT / f"{asset['id']}-portrait-512.png"
        output.save(output_path)
        alpha = output.getchannel('A')
        edge_maxima = [alpha.crop((0, 0, 512, 1)).getextrema()[1],
                       alpha.crop((0, 511, 512, 512)).getextrema()[1],
                       alpha.crop((0, 0, 1, 512)).getextrema()[1],
                       alpha.crop((511, 0, 512, 512)).getextrema()[1]]
        assert max(edge_maxima) == 0
        last_references = asset.get('actualReferenceImages', [])
        for reference in last_references:
            assert sha(Path(reference['file'])) == reference['sha256'], reference['file']
        record = {
            'id': asset['id'], 'name': asset['name'], 'novel': asset['novel'],
            'file': str(output_path), 'sha256': sha(output_path), 'size': [512, 512], 'mode': 'RGBA',
            'sourceFullBodyImage': str(source_path), 'sourceFullBodySha256': asset['sha256'],
            'sourceSize': list(image.size),
            'technicalInputImages': [{'file': str(source_path), 'sha256': asset['sha256'],
                                      'purpose': '本头像的实际像素输入；保留该角色原画身份、头面、冠饰和肩胸。'}],
            'operation': '普通矩形裁切；预乘Alpha等比Lanczos缩放；透明留白；仅Alpha<=1尾值清零；无语义抠图、无重绘。',
            'cropBox': box, 'cropCoordinateConvention': '[left,top,right,bottom), source pixels',
            'croppedSize': list(cut.size), 'resizedSize': list(resized_size),
            'scaleFactorTarget': scale,
            'scaleFactorActual': [resized.width / cut.width, resized.height / cut.height],
            'pasteXY': list(paste_xy), 'transparentCanvasSize': [512, 512],
            'alphaOneTailPixelsCleared': tail_count, 'alphaRange': list(alpha.getextrema()),
            'visibleBounds': list(alpha.getbbox()), 'edgeAlphaMaximaTopBottomLeftRight': edge_maxima,
            'portraitFraming': '上半身头像取景，兵器、长发或衣袖下部可在矩形取景线有意截断；不是完整全身图。',
            'framingNote': crops[asset['id']]['note'],
            'newAIGeneration': False, 'actualNewAICalls': 0,
            'upscalingCreatesNoNewNativeDetail': scale > 1,
            'ancestralNativeSource': asset.get('nativeSource'),
            'ancestralNativeSha256': asset.get('nativeSha256'),
            'ancestralGenerationRecord': asset.get('generationRecord'),
            'ancestralGenerationRecordSha256': asset.get('generationRecordSha256'),
            'inheritedActualLastAICallReferenceImages': last_references,
            'inheritedFirstAICallStyleReferences': (asset.get('ancestralStyleReferencesNotSimultaneousLastInputs')
                                                  or asset.get('ancestralReferenceImages') or []),
            'inheritedOriginalGenerationRecord': asset.get('originalGenerationRecord'),
            'referenceRecordMeaning': '以上AI参考为原画祖先真实调用记录的继承，未在本次同时调用AI；本次没有AI调用。',
            'technicalChecksPassed': True,
            'visualReviewPassed': False, 'userVisualAccepted': False,
            'inExistingRuntime242': False,
        }
        assets.append(record)
    previews = [make_overview(assets, False), make_overview(assets, True)]
    manifest = {
        'createdAtUtc': datetime.now(timezone.utc).isoformat(),
        'scope': '30名静态候选原画的专用透明头像技术导出；保持独立候选，未并入原242运行ID。',
        'sourceManifest': str(SOURCE_MANIFEST), 'sourceManifestSha256': sha(SOURCE_MANIFEST),
        'count': len(assets), 'newAIGeneration': False, 'actualNewAICalls': 0,
        'userVisualAccepted': False, 'visualReviewStatus': 'awaiting actual light/dark sheet inspection',
        'assets': assets,
        'previews': [{'file': str(p), 'sha256': sha(p)} for p in previews],
    }
    (OUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'count': len(assets), 'outputDirectory': str(OUT), 'previews': [str(p) for p in previews]}, ensure_ascii=False))


if __name__ == '__main__':
    export()
