"""Audit recorded image inputs without changing historical generation records."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import csv
import hashlib
import io
import json

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def main():
    manifest = read(ROOT / 'records/complete-art-manifest.json')
    audit = read(ROOT / 'records/history-reference-review/audit.json')
    by_id = {a['id']: g for g in audit['groups'] for a in g['formalDerivedAssets']}
    errors = []
    records = []
    sources = {}
    for art in manifest['assets']:
        row = {'id': art['id'], 'file': art['file'], 'sha256': art['sha256'],
               'kind': art.get('kind', 'branding'), 'existingVisualStatus': art.get('status'),
               'generationRecord': None, 'actualImageInputs': [],
               'referenceInputsAreAncestralEvidence': False}
        final = ROOT / art['file']
        row['formalFileHashMatches'] = sha(final) == art['sha256']
        if not row['formalFileHashMatches']:
            errors.append('Formal file changed: ' + art['id'])
        gen = None
        if art['id'] in by_id:
            group = by_id[art['id']]
            gen = Path(group['generationRecord'])
            row['historicalGroup'] = group['group']
            row['nativeSource'] = group['source']
        elif row['kind'] == 'new-static':
            gen = ROOT / art['sourceGenerationRecord']
            row['nativeSource'] = str(ROOT / art['sourceAtlas'])
        elif row['kind'] in ('environment', 'character-walk-frame'):
            row['nativeSource'] = art['sourceFile']
            gen = Path(art['sourceFile'] + '.generation.json')
        elif row['kind'] == 'branding':
            # Resized brand variants name an intermediate master. Follow the
            # recorded native family, rather than treating missing sidecars as no input.
            name = 'yifu-zhen-wanyao-logo-primary' if 'logo-primary' in art['id'] else 'yifu-zhen-wanyao-brand-emblem'
            row['nativeSource'] = str(ROOT / ('branding-v1/assets/native/' + name + '.png'))
            row['immediateSource'] = str(ROOT / art['source'])
            gen = Path(row['nativeSource'] + '.generation.json')
        if gen:
            data = read(gen)
            row['generationRecord'] = str(gen)
            row['generationRecordSha256'] = sha(gen)
            native = Path(row['nativeSource'])
            row['nativeSourceSha256'] = sha(native)
            expected = data.get('sha256')
            row['nativeSourceMatchesGenerationRecord'] = expected == row['nativeSourceSha256']
            if expected and not row['nativeSourceMatchesGenerationRecord']:
                errors.append('Native source mismatch: ' + art['id'])
            args = data.get('actualSubmittedToolArguments')
            refs = args.get('referenced_image_paths') if isinstance(args, dict) else []
            refs = refs if isinstance(refs, list) else []
            evidence = {r.get('file', r.get('path')): r for r in data.get('references', []) if isinstance(r, dict)}
            for path in refs:
                old = evidence.get(path, {})
                ref = Path(path)
                actual = sha(ref) if ref.is_file() else None
                recorded = old.get('sha256')
                entry = {'file': path, 'purpose': old.get('role', old.get('purpose')),
                         'exists': ref.is_file(), 'currentSha256': actual,
                         'recordedSha256': recorded,
                         'recordedHashMatches': bool(recorded and recorded == actual),
                         'viewingEvidence': old.get('role', 'See historical generation record; this audit does not replay generation')}
                row['actualImageInputs'].append(entry)
                if not entry['recordedHashMatches']:
                    errors.append('Reference missing/hash mismatch: ' + art['id'] + ' ' + path)
            if refs:
                row['inputStatus'] = 'actual-image-input-confirmed-for-last-native-generation'
                row['inputEvidence'] = 'Explicit actualSubmittedToolArguments.referenced_image_paths, independently hashed reference files.'
                row['referenceInputsAreAncestralEvidence'] = True
                row['ancestryLimit'] = 'Does not mean that the referenced older master itself was generated with an image input.'
            else:
                row['inputStatus'] = 'text-only-native-origin-confirmed'
                row['inputEvidence'] = 'Actual image inputs omitted/empty and recorded references empty; original statement preserved.'
                row['nativeActualArgumentsType'] = type(args).__name__
                row['nativeArgumentsImageInputValue'] = args.get('referenced_image_paths', 'omitted') if isinstance(args, dict) else args
                if data.get('references'):
                    errors.append('Ambiguous reference metadata: ' + art['id'])
            sources.setdefault(str(gen), {'source': row['nativeSource'], 'generationRecord': str(gen),
                                           'inputStatus': row['inputStatus'], 'formalIds': []})['formalIds'].append(art['id'])
        elif row['kind'] == 'technical-data':
            row['inputStatus'] = 'procedural-technical-data-no-AI-call'
            row['inputEvidence'] = 'Manifest explicitly states newAIGeneration:false and records deterministic algorithm.'
            row['algorithm'] = art.get('algorithm', art.get('operation'))
            if art.get('newAIGeneration') is not False:
                errors.append('Technical data lacks non-AI evidence: ' + art['id'])
        else:
            row['inputStatus'] = 'preserved-source-per-call-image-input-unverified'
            row['inputEvidence'] = 'Preserved byte-identical accepted source; current delivery has no verified per-call image input record.'
            row['preservedSource'] = art.get('sourceFile')
        records.append(row)
    screens = []
    for screen in manifest['screens']:
        valid = sha(ROOT / screen['file']) == screen['sha256']
        if not valid:
            errors.append('UI screen changed: ' + screen['file'])
        screens.append({**screen, 'hashMatches': valid,
                        'inputStatus': 'preserved-UI-design-per-call-image-input-unverified',
                        'inputEvidence': 'Frozen/composed accepted design. This audit does not infer historical image attachments.'})
    count = dict(Counter(r['inputStatus'] for r in records))
    overrides = []
    selected_counts = Counter(r['inputStatus'] for r in records)
    override_file = ROOT / 'runtime-overrides-v2/manifest.json'
    if override_file.is_file():
        for art in read(override_file)['assets']:
            previous = next(row for row in records if row['id'] == art['id'])
            verified = sha(ROOT / art['file']) == art['sha256']
            if not verified:
                errors.append('Runtime override hash mismatch: ' + art['id'])
            refs = []
            for ref in art['actualReferenceImages']:
                valid = sha(Path(ref['file'])) == ref['sha256']
                refs.append({**ref, 'currentHashMatches': valid})
                if not valid:
                    errors.append('Override reference mismatch: ' + art['id'])
            overrides.append({'id': art['id'], 'file': art['file'], 'sha256': art['sha256'],
                              'fileHashMatches': verified, 'userAdoptionApproved': art['userAdoptionApproved'],
                              'actualImageInputs': refs, 'inputStatus': 'actual-image-input-confirmed-for-last-native-generation',
                              'baselineInputStatus': previous['inputStatus'],
                              'nativeGenerationRecord': art['nativeGenerationRecord'],
                              'unityImportVerified': art.get('unityImportVerified', False)})
            selected_counts[previous['inputStatus']] -= 1
            selected_counts['actual-image-input-confirmed-for-last-native-generation'] += 1
    result = {'schemaVersion': 1, 'checkedAtUtc': datetime.now(timezone.utc).isoformat(),
              'scope': '242 frozen baseline runtime files and 131 frozen UI designs; later approved runtime overrides are recorded separately.',
              'historicalFactsModified': False, 'allImagesHadAttachedReferences': False,
              'inputStatusCounts': count, 'uniqueTextOnlyNativeGroups': sum(s['inputStatus'] == 'text-only-native-origin-confirmed' for s in sources.values()),
              'formalCount': len(records), 'uiDesignCount': len(screens), 'integrityErrors': errors,
              'assets': records, 'nativeGenerationGroups': list(sources.values()), 'screens': screens,
              'approvedRuntimeOverrides': overrides, 'selectedRuntimeInputStatusCounts': dict(selected_counts),
              'newCandidateScope': 'User requested all prior 22 text-only groups to be regenerated with actual inputs; audit additionally finds four native groups (26 total). New candidates do not alter old provenance.'}
    path = ROOT / 'records/reference-coverage-20261128.json'
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    buf = io.StringIO(newline='')
    writer = csv.writer(buf, lineterminator='\n')
    writer.writerow(['id', 'kind', 'file', 'inputStatus', 'generationRecord', 'actualReferencePaths', 'sha256', 'formalFileHashMatches'])
    for row in records:
        writer.writerow([row['id'], row['kind'], row['file'], row['inputStatus'], row['generationRecord'], '; '.join(r['file'] for r in row['actualImageInputs']), row['sha256'], row['formalFileHashMatches']])
    (ROOT / 'records/reference-coverage-20261128.csv').write_text(buf.getvalue(), encoding='utf-8-sig', newline='\n')
    lines = ['# 全242张正式资源的实际图像输入核对', '',
             '此表核对冻结基线，保留原有生成事实；新候选与已批准运行覆盖层另行追溯。', '',
             '| 原始输入状态 | 正式PNG数量 |', '|---|---:|']
    labels = {'text-only-native-origin-confirmed': '实际未附图的历史纯文母图派生',
              'actual-image-input-confirmed-for-last-native-generation': '最近一次母图生成实际附图，路径及哈希已核对',
              'procedural-technical-data-no-AI-call': '确定性程序数据纹理，无AI调用',
              'preserved-source-per-call-image-input-unverified': '保留旧素材，逐次调用附图证据尚未确认'}
    for key, n in count.items():
        lines.append(f'| {labels[key]} | {n} |')
    lines += ['', f'共{result["uniqueTextOnlyNativeGroups"]}组历史纯文母图，不能补记成当时曾附图。131张冻结UI设计保留原有像素，不以设计存在证明它的每次原始生图都附过参考。',
              '', '“最近一次实际附图”指44张行走帧与Logo等母图的真实调用输入；它们引用的旧身份母图仍可能属于纯文历史，不能据此追溯改写祖先。',
              '', '逐张绝对输入路径、用途、生成记录、SHA和源文件核对结果见同名JSON；CSV可筛选242张。',
              '', f'完整性错误数：{len(errors)}。']
    if overrides:
        lines += ['', '## 已批准运行覆盖层', '',
                  f'另外核对{len(overrides)}张获用户批准的运行替换（当前为匕首）。Unity目前选择242张中实际附图来源{selected_counts["actual-image-input-confirmed-for-last-native-generation"]}张，仍来自历史纯文母图{selected_counts["text-only-native-origin-confirmed"]}张；其余74旧素材与2程序纹理状态不变。旧图历史不改写。',
                  '', '替换层的三张实际参考路径、用途、哈希与采用批准见`runtime-overrides-v2/manifest.json`。']
    (ROOT / 'records/reference-coverage-20261128.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(json.dumps({'formalCount': len(records), 'counts': count, 'textOnlyGroups': result['uniqueTextOnlyNativeGroups'], 'errors': errors}, ensure_ascii=False))
    if errors:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
