"""Independently recompose the recorded card recipe and validate its provenance.

No image is generated or changed.  Run after build_cards.py --record-visual-review.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

from PIL import Image, ImageChops, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def resize(image, size):
    return image.convert('RGBa').resize(tuple(size), Image.Resampling.LANCZOS).convert('RGBA')


def main():
    manifest_file = OUT / 'manifest.json'
    m = read(manifest_file)
    assert m['count'] == len(m['assets']) == 30
    assert Counter(a['novel'] for a in m['assets']) == {'三国演义': 10, '水浒传': 10, '西游记': 10}
    assert m['newAIGeneration'] is False and m['actualNewAICalls'] == 0
    assert m['userVisualAccepted'] is False and m['inExistingRuntime242'] is False
    assert m['visualReviewPassed'] is True
    for key, hash_key in [('sourceMainCastManifest', 'sourceMainCastManifestSha256'),
                          ('sourcePortraitManifest', 'sourcePortraitManifestSha256')]:
        assert sha(m[key]) == m[hash_key]
    assert sha(m['font']['file']) == m['font']['sha256']
    assert sha(m['font']['license']) == m['font']['licenseSha256']
    assert m['font']['windowsFontsUsedOrRedistributed'] is False
    frame_ancestry = read(OUT / 'records/card-frame-ancestry.json')
    assert frame_ancestry['actualNewAICallsForCards'] == 0
    assert frame_ancestry['historicalBaseMotherCallEvidenceNotRetroactivelyAsserted'] is True
    assert sha(frame_ancestry['sourceComponentManifest']) == frame_ancestry['sourceComponentManifestSha256']
    fr = frame_ancestry['selectedFrameRecipe']
    assert sha(fr['file']) == fr['sha256']
    assert sha(fr['decorationMaskFile']) == fr['decorationMaskSha256']
    for r in fr['actualTechnicalImageInputs']:
        assert sha(r['file']) == r['sha256']
    rows = []
    for a in m['assets']:
        assert a['technicalChecksPassed'] and a['visualReviewPassed']
        assert not a['userVisualAccepted'] and not a['newCharacterPlayableOrAbilityBindingClaimed']
        assert not a['newAIGeneration'] and a['actualNewAICalls'] == 0
        assert sha(a['file']) == a['sha256']
        card = Image.open(a['file']).convert('RGBA')
        assert card.size == (768, 1024)
        for r in a['technicalInputImages']:
            assert sha(r['file']) == sha(r['archivedFrom']) == r['sha256']
            assert r['purpose']
        ca = a['characterAncestry']
        for path_key, hash_key in [('nativeSource', 'nativeSha256'),
                                   ('generationRecord', 'generationRecordSha256')]:
            assert sha(ca[path_key]) == ca[hash_key]
        gen = read(ca['generationRecord'])
        refs = ca['actualLastAICallReferenceImages']
        assert gen['actualSubmittedToolArguments']['referenced_image_paths'] == [r['file'] for r in refs]
        assert refs
        for r in refs + ca['firstCallStyleReferencesNotSimultaneousLastInputs']:
            assert sha(r['file']) == r['sha256'] and r['purpose']
        if ca['originalGenerationRecord']:
            assert sha(ca['originalGenerationRecord']) == ca['originalGenerationRecordSha256']
            first_gen = read(ca['originalGenerationRecord'])
            assert first_gen['actualSubmittedToolArguments']['referenced_image_paths'] == [
                r['file'] for r in ca['firstCallStyleReferencesNotSimultaneousLastInputs']]
        dg = read(a['springDecorationAncestryRecord'])
        assert dg['actualSubmittedToolArguments']['referenced_image_paths'] == [r['file'] for r in dg['references']]
        assert dg['references'] == a['springDecorationMotherActualReferences']
        for r in dg['references']:
            assert sha(r['file']) == r['sha256'] and r['purpose']

        source = Image.open(a['technicalInputImages'][0]['file']).convert('RGBA')
        assert sha(a['sourceFullBodyImage']) == a['sourceFullBodySha256']
        bounds = source.getchannel('A').getbbox()
        assert list(bounds) == a['sourceVisibleBounds']
        cb = a['sourceCropBox']
        assert cb[0] <= bounds[0] and cb[1] <= bounds[1] and cb[2] >= bounds[2] and cb[3] >= bounds[3]
        body = resize(source.crop(cb), a['bodyResizedSize'])
        frame = Image.open(a['technicalInputImages'][1]['file']).convert('RGBA')
        assert a['frameSourceCropBox'] == [12, 0, frame.width, frame.height]
        excluded = frame.getchannel('A').crop((0, 0, 12, frame.height)).getbbox()
        assert list(excluded) == a['excludedFrameCornerAlphaBounds'] and excluded[3] <= 15
        frame = resize(frame.crop(a['frameSourceCropBox']), a['frameContainSize'])
        decor = resize(Image.open(a['technicalInputImages'][2]['file']).convert('RGBA'), a['springTopDecorationSize'])
        rebuilt = Image.new('RGBA', card.size)
        rebuilt.alpha_composite(frame, tuple(a['framePasteXY']))
        rebuilt.alpha_composite(decor, tuple(a['springTopDecorationPasteXY']))
        rebuilt.alpha_composite(body, tuple(a['bodyPasteXY']))
        bm, dm, tm = [Image.new('L', card.size) for _ in range(3)]
        bm.paste(body.getchannel('A'), tuple(a['bodyPasteXY']))
        dm.paste(decor.getchannel('A'), tuple(a['springTopDecorationPasteXY']))
        assert list(bm.getbbox()) == a['bodyVisibleBoundsOnCard']
        draw, ink = ImageDraw.Draw(rebuilt), ImageDraw.Draw(tm)
        assert [t['xy'][1] for t in a['texts']] == [805, 861]
        for t in a['texts']:
            font = ImageFont.truetype(t['fontFile'], t['fontPixels'])
            assert sha(t['fontFile']) == t['fontSha256']
            bb = draw.textbbox(tuple(t['xy']), t['text'], font=font, anchor=t['anchor'])
            assert list(bb) == t['inkBounds']
            x, y, w, h = t['fitBox']
            assert bb[0] >= x and bb[1] >= y and bb[2] <= x + w and bb[3] <= y + h
            draw.text(tuple(t['xy']), t['text'], font=font, anchor=t['anchor'], fill=t['fill'])
            ink.text(tuple(t['xy']), t['text'], font=font, anchor=t['anchor'], fill=255)
        for left, right in [(bm, tm), (bm, dm), (dm, tm)]:
            assert ImageChops.multiply(left, right).getbbox() is None
        data = bytearray(rebuilt.tobytes())
        for i in range(0, len(data), 4):
            if data[i + 3] <= 1:
                data[i:i + 4] = b'\x00\x00\x00\x00'
        rebuilt = Image.frombytes('RGBA', card.size, bytes(data))
        assert rebuilt.tobytes() == card.tobytes(), a['id']
        alpha = card.getchannel('A')
        edges = [alpha.crop(box).getextrema()[1] for box in
                 [(0, 0, 768, 1), (0, 1023, 768, 1024), (0, 0, 1, 1024), (767, 0, 768, 1024)]]
        assert edges == a['edgeAlphaMaximaTopBottomLeftRight'] == [0, 0, 0, 0]
        rows.append({'id': a['id'], 'file': a['file'], 'sha256': a['sha256'],
                     'exactRecompositionPassed': True, 'inputAndReferenceHashesPassed': True,
                     'fullAlphaSourceIncluded': True, 'subjectTextDecorationNoOverlap': True})
    for preview in m['previews']:
        assert sha(preview['file']) == preview['sha256']
    report = {'checkedAtUtc': datetime.now(timezone.utc).isoformat(),
              'reviewer': '/root/cards_final_qa', 'count': 30,
              'manifestFile': str(manifest_file), 'manifestSha256': sha(manifest_file),
              'allThirtyExactRecompositionPassed': True,
              'allThirtyInputAndReferenceHashesPassed': True,
              'frameExteriorMicroDecorationExcluded': True,
              'sourceFramesAndDecorationsByteSnapshotsPassed': True,
              'nameAndNovelInkYPositions': [805, 861],
              'fontOFLPresentAndNoWindowsFontUsed': True,
              'historicalBaseFrameMotherCallEvidenceStillUnconfirmed': True,
              'newAIGeneration': False, 'actualNewAICalls': 0,
              'userVisualAccepted': False, 'assets': rows}
    report_file = OUT / 'records/independent-final-check.json'
    report_file.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    qa_file = OUT / 'qa-final.json'
    qa = read(qa_file)
    assert qa['manifestSha256'] == sha(manifest_file)
    qa['independentRecompositionCheck'] = {'file': str(report_file), 'sha256': sha(report_file),
                                          'passedCount': 30, 'newAIGeneration': False}
    qa_file.write_text(json.dumps(qa, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'count': 30, 'allPassed': True, 'manifestSha256': sha(manifest_file),
                      'reportSha256': sha(report_file)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
