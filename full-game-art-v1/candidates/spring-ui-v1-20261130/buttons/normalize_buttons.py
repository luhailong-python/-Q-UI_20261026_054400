"""Rectangular splitting and explicit canvas adaptation of referenced native art.

No AI calls or semantic background editing. Native images remain unchanged.
"""
from pathlib import Path
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ART = ROOT.parents[2]
PROJECT = ART.parent
VERSION = ART / 'spring-ui-v1-20261130'


def sha(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def write(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def premult_resize(im, size):
    return im.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA')


def three_segment_adapt(im, size):
    """Keep both decorated ends proportional; compress the blank paper center."""
    end_source = 170
    scale = size[1] / im.height
    end_target = round(end_source * scale)
    assert size[0] > 2 * end_target
    out = Image.new('RGBA', size)
    boxes = [(0, 0, end_source, im.height),
             (end_source, 0, im.width-end_source, im.height),
             (im.width-end_source, 0, im.width, im.height)]
    widths = [end_target, size[0]-2*end_target, end_target]
    x = 0
    for box, width in zip(boxes, widths):
        out.alpha_composite(premult_resize(im.crop(box), (width, size[1])), (x, 0))
        x += width
    return out, {'sourceEndWidth': end_source, 'targetEndWidth': end_target,
                 'sourceCenterWidth': im.width-2*end_source,
                 'targetCenterWidth': widths[1],
                 'endScaleXY': [end_target/end_source, scale],
                 'centerScaleXY': [widths[1]/(im.width-2*end_source), scale],
                 'endAspectErrorDueToIntegerRounding': abs(end_target/end_source-scale)}


def main():
    states = ['normal', 'pressed', 'disabled']
    rows = []
    native_checks = []
    # The three full-width bands are separated by actually transparent gutters.
    bands = [(0, 240), (240, 485), (485, 724)]
    for kind in ['primary', 'secondary']:
        native = ROOT / kind / 'native.png'
        generation = ROOT / kind / 'generation.json'
        gen = read(generation)
        assert sha(native) == gen['nativeSha256']
        refs = gen['references']
        assert [r['file'] for r in refs] == gen['actualSubmittedToolArguments']['referenced_image_paths']
        for ref in refs:
            assert sha(Path(ref['file'])) == ref['sha256']
            for included in ref.get('includedOriginalImages', []):
                assert sha(Path(included['archivedByteIdenticalCopy'])) == included['sha256']
        raw = Image.open(native).convert('RGBA')
        assert raw.size == (2172, 724)
        a = raw.getchannel('A')
        edges = max(a.crop(b).getextrema()[1] for b in [(0, 0, 2172, 1), (0, 723, 2172, 724), (0, 0, 1, 724), (2171, 0, 2172, 724)])
        assert edges <= 1
        native_checks.append({'kind': kind, 'file': str(native), 'sha256': sha(native), 'size': list(raw.size), 'alphaExtrema': list(a.getextrema()), 'outerEdgeAlphaMaximum': edges, 'actuallyViewedLightAndDark': True, 'lightDarkPreview': str(ROOT / kind / 'native-light-dark.jpg'), 'visualFindings': '三态框体完整；正常/按下/禁用明确；实际浅/深底无纸色底、白边或彩色光晕；透明RGB颜色不作为可见背景判断。'})
        for state, (y0, y1) in zip(states, bands):
            part = raw.crop((0, y0, raw.width, y1))
            original_alpha = part.getchannel('A')
            cleared = original_alpha.histogram()[1]
            # Sole alpha edit: remove <=1/255 numerical tail, never threshold a silhouette.
            part.putalpha(original_alpha.point(lambda v: 0 if v <= 1 else v))
            bbox = part.getchannel('A').getbbox()
            assert bbox
            crop = part.crop(bbox)
            # Keep a genuine transparent pad around all native silhouettes.
            sliced = Image.new('RGBA', (crop.width + 8, crop.height + 8))
            sliced.alpha_composite(crop, (4, 4))
            slice_file = ROOT / 'slices' / f'{kind}-{state}-native-slice.png'
            slice_file.parent.mkdir(parents=True, exist_ok=True)
            sliced.save(slice_file)
            sizes = [('assets/common', (376, 97) if kind == 'primary' else (271, 82))]
            if state == 'normal':
                sizes.append(('original-monsters-v1/assets/ui-kit', (435, 142) if kind == 'primary' else (446, 141)))
            for logical_dir, size in sizes:
                suffix = '' if state == 'normal' else '_' + state
                logical = f'{logical_dir}/button_{kind}{suffix}.png'
                # Scale decorated ends proportionally; only the unlettered center changes ratio.
                content_size = (size[0] - 4, size[1] - 4)
                adapted, segments = three_segment_adapt(crop, content_size)
                out = Image.new('RGBA', size)
                out.alpha_composite(adapted, (2, 2))
                output = ROOT / 'adapted' / logical
                output.parent.mkdir(parents=True, exist_ok=True)
                out.save(output)
                # Original native alpha of complete decorated end segments; not a full frame.
                # No color segmentation or semantic removal: only rectangular source-end masks.
                mask = out.copy()
                m = Image.new('L', size)
                d = ImageDraw.Draw(m)
                gx = segments['targetEndWidth']+2; gy = max(1, round(size[1] * .20))
                d.rectangle((0, 0, gx-1, size[1]-1), fill=255)
                d.rectangle((size[0]-gx, 0, size[0]-1, size[1]-1), fill=255)
                import PIL.ImageChops
                mask.putalpha(PIL.ImageChops.multiply(out.getchannel('A'), m))
                mask_file = ROOT / 'adapted-masks' / logical
                mask_file.parent.mkdir(parents=True, exist_ok=True)
                mask.save(mask_file)
                alpha = out.getchannel('A')
                edge = max(alpha.crop(b).getextrema()[1] for b in [(0, 0, size[0], 1), (0, size[1]-1, size[0], size[1]), (0, 0, 1, size[1]), (size[0]-1, 0, size[0], size[1])])
                assert edge == 0
                old_vertical=34 if logical_dir.startswith('original-monsters-v1') else (30 if kind=='primary' else 27)
                row_record={'id': logical, 'kind': kind, 'state': state, 'file': str(output), 'sha256': sha(output), 'size': list(size), 'nativeFile': str(native), 'nativeSha256': sha(native), 'nativeGenerationRecord': str(generation), 'nativeGenerationRecordSha256': sha(generation), 'nativeBand': [0, y0, raw.width, y1], 'trimBoxWithinBand': list(bbox), 'nativeSliceFile': str(slice_file), 'nativeSliceSha256': sha(slice_file), 'alphaOneTailPixelsClearedInFullBand': cleared, 'normalization': {'operation': 'rectangular-band, alpha<=1 tail-only cleanup, trim transparent bounds, premultiplied Lanczos horizontal-three-segment adaptation, transparent padding', 'sourceContentSize': list(crop.size), 'targetContentSize': list(content_size), 'threeSegments': segments, 'decoratedEndsPreserveAspectRatioExceptPixelRounding': True, 'onlyBlankCenterHasNonUniformResize': True, 'outputPadding': 2, 'semanticBackgroundEditing': False}, 'actualTechnicalImageInputs': [{'file': str(native), 'sha256': sha(native), 'purpose': f'实际附图生成的{kind}按钮母图中{state}行；矩形切片与三段规格适配'}], 'actualNativeAIReferenceImages': refs, 'actualNativeAISubmittedArguments': gen['actualSubmittedToolArguments'], 'newAIGenerationForThisSlice': False, 'decorationMaskFile': str(mask_file), 'decorationMaskSha256': sha(mask_file), 'decorationMaskMethod': 'actual output alpha inside complete native decorated end segments only; rectangular end selection, no full-frame mask, no semantic/color extraction', 'conservativeFrameGuardWidths': [gx,0,gx,0], 'recommendedRenderBorder': [gx,old_vertical,gx,old_vertical], 'recommendedRenderBorderOrder':'left,top,right,bottom', 'minimumCenterWidthAtNativeCanvas':size[0]-2*gx, 'recommendedBorderChangesOnlyRenderingNotLayoutOrHitArea':True, 'originalNineSliceBorderIsOnlyTargetContractNotProofOfNewOrnamentContainment': True, 'outerEdgeAlphaMaximum': edge, 'userVisualAccepted': False}
                rows.append(row_record)
    assert len(rows) == 8
    write(ROOT / 'assets.json', {'schemaVersion': 1, 'status': 'technically-normalized-candidates', 'count': 8, 'nativeAICalls': 2, 'newAICallsForNormalization': 0, 'nativeChecks': native_checks, 'assets': rows})
    font = ImageFont.truetype(str(ART / 'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'), 18)
    canvas = Image.new('RGB', (1020, 900), (244, 239, 224))
    draw = ImageDraw.Draw(canvas)
    for panel, bg in enumerate([(244, 239, 224), (24, 43, 39)]):
        draw.rectangle((0, panel*450, 1019, panel*450+449), fill=bg)
        for col, kind in enumerate(['primary', 'secondary']):
            for i, state in enumerate(states):
                row = next(x for x in rows if x['id'].startswith('assets/common/') and x['kind']==kind and x['state']==state)
                im = Image.open(row['file']).convert('RGBA')
                x = col*510+18; y = panel*450+i*145+38
                canvas.paste(im, (x,y), im)
                draw.text((x, panel*450+i*145+9), kind+' / '+state, font=font, fill=(24,65,52) if panel==0 else (245,235,208))
    canvas.save(ROOT/'buttons-six-states-light-dark.jpg', quality=95)
    lines = ['# 春节按钮：实际附图母图切片及规格适配', '', '2次真实AI调用，8张技术适配PNG（主/副各正常、按下、禁用，以及功能UI主/副正常）。技术切片不是8次AI。原母图与参考拼图/6张所含原图冻结保留。三态母图实际比原控件画布更扁，因此按高度等比保留两端、只对无字中段作横向压缩；整数取整误差逐图记录。保持原画布和九宫格数值，不声称保留旧边界像素，也不以旧九宫格数值冒充新饰件完整落在其内。', '', '已实际打开两张native及两张亮/暗底预览：道家Q版青玉/象牙暖纸/暖金，红结灯笼元宝春节点缀清楚；按下更深内凹，禁用淡化；真实Alpha、无纸底/发光雾、框体完整。用户视觉验收仍待确认。', '']
    for row in rows:
        lines += ['## '+row['id'], '', '成图：`'+row['file']+'`；SHA `'+row['sha256']+'`；尺寸 '+str(row['size'])+'。', '实际技术输入：']
        for ref in row['actualTechnicalImageInputs']:
            lines += ['- `'+ref['file']+'`：'+ref['purpose']+'。']
        lines += ['该母图实际AI参考图（不是另一次新切片AI调用）：']
        for ref in row['actualNativeAIReferenceImages']:
            lines += ['- `'+ref['file']+'`：'+ref['purpose']+'。']
            for inc in ref.get('includedOriginalImages', []):
                lines += ['  - 拼图所含原图：`'+inc['archivedByteIdenticalCopy']+'`：'+inc['purpose']+'。创建拼图时原路径 `'+inc['originalFileAtCompositeCreation']+'`。']
        lines += ['检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。', '']
    (ROOT/'README.md').write_text('\n'.join(lines).rstrip()+'\n', encoding='utf-8', newline='\n')
    print(json.dumps({'count':len(rows), 'outputManifest':str(ROOT/'assets.json')},ensure_ascii=False))


if __name__ == '__main__':
    main()
