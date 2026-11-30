"""Independent artifact/provenance audit after the actual 30-person visual review.

No AI call, image editing, or parent-manifest mutation is performed here.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def read(p: Path):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def write(p: Path, value):
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    manifest_path = ROOT / 'manifest.json'
    m = read(manifest_path)
    source_path = Path(m['sourceManifest'])
    assert sha(source_path) == m['sourceManifestSha256']
    sources = {a['id']: a for a in read(source_path)['assets']}
    assert len(m['assets']) == len(sources) == 30
    assert len({a['id'] for a in m['assets']}) == 30
    qa_assets = []
    checked_references = {}
    for a in m['assets']:
        src = sources[a['id']]
        p, origin = Path(a['file']), Path(a['sourceFullBodyImage'])
        assert sha(p) == a['sha256']
        assert sha(origin) == a['sourceFullBodySha256'] == src['sha256']
        image = Image.open(p)
        image.load()
        assert image.mode == 'RGBA' and image.size == (512, 512)
        alpha = image.getchannel('A')
        maxima = [alpha.crop((0, 0, 512, 1)).getextrema()[1],
                  alpha.crop((0, 511, 512, 512)).getextrema()[1],
                  alpha.crop((0, 0, 1, 512)).getextrema()[1],
                  alpha.crop((511, 0, 512, 512)).getextrema()[1]]
        assert max(maxima) == 0 and alpha.getextrema()[0] == 0
        # Rebuild in memory from the recorded actual pixels, not from the exporter output.
        crop = Image.open(origin).convert('RGBA').crop(a['cropBox'])
        scaled = crop.convert('RGBa').resize(tuple(a['resizedSize']), Image.Resampling.LANCZOS).convert('RGBA')
        rebuilt = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
        rebuilt.paste(scaled, tuple(a['pasteXY']))
        values = bytearray(rebuilt.tobytes())
        for i in range(0, len(values), 4):
            if values[i + 3] <= 1:
                values[i:i + 4] = b'\x00\x00\x00\x00'
        assert bytes(values) == image.tobytes(), a['id']
        assert sha(Path(a['ancestralNativeSource'])) == a['ancestralNativeSha256']
        generation = Path(a['ancestralGenerationRecord'])
        assert sha(generation) == a['ancestralGenerationRecordSha256']
        g = read(generation)
        submitted = g['actualSubmittedToolArguments']['referenced_image_paths']
        last = a['inheritedActualLastAICallReferenceImages']
        assert submitted == [r['file'] for r in last]
        first = (src.get('ancestralStyleReferencesNotSimultaneousLastInputs')
                 or src.get('ancestralReferenceImages') or [])
        a.pop('inheritedFirstAICallStyleReference', None)
        a['inheritedFirstAICallStyleReferences'] = first
        original_record = src.get('originalGenerationRecord')
        if first and not original_record and generation.name == 'atlas-b-edge-repair-generation.json':
            original_record = str(generation.with_name('atlas-b-generation.json'))
        a['inheritedOriginalGenerationRecord'] = original_record
        if original_record:
            original_path = Path(original_record)
            original_generation = read(original_path)
            assert original_generation['actualSubmittedToolArguments']['referenced_image_paths'] == [r['file'] for r in first]
            a['inheritedOriginalGenerationRecordSha256'] = sha(original_path)
        for reference in last + first:
            rp = Path(reference['file'])
            assert rp.is_absolute() and sha(rp) == reference['sha256']
            assert reference.get('purpose')
            checked_references[str(rp)] = reference['sha256']
        a['framingNote'] = '已逐人查看明底与暗底总览：头面、冠饰及角完整；肩胸与道具下端为有意矩形头像取景。'
        a['visualReviewPassed'] = True
        a['visualReviewEvidence'] = [str(ROOT / 'overview-light.jpg'), str(ROOT / 'overview-dark.jpg')]
        a['userVisualAccepted'] = False
        qa_assets.append({'id': a['id'], 'file': str(p), 'sha256': sha(p),
                          'independentCropPixelRebuildMatched': True,
                          'size': list(image.size), 'mode': image.mode,
                          'edgeAlphaMaximaTopBottomLeftRight': maxima,
                          'nativeAndGenerationHashesPassed': True,
                          'actualLastAIArgumentsReferencesMatched': True,
                          'firstCallStyleReferencesVerified': bool(first),
                          'visualReviewPassed': True, 'userVisualAccepted': False})
    for preview in m['previews']:
        assert sha(Path(preview['file'])) == preview['sha256']
        Image.open(preview['file']).verify()
    m['visualReviewStatus'] = 'actual light/dark full-30 overview inspection passed; awaiting user visual adoption'
    m['visualReviewPassed'] = True
    m['visualReviewActuallyOpenedBy'] = '/root/portraits_decorations_finish'
    m['rootVisualReviewActuallyOpened'] = True
    m['rootVisualReviewMessage'] = 'root已完整打开明/暗两张30人总览：冠饰、角和头脸无裁切，暗底未见白halo；不等于用户采用。'
    m['userVisualAccepted'] = False
    m['finalizedAtUtc'] = datetime.now(timezone.utc).isoformat()
    write(manifest_path, m)
    crop_config = read(ROOT / 'crop-config.json')
    for item in crop_config.values():
        item['note'] = '已查看明/暗两张30人总览：保留完整头面冠饰与角；下端肩胸/道具按头像构图有意矩形截取。'
    write(ROOT / 'crop-config.json', crop_config)
    qa = {'schemaVersion': 1, 'checkedAtUtc': datetime.now(timezone.utc).isoformat(),
          'scope': '30个静态候选头像；不是新增AI原画、动作或运行角色采用',
          'count': 30, 'allThirtyPassed': True, 'manifest': str(manifest_path),
          'manifestSha256': sha(manifest_path), 'sourceManifestSha256': sha(source_path),
          'novelCounts': dict(Counter(a['novel'] for a in m['assets'])),
          'actualNewAICalls': 0, 'independentCropPixelRebuildMatchedCount': 30,
          'userVisualAccepted': False, 'inExistingRuntime242': False,
          'visualInspection': {'actuallyOpened': True, 'reviewer': '/root/portraits_decorations_finish',
                               'rootReviewerActuallyOpened': True,
                               'files': m['previews'],
                               'result': '30人明暗底均检查，脸部、冠饰、龙角牛角完整，Alpha外缘无可见底色；肩胸和兵器下端为头像裁切。'},
          'uniqueInheritedActualReferenceCount': len(checked_references),
          'inheritedReferencesHashVerified': checked_references, 'assets': qa_assets}
    write(ROOT / 'qa-final.json', qa)
    lines = ['# 30名主要人物 · 透明头像候选', '',
             '30张512×512 RGBA头像，来自本项目30张全身静态候选。仅做矩形裁切、预乘Alpha等比缩放和透明留白，Alpha≤1数值尾部清零；没有AI调用、重绘或语义抠图。原全身PNG和已推送原画包未改。', '',
             '已实际打开明底、暗底两张30人总览并逐人检查，30张头面、冠饰及角完整，外框Alpha为0；独立按裁切记录重建像素全部匹配。肩胸、长发、长兵器下端属于有意头像取景，不作为全身图使用。', '',
             '状态：制作与技术/内部视觉检查通过，待用户视觉采用；未并入原242运行ID，未表示人物已配动作或能力。', '',
             f'总览：`{ROOT / "overview-light.jpg"}`；`{ROOT / "overview-dark.jpg"}`。', '',
             '## 参考图（按每张成图）', '',
             '每项“技术输入”是本次实际像素输入。“继承的AI参考”是原画母图过去真实调用输入，本次没有同时上传或新增AI调用。修复链另列首轮风格输入，未把修复母图与首轮风格图混作一次调用。', '']
    for a in m['assets']:
        lines += [f'### {a["name"]}（{a["novel"]}）', '', f'成图：`{a["file"]}`', '',
                  f'- 技术输入：`{a["sourceFullBodyImage"]}`；用途：保留该角色头面、冠饰和肩胸的原画像素。',
                  f'- 裁切：`{a["cropBox"]}`，缩放到`{a["resizedSize"]}`，置于512透明画布`{a["pasteXY"]}`；详见manifest。',
                  f'- 母图记录：`{a["ancestralGenerationRecord"]}`。']
        for r in a['inheritedActualLastAICallReferenceImages']:
            lines += [f'- 继承的末次AI实际参考：`{r["file"]}`；用途：{r["purpose"]}']
        if a['inheritedOriginalGenerationRecord']:
            lines += [f'- 首轮调用记录：`{a["inheritedOriginalGenerationRecord"]}`。']
        for r in a['inheritedFirstAICallStyleReferences']:
            lines += [f'- 继承的首轮AI风格参考（非本次/末次同时输入）：`{r["file"]}`；用途：{r["purpose"]}']
        lines += ['- 检查：512×512 RGBA、边缘Alpha0、像素重建一致；明暗底逐人查看通过；用户待采用。', '']
    lines += ['## 恢复与记录', '',
              '原图、母图和生成记录的绝对路径及SHA256在manifest.json；逐图检查见qa-final.json；crop-config.json记录裁切框，export_portraits.py可重新导出，finalize_portraits.py做独立复核。', '',
              '总览文字用本机Windows微软雅黑，仅为审片说明；未复制Windows字体到交付。头像PNG本身不含文字或字体依赖。', '']
    (ROOT / 'README.md').write_text('\n'.join(lines), encoding='utf-8')
    print(json.dumps({'count': 30, 'allThirtyPassed': True, 'manifestSha256': sha(manifest_path),
                      'uniqueInheritedReferences': len(checked_references)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
