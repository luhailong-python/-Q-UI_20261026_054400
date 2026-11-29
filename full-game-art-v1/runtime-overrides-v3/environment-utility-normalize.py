"""Authorized deterministic tile/wrap and alpha ownership normalization.

No AI call, repaint or invented native detail. Source candidates remain immutable.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import deque
import hashlib
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ART = HERE.parent
SOURCE = ART / 'candidates/reference-refresh-all-20261128/ui-environment'
OUT = HERE / 'assets/environment-utility'
QA = HERE / 'environment-utility-qa'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def seam_metrics(values):
    a = values.astype(np.float64)
    dx = np.diff(a, axis=1)
    dy = np.diff(a, axis=0)
    return {'leftRightEdgeMax': float(np.max(np.abs(a[:, 0] - a[:, -1]))),
            'leftRightEdgeMean': float(np.mean(np.abs(a[:, 0] - a[:, -1]))),
            'topBottomEdgeMax': float(np.max(np.abs(a[0] - a[-1]))),
            'topBottomEdgeMean': float(np.mean(np.abs(a[0] - a[-1]))),
            'horizontalFirstLastGradientMismatchMax': float(np.max(np.abs(dx[:, 0] - dx[:, -1]))),
            'verticalFirstLastGradientMismatchMax': float(np.max(np.abs(dy[0] - dy[-1]))),
            'horizontalInnerGradientAbsMean': float(np.mean(np.abs(dx[:, 2:-2]))),
            'verticalInnerGradientAbsMean': float(np.mean(np.abs(dy[2:-2]))),
            'horizontalGradientAbsP99': float(np.percentile(np.abs(dx), 99)),
            'verticalGradientAbsP99': float(np.percentile(np.abs(dy), 99)),
            'horizontalGradientAbsMax': float(np.max(np.abs(dx))),
            'verticalGradientAbsMax': float(np.max(np.abs(dy)))}


def cosine_wrap_axis(values, axis, band):
    """Convex cosine blend of opposite strips; no polynomial overshoot.

    Blend goes from opposite-pair average at the seam to untouched source at
    band end. The outermost2pixel lines share the average edge, providing exact
    endpoint and zero one-pixel derivative matches. These pixels are technical
    periodic padding; no new material detail is claimed.
    """
    a = np.moveaxis(values, axis, 0).copy()
    original = a.copy()
    target = (original[0] + original[-1]) * .5
    for distance in range(band + 1):
        weight = .5 * (1 + np.cos(np.pi * distance / band))
        left, right = original[distance], original[-1 - distance]
        average = (left + right) * .5
        a[distance] = left * (1 - weight) + average * weight
        a[-1 - distance] = right * (1 - weight) + average * weight
    a[0] = a[1] = a[-2] = a[-1] = target
    return np.moveaxis(a, 0, axis)


def measure_rgba(image):
    alpha = image.getchannel('A')
    bbox = alpha.point(lambda value: 255 if value >= 16 else 0).getbbox()
    return {'size': list(image.size), 'mode': image.mode,
            'alphaRange': list(alpha.getextrema()),
            'visibleBBoxAlpha16': list(bbox) if bbox else None,
            'edgeMaxAlphaLTRB': [alpha.crop(box).getextrema()[1] for box in
                                [(0, 0, 1, image.height), (0, 0, image.width, 1),
                                 (image.width - 1, 0, image.width, image.height),
                                 (0, image.height - 1, image.width, image.height)]]}


def transparent_hole_centroid(image, seed):
    mask = np.array(image.getchannel('A')) == 0
    seen = np.zeros(mask.shape, dtype=bool)
    queue = deque([seed])
    points = []
    while queue:
        x, y = queue.popleft()
        if not (0 <= x < image.width and 0 <= y < image.height) or seen[y, x] or not mask[y, x]:
            continue
        seen[y, x] = True
        points.append((x, y))
        queue.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    values = np.array(points)
    if len(points) < 100 or len(points) > image.width * image.height * .6:
        raise ValueError('Hole not independently enclosed')
    return values.mean(axis=0).tolist(), len(points)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    QA.mkdir(parents=True, exist_ok=True)
    baseline = json.loads((ART / 'records/complete-art-manifest.json').read_text(encoding='utf-8'))
    old = {a['id']: a for a in baseline['assets']}
    entries = []
    ground_source = SOURCE / '26-battle-ground.png'
    values = np.array(Image.open(ground_source).convert('RGB'), dtype=np.float64)
    # At64nativepixels(5.10% of1254), this is a technical wrap boundary
    # correction, not a repaint or a claim of AI-native seamlessness.
    band = 64
    corrected = cosine_wrap_axis(values, 1, band)
    corrected = cosine_wrap_axis(corrected, 0, band)
    quantized = np.clip(np.rint(corrected), 0, 255).astype(np.uint8)
    ground = Image.fromarray(quantized)
    ground_file = OUT / 'env_battle_ground_01.png'
    ground.save(ground_file)
    before = seam_metrics(values)
    after = seam_metrics(quantized)
    deep_original = values[band + 1:-band - 1, band + 1:-band - 1]
    deep_output = quantized[band + 1:-band - 1, band + 1:-band - 1]
    correction_abs = np.abs(quantized.astype(np.float64) - values)
    ground_evidence = {'sourceFile': str(ground_source), 'sourceSha256': sha(ground_source),
                       'outputFile': str(ground_file), 'outputSha256': sha(ground_file),
                       'method': 'Deterministic convex cosine crossblend of opposing native64pixel strips, horizontal then vertical; edge2pixel periodic padding uses opposing endpoint average to match values/first discrete derivative. No extrapolation or whole-tile blur; round-to-nearest8bit.',
                       'boundaryBandNativePixels': band, 'before': before, 'after': after,
                       'deepInteriorByteIdentical': bool(np.array_equal(deep_original, deep_output)),
                       'changedRGBComponentCount': int(np.count_nonzero(correction_abs)),
                       'absoluteRGBChangeMean': float(np.mean(correction_abs)),
                       'absoluteRGBChangeMax': float(np.max(correction_abs)),
                       'newAIGeneration': False, 'AIOriginallyMathematicallySeamless': False,
                       'nativeDetailIncreased': False, 'wholeTileBlendedOrBlurred': False,
                       'mathematicalWrapChecksPassed': all(after[k] == 0 for k in
                           ['leftRightEdgeMax', 'topBottomEdgeMax', 'horizontalFirstLastGradientMismatchMax', 'verticalFirstLastGradientMismatchMax']),
                       'visualReviewComplete': False, 'actualUnityRepeatVerified': False,
                       'sourceGenerationRecord': str(SOURCE / '26-battle-ground.generation.json')}
    tile = ground.resize((512, 512), Image.Resampling.LANCZOS)
    contact = Image.new('RGB', (1536, 1536))
    for y in range(3):
        for x in range(3):
            contact.paste(tile, (x * 512, y * 512))
    contact.save(QA / 'ground-normalized-3x3.jpg', quality=96)
    entries.append({'id': 'env_battle_ground_01', 'file': ground_file.relative_to(ART).as_posix(),
                    'sha256': sha(ground_file), 'size': list(ground.size), 'mode': 'RGB',
                    'pivot': [.5, .5], 'borderLeftBottomRightTop': [0, 0, 0, 0],
                    'textureOnly': True, 'wrap': 'Repeat U/V',
                    'baselineFile': old['env_battle_ground_01']['file'],
                    'baselineSha256': old['env_battle_ground_01']['sha256'],
                    'nativeCandidate': str(ground_source), 'nativeCandidateSha256': sha(ground_source),
                    'sourceGroup': 26, 'userAdoptionApproved': True,
                    'approvalEvidence': 'Root relayed explicit user approval of26candidate visual direction and technical seam normalization before formal integration.',
                    'normalizationEvidence': str(QA / 'ground-normalization.json'),
                    'normalizationComplete': ground_evidence['mathematicalWrapChecksPassed'],
                    'realCombatGameplayVerified': False})
    atlas_file = SOURCE / '25-utility-effects.png'
    atlas = Image.open(atlas_file).convert('RGBA')
    array = np.array(atlas)
    trim_mask = array[:, :, 3] <= 1
    trimmed_nonzero = int(np.count_nonzero((array[:, :, 3] > 0) & trim_mask))
    # Explicit authorized technical tail trim. Never describe this as unmodified
    # rawAIalpha; retain the exact raw source and source hash in all evidence.
    array[trim_mask] = 0
    clean_atlas = Image.fromarray(array)
    configurations = [
        ('fx_gravity_well', (0, 0, 627, 627), (512, 512), 448, (350, 395)),
        ('look_indicator', (627, 0, 1254, 627), (256, 256), 192, (264, 385)),
        ('soft_shadow', (0, 627, 627, 1254), (512, 256), 448, None),
    ]
    utility_records = []
    for key, ownership, size, desired_visible_width, hole_seed in configurations:
        crop = clean_atlas.crop(ownership)
        box = crop.getchannel('A').getbbox()
        subject = crop.crop(box)
        raw_peak = crop.getchannel('A').getextrema()[1]
        old_peak = old[key].get('alphaRange', [0, 255])[1]
        multiplier = old_peak / raw_peak if key == 'soft_shadow' else 1.0

        def resized_at_width(width):
            dimensions = (width, max(1, round(subject.height * width / subject.width)))
            image = subject.convert('RGBa').resize(dimensions, Image.Resampling.LANCZOS).convert('RGBA')
            if key == 'soft_shadow':
                values = np.array(image)
                values[:, :, 3] = np.clip(np.rint(values[:, :, 3].astype(np.float64) * multiplier), 0, old_peak).astype(np.uint8)
                image = Image.fromarray(values)
            return image

        source_visible = subject.getchannel('A').point(lambda value: 255 if value >= 16 else 0).getbbox()
        estimate = round(subject.width * desired_visible_width / (source_visible[2] - source_visible[0]))
        # Integer raster dimensions can move thealpha16contour by a pixel.
        # Measure actual resampled output, choosing an isotropic transform whose
        # visible width exactly matches the approved baseline semantic extent.
        options = []
        for width in range(max(1, estimate - 18), min(size[0], estimate + 28) + 1):
            image = resized_at_width(width)
            visible = image.getchannel('A').point(lambda value: 255 if value >= 16 else 0).getbbox()
            if visible and visible[2] - visible[0] == desired_visible_width:
                options.append((abs(width - estimate), image))
        if not options:
            raise ValueError('No exact semantic-width raster registration for ' + key)
        resized = min(options, key=lambda item: item[0])[1]
        resized_size = resized.size
        scale = resized.width / subject.width
        if resized.width > size[0] or resized.height > size[1]:
            raise ValueError('Subject outside output: ' + key)
        if hole_seed:
            anchor, hole_pixels = transparent_hole_centroid(crop, hole_seed)
            anchor_method = 'Centroid of independently enclosed exact-alpha0hole after documented <=1tail trim; keeps gameplay center in the ring hole, not arrow-extended bbox center.'
        else:
            anchor = [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2]
            hole_pixels = None
            anchor_method = 'Center of full nonzero-alpha shadow bounds after documented tail trim.'
        local_anchor = [(anchor[0] - box[0]) * resized.width / subject.width,
                        (anchor[1] - box[1]) * resized.height / subject.height]
        offset = (round(size[0] / 2 - local_anchor[0]), round(size[1] / 2 - local_anchor[1]))
        result = Image.new('RGBA', size)
        result.paste(resized, offset)
        destination = OUT / (key + '.png')
        result.save(destination)
        measured = measure_rgba(result)
        record = {'id': key, 'sourceFile': str(atlas_file), 'sourceSha256': sha(atlas_file),
                  'ownershipRectTopLeftXYXY': list(ownership), 'nonzeroAlphaBBoxAfterExplicitTailTrimInQuadrant': list(box),
                  'sourceOwnershipSize': list(crop.size), 'uniformScale': scale, 'resizedSize': list(resized_size),
                  'outputOffsetTopLeft': list(offset), 'outputPivotBottomLeft': [.5, .5],
                  'sourceAnchorInQuadrantXY': anchor, 'anchorMethod': anchor_method,
                  'enclosedTransparentHolePixelCount': hole_pixels,
                  'registeredAnchorOutputXY': [local_anchor[0] + offset[0], local_anchor[1] + offset[1]],
                  'alphaTailTrim': {'operation': 'Set pixels withalpha<=1toRGBA(0,0,0,0) before cropping; explicit technical trim, not rawAIoutput.', 'rawAtlasNonzeroPixelsRemoved': trimmed_nonzero, 'thresholdInclusive': 1},
                  'measurements': measured, 'outputFile': str(destination), 'outputSha256': sha(destination),
                  'nativeDetailIncreased': False, 'upscaleApplied': scale > 1,
                  'artScaleComparedToBaseline': 'Measured finalalpha16visible width matches frozen baseline448px for gravity/shadow and192px for direction. Isotropic Lanczos technical upsampling, when needed, does not add native painted detail.',
                  'targetSemanticVisibleWidthAlpha16': desired_visible_width,
                  'semanticVisibleWidthMatchesBaseline': measured['visibleBBoxAlpha16'][2] - measured['visibleBBoxAlpha16'][0] == desired_visible_width,
                  'opacityNormalization': {'applied': key == 'soft_shadow', 'nativeCandidatePeakAlpha': raw_peak,
                                           'targetBaselinePeakAlpha': old_peak, 'alphaMultiplier': multiplier,
                                           'operation': 'After premultiplied-alpha Lanczos resampling, round eachalpha times133/nativePeak253and clamp to133to guard interpolation overshoot; preserves RGB. Not unmodified rawAIalpha.' if key == 'soft_shadow' else 'None'},
                  'sourceGenerationRecord': str(SOURCE / '25-retry-tight.generation.json'),
                  'visualReviewComplete': False, 'actualUnityVerified': False}
        utility_records.append(record)
        entries.append({'id': key, 'file': destination.relative_to(ART).as_posix(), 'sha256': sha(destination),
                        'size': list(size), 'mode': 'RGBA', 'alphaRange': measured['alphaRange'],
                        'pivot': [.5, .5], 'borderLeftBottomRightTop': [0, 0, 0, 0],
                        'baselineFile': old[key]['file'], 'baselineSha256': old[key]['sha256'],
                        'nativeCandidate': str(atlas_file), 'nativeCandidateSha256': sha(atlas_file),
                        'sourceGroup': 25, 'userAdoptionApproved': True,
                        'approvalEvidence': 'Root relayed explicit user approval of26candidate visual direction and utility technical normalization.',
                        'normalizationEvidence': str(QA / 'utility-normalization.json'),
                        'normalizationComplete': True, 'realCombatGameplayVerified': False})
    write(QA / 'ground-normalization.json', ground_evidence)
    write(QA / 'utility-normalization.json', {'recordedAtUtc': datetime.now(timezone.utc).isoformat(),
                                            'sourceAtlas': str(atlas_file), 'sourceSha256': sha(atlas_file),
                                            'records': utility_records})
    write(HERE / 'environment-utility-overrides.json', {'schemaVersion': 1, 'createdAtUtc': datetime.now(timezone.utc).isoformat(),
                                                       'scope': 'Four approved utility/environment runtime replacements. Source candidates and frozen baseline preserved.',
                                                       'assets': entries, 'wholeGameFinalAccepted': False})
    print(json.dumps({'exported': len(entries), 'groundBefore': before, 'groundAfter': after,
                      'groundDeepInteriorPreserved': ground_evidence['deepInteriorByteIdentical'],
                      'utilityMeasurements': [r['measurements'] for r in utility_records]}, ensure_ascii=False))


if __name__ == '__main__':
    main()
