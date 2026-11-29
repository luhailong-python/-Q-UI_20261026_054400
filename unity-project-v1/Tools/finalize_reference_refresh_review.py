"""Bind the real115-resource PlayMode report to current sources and6captures."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from PIL import Image
from prepare_project import selected_art_sources

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT.parent / 'full-game-art-v1'
REPORTS = ROOT / 'IntegrationReports/v3-reference-refresh'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def main():
    baseline, selected, layers = selected_art_sources()
    manifest_path = ART / 'runtime-overrides-v3/manifest.json'
    manifest = read(manifest_path)
    report_file = REPORTS / 'playmode-review.json'
    report = read(report_file)
    catalog_file = ROOT / 'Assets/Resources/DaoArtCatalog.json'
    catalog = read(catalog_file)
    errors = []
    if report.get('manifestSha256') != sha(manifest_path):
        errors.append('PlayMode report is not bound to the currentv3manifest')
    expected = {a['id']: a for a in manifest['assets']}
    actual = {a['id']: a for a in report['assetChecks']}
    if len(expected) != 115 or set(expected) != set(actual):
        errors.append('Real asset-check IDs do not exactly match115approved IDs')
    for key, entry in expected.items():
        check = actual.get(key, {})
        copy = ROOT / 'Assets/Resources/DaoArt' / (key + '.png')
        if check.get('sha256') != entry['sha256'] or not check.get('passed') or sha(copy) != entry['sha256']:
            errors.append('Actual resource evidence/copy mismatch: ' + key)
    if report.get('actualWalkSpriteCount') != 44 or report.get('actualActorCount') != 11:
        errors.append('Actual11actor/44pose playback did not pass')
    if report.get('explosionDistinctSpriteCount') != 6 or report.get('firefieldDistinctSpriteCount') != 6:
        errors.append('Actual6+6FX playback did not pass')
    if report.get('groundOppositeEdgeDifferenceMax') != 0:
        errors.append('Unity decoded ground edges do not match')
    capture_rows = []
    for file in report.get('captureFiles', []):
        path = ROOT / file
        if not path.resolve().is_relative_to((REPORTS / 'captures').resolve()):
            errors.append('Unexpected capture path ' + file)
            continue
        with Image.open(path) as image:
            image.load()
            dimensions = list(image.size)
        expected_size = [1080, 1920] if 'portrait' in path.name else [1920, 1080]
        if dimensions != expected_size:
            errors.append('Capture dimensions ' + file)
        capture_rows.append({'file': str(path), 'sha256': sha(path), 'size': dimensions,
                             'actuallyRenderedByUnityPlayMode': True,
                             'actualVisualInspection': 'pending-review-of-these-exact-hashes'})
    if len(capture_rows) != 6:
        errors.append('SixactualCamera captures required')
    source_hashes = {p.relative_to(ROOT).as_posix(): sha(p) for p in sorted((ROOT / 'Assets').rglob('*.cs'))}
    passed = bool(report.get('passed') and report.get('functionalChecksPassed') and report.get('editorSessionClean') and not errors)
    bound = {'schemaVersion': 1, 'boundAtUtc': datetime.now(timezone.utc).isoformat(),
             'passed': passed, 'integrityErrors': errors,
             'method': 'Hash/PNG binding of actualEditorPlayMode result to115approved source records and sixactualCamera captures; this does not create runtime evidence by itself.',
             'editorReport': {'file': str(report_file), 'sha256': sha(report_file)},
             'manifest': {'file': str(manifest_path), 'sha256': sha(manifest_path), 'entries': len(expected)},
             'catalog': {'file': str(catalog_file), 'sha256': sha(catalog_file), 'sourceLayerCounts': dict(Counter(a['sourceLayer'] for a in catalog['assets']))},
             'validatedSourceLayers': layers, 'sourceCSharpSha256': source_hashes,
             'captures': capture_rows, 'actualStaticCharacters': 27,
             'actualAnimatedActors': report.get('actualActorCount'), 'actualWalkSprites': report.get('actualWalkSpriteCount'),
             'actualExplosionSprites': report.get('explosionDistinctSpriteCount'), 'actualFirefieldSprites': report.get('firefieldDistinctSpriteCount'),
             'realCombatGameplayVerified': False, 'physicalInputDevicesVerified': False,
             'wholeGameFinalAccepted': False,
             'limitations': ['Resource and art-scene review only; full gameplay/business flow remains unverified.',
                             'CameraRenderTexture captures are not physical-display/device safe-area tests.',
                             'Minimum startup wait is not a general Search-ready synchronization guarantee.']}
    visual_file = REPORTS / 'visual-capture-review.json'
    if visual_file.is_file():
        viewed = {a['file']: a for a in read(visual_file).get('captures', [])}
        for row in bound['captures']:
            prior = viewed.get(row['file'])
            if prior and prior.get('sha256') == row['sha256'] and prior.get('actualVisualInspection', '').startswith('actually-opened'):
                for key in ('actualVisualInspection', 'visualReviewedAtUtc', 'visualFinding'):
                    row[key] = prior.get(key)
        bound['visualCaptureReview'] = {'file': str(visual_file), 'sha256': sha(visual_file),
                                      'sixActuallyOpened': all(a['actualVisualInspection'].startswith('actually-opened') for a in bound['captures']),
                                      'userFinalApproval': False}
    original_file = REPORTS / 'original-thirteen-check-review.json'
    if original_file.is_file():
        original = read(original_file)
        bound['originalThirteenCheckReview'] = {'file': str(original_file), 'sha256': sha(original_file),
                                              'passed': original['passed'], 'checkCount': len(original['checks']),
                                              'runtimeErrors': original['runtimeErrors'], 'editorDiagnostics': original['editorDiagnostics']}
    (REPORTS / 'bound-evidence.json').write_text(json.dumps(bound, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'passed': passed, 'assets': len(actual), 'captures': len(capture_rows), 'errors': errors}, ensure_ascii=False))
    if not passed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
