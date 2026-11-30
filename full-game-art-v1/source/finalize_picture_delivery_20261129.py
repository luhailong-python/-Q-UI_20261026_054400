"""Verify the adopted picture scope and export three independent expansion candidates.

No accepted picture, frozen manifest or ZIP is overwritten. Crops only clear
alpha<=1 numerical tails; original AI outputs and their real requests are kept.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from PIL import Image

ART = Path(__file__).resolve().parents[1]
PROJECT = ART.parent
CAND = ART / 'candidates/classic-heroes-v1-20261129'


def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def sha(p):
    return hashlib.file_digest(p.open('rb'), 'sha256').hexdigest()


def write(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')


def main():
    native = CAND / 'classic-heroes-spaced-native.png'
    im = Image.open(native).convert('RGBA')
    assert im.size == (1942, 809)
    alpha = im.getchannel('A')
    assert alpha.crop((620, 0, 690, 809)).getextrema()[1] <= 1
    assert alpha.crop((1250, 0, 1320, 809)).getextrema()[1] <= 1
    exports = []
    for name, cn, lo, hi in [('guan-yu', '关羽', 0, 648), ('wu-song', '武松', 648, 1295), ('sun-wukong', '孙悟空', 1295, 1942)]:
        crop = im.crop((lo, 0, hi, 809))
        before = crop.getchannel('A')
        count = sum(n for v, n in enumerate(before.histogram()) if v == 1)
        after = before.point(lambda x: 0 if x <= 1 else x)
        crop.putalpha(after)
        assert after.getbbox()
        assert max(after.crop(b).getextrema()[1] for b in [(0,0,hi-lo,1),(0,808,hi-lo,809),(0,0,1,809),(hi-lo-1,0,hi-lo,809)]) == 0
        path = CAND / (name+'-candidate.png')
        crop.save(path)
        exports.append({'name': cn, 'file': str(path), 'sha256': sha(path), 'size': list(crop.size),
                        'alphaRange': list(after.getextrema()), 'visibleBounds': list(after.getbbox()),
                        'cropBox': [lo, 0, hi, 809], 'alphaOneTailPixelsCleared': count,
                        'operation': 'Native-pixel rectangular extraction; alpha<=1 tails set to0; no resampling or repaint.',
                        'generationEvidence': str(CAND/'spacing-generation.json'),
                        'actualInputForLastAICall': str(CAND/'classic-heroes-native.png'),
                        'ancestralStyleInputForFirstAICall': str(ART/'candidates/reference-refresh-all-20261128/ui-environment/21-hero-roster.png'),
                        'userVisualAccepted': False, 'inExistingRuntime242': False})
    write(CAND/'candidate-manifest.json', {'createdAtUtc': datetime.now(timezone.utc).isoformat(),
          'status': 'three-independent-transparent-expansion-candidates-awaiting-user-visual-review',
          'nativeFile': str(native), 'nativeSha256': sha(native), 'actualModel': None, 'actualQuality': None,
          'artDirection': '原创道家Q版；不使用三国志11或现成游戏影视造型', 'assets': exports,
          'visualReview': {'actuallyOpenedLightAndDarkComposite': str(CAND/'spaced-light-dark-inspection.jpg'),
                           'identitiesDistinct': True, 'completePropsAndFeet': True,
                           'straightCutGuttersPassed': True, 'transparentEdgesPassed': True,
                           'notAnAnimationSet': True}})
    lines = ['# 三国、水浒、西游记 · 首组三名原创道家Q版候选', '',
             '关羽、武松、孙悟空为本轮新增人物方向的独立原画候选；不替换现有11身份，不自动并入242个正式运行ID。尚待用户目验，没有制作或声称新增完整动作套组。', '',
             '两次实际内置调用已完成。第一次真正附入本项目已确认的三英雄母图，第二次真正附入第一张新原画调整间距；原生文件、请求和逐次生成记录均保留。未使用三国志11或任何其它游戏/影视图。实际型号与质量未披露，记录为null。', '',
             '## 原生图与实际参考', '',
             f'成图：`{CAND / "classic-heroes-native.png"}`。',
             f'- 实际参考图：`{ART / "candidates/reference-refresh-all-20261128/ui-environment/21-hero-roster.png"}`：已确认同类英雄比例、玉绿/象牙/暖金配色、衣料及手绘边缘；不复制旧英雄身份。',
             '- 检查：三身份可辨；真实Alpha；首版角色的投影X范围重合，不作为可直接竖切母图。', '',
             f'成图：`{native}`。', f'- 实际参考图：`{CAND / "classic-heroes-native.png"}`：锁定本轮三身份、服装与道具，仅调整空间间距。',
             '- 检查：浅深底实际打开，完整脚/刀/尾/棒，两个贯穿竖向间隙可切片；边缘Alpha<=1仅为数值尾值。', '',
             '## 三张单人透明候选与逐图参考', '']
    for row in exports:
        lines += [f'### {row["name"]}', '', f'成图：`{row["file"]}`；尺寸{row["size"]}；SHA `{row["sha256"]}`。',
                  f'- 实际最后一次AI输入：`{row["actualInputForLastAICall"]}`：保持本轮角色身份与画法，拉开空隙。',
                  f'- 前一次AI风格输入：`{row["ancestralStyleInputForFirstAICall"]}`：本项目已确认道家Q版人物比例与色材。',
                  '- 本PNG为上述新原画的技术切片，不是另一次独立生图；不把祖先输入冒称为最后一次同时输入。',
                  '- 检查：PNG解码、真实Alpha、完整可见轮廓、四边透明、原生像素及无损独立矩形切片通过；用户视觉采用待确认。', '']
    (CAND/'README.md').write_text('\n'.join(lines)+'\n', encoding='utf-8', newline='\n')

    manifest = read(ART/'records/runtime-art-manifest-v3.json')
    files, errors = [], []
    for row in manifest['assets'] + manifest['screens']:
        p = ART / row['file']
        actual = sha(p)
        with Image.open(p) as picture:
            picture.load()
            size, mode = list(picture.size), picture.mode
        if actual != row['sha256']:
            errors.append(row['file'])
        files.append({'file': row['file'], 'sha256': actual, 'size': size, 'mode': mode})
    assert not errors
    assert len(manifest['assets']) == 242 and len(manifest['screens']) == 131
    audit = read(ART/'records/reference-evidence-recheck-20261129/audit.json')
    assert audit['integrityErrors'] == [] and audit['all131AreDeterministicLayouts']
    editor = PROJECT/'unity-project-v1/IntegrationReports/v3-reference-refresh/playmode-review.json'
    engine = read(editor)
    assert engine['passed'] and engine['editorSessionClean']
    write(ART/'records/picture-delivery-acceptance-20261129.json', {
        'checkedAtUtc': datetime.now(timezone.utc).isoformat(),
        'userScope': '2026-11-29用户：我只要你做完图就行。',
        'pictureDeliverablesCompleteForConfiguredScope': True, 'missingRequiredPictures': [],
        'formalRuntimeIdCount': 242, 'frozenUiDesignCount': 131, 'decodedHashMatchedPictureCount': len(files),
        'existingBodies': 11, 'existingFourPoseWalkFrames': 44,
        'unityArtIntegrationPassed': True, 'unityEvidence': {'file': str(editor), 'sha256': sha(editor)},
        'runtimeManifest': {'file': str(ART/'records/runtime-art-manifest-v3.json'), 'sha256': sha(ART/'records/runtime-art-manifest-v3.json')},
        'referenceEvidenceRecheck': {'file': str(ART/'records/reference-evidence-recheck-20261129/audit.json'), 'sha256': sha(ART/'records/reference-evidence-recheck-20261129/audit.json')},
        'referenceCounts': audit['proposedCurrent242Counts'], 'allHistoricalAICallsHadImages': 'unproven; never retroactively asserted',
        'frozenUiAreTechnicalCompositions': True, 'artDirection': '本项目已确认的道家Q版；本轮核对未发现必须补画的风格遗漏。',
        'newClassicHeroCandidates': 3, 'newCandidatesUserVisualAccepted': False,
        'newCandidateManifest': str(CAND/'candidate-manifest.json'),
        'completeGameOrDeviceAcceptanceClaimed': False, 'gameplayImplementationInThisUserScope': False,
        'files': files, 'errors': errors})
    print(json.dumps({'pictureScopeComplete': True, 'formalPictures': len(files), 'extraIndependentCandidates': len(exports), 'errors': errors}, ensure_ascii=False))


if __name__ == '__main__':
    main()
