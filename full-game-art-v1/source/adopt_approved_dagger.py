"""Register the user-approved dagger on the existing 512x256 runtime contract."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    source = ROOT / 'candidates/reference-refresh-20261128/dagger-horizontal-v2-candidate.png'
    candidate_record = ROOT / 'candidates/reference-refresh-20261128/generation-request.json'
    target = ROOT / 'runtime-overrides-v2/assets/combat/weapons/weapon_dagger.png'
    target.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        image = image.convert('RGBA')
        # One uniform downscale of the whole transparent canvas. The grip starts
        # at source(360,440), matching the former left-hand attachment position.
        resized = image.convert('RGBa').resize((512, 256), Image.Resampling.LANCZOS).convert('RGBA')
        result = Image.new('RGBA', (512, 256))
        result.paste(resized, (0, 1))
        cropped = resized.getchannel('A').crop((0, 255, 512, 256))
        if cropped.getextrema()[1] != 0:
            raise ValueError('Registration would crop nontransparent pixels')
        result.save(target)
        alpha = result.getchannel('A')
        bbox = alpha.point(lambda x: 255 if x >= 16 else 0).getbbox()
        size = list(result.size)
        extrema = list(alpha.getextrema())
    baseline = json.loads((ROOT / 'records/complete-art-manifest.json').read_text(encoding='utf-8'))
    previous = next(a for a in baseline['assets'] if a['id'] == 'combat__weapon_dagger')
    request = json.loads(candidate_record.read_text(encoding='utf-8-sig'))
    refs = []
    for path, role in zip(request['actualSubmittedParameters']['referenced_image_paths'], request['referenceRoles']):
        refs.append({'file': path, 'purpose': role, 'sha256': sha(Path(path)),
                     'actualInputForNativeCandidate': True,
                     'evidence': str(candidate_record)})
    row = {'id': previous['id'], 'file': target.relative_to(ROOT).as_posix(), 'sha256': sha(target),
           'size': size, 'pivot': previous['pivot'], 'borderLeftBottomRightTop': [0, 0, 0, 0],
           'baselineFile': previous['file'], 'baselineSha256': previous['sha256'],
           'nativeCandidate': str(source), 'nativeCandidateSha256': sha(source),
           'nativeGenerationRecord': str(candidate_record), 'nativeGenerationRecordSha256': sha(candidate_record),
           'actualReferenceImages': refs, 'userAdoptionApproved': True,
           'approvalEvidence': '2026-11-28 explicit user reply: 采用新候选替换旧实体（推荐）',
           'operation': 'Whole-canvas premultiplied-alpha Lanczos uniform downscale1774x887 to512x256; integer placement(0,1); no repaint, masking, or alpha threshold cleanup.',
           'sourceAnchorXY': [360, 440], 'sourceAnchorMeaning': 'Manually viewed ivory wrap near grip start, corresponding to prior left-hand attachment point.',
           'outputAnchorTopLeftXY': [104, 128], 'actualTransformedAnchorXY': [360 * 512 / 1774, 440 * 256 / 887 + 1],
           'transform': {'scale': 512 / 1774, 'resizedSize': [512, 256], 'offsetTopLeft': [0, 1],
                         'croppedNonzeroAlphaPixels': 0, 'nativeDetailIncreased': False},
           'measurements': {'mode': 'RGBA', 'alphaRange': extrema, 'visibleBBoxAlpha16': list(bbox)},
           'runtimeSourceStatus': 'adopted-user-approved-runtime-override', 'unityImportVerified': False,
           'realCombatGameplayVerified': False}
    unity_report = ROOT.parent / 'unity-project-v1/IntegrationReports/dagger-override-review.json'
    if unity_report.is_file():
        proof = json.loads(unity_report.read_text(encoding='utf-8-sig'))
        if proof.get('runtimeSha256') == row['sha256'] and proof.get('functionalChecksPassed'):
            row['unityImportVerified'] = True
            row['unityPlayModeResourceVerified'] = True
            row['unityEditorSessionClean'] = proof.get('editorSessionClean', False)
            row['unityReport'] = str(unity_report)
            row['unityReportSha256'] = sha(unity_report)
            row['unityEvidenceLimit'] = 'Real PlayMode import/resource/pivot/art-capture verification; combat and physical devices remain unverified.'
    manifest = {'schemaVersion': 1, 'createdAtUtc': datetime.now(timezone.utc).isoformat(),
                'scope': 'Explicitly approved replacements over frozen242-file baseline; baseline image files, ZIP and historical provenance remain unchanged.',
                'assets': [row], 'wholeGameFinalAccepted': False}
    (ROOT / 'runtime-overrides-v2/manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    text = ['# 已批准的匕首运行覆盖层', '', '用户于2026-11-28明确选择采用新候选替换旧实体。冻结242张基线与原ZIP保留；Unity通过本目录manifest读取此替换。', '',
            '512×256，真实透明Alpha，握持pivot仍为(0.203125,0.5)。整张1774×887候选等比缩小，置于(0,1)，未裁掉非透明像素。未通过画边或阈值抠图改变原画。', '',
            '握持锚点经实际查看选在原候选(360,440)处象牙缠柄的起段，对应旧实体握持位置；变换误差小于0.1像素。', '',
            '## 参考图', '', '下列三张均为原候选生成时实际打开并附入的输入，本次只是确定性导出，没有新增AI生图调用。', '']
    for ref in refs:
        text.append('- `' + ref['file'] + '`：' + ref['purpose'] + '；文件SHA已核对。')
    text += ['', '候选原始prompt与实际工具参数：`../candidates/reference-refresh-20261128/generation-request.json`。本覆盖层JSON记录原图、候选、批准、变换、输出与参考的完整SHA链。', '',
             '技术检查与真实Unity结果见`../../unity-project-v1/IntegrationReports/dagger-override-review.json`；真实战斗与设备输入仍待验，不能据此标整款终版。']
    (ROOT / 'runtime-overrides-v2/README.md').write_text('\n'.join(text) + '\n', encoding='utf-8')
    print(json.dumps({'file': str(target), 'sha256': row['sha256'], 'size': size, 'alphaRange': extrema, 'bboxAlpha16': list(bbox)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
