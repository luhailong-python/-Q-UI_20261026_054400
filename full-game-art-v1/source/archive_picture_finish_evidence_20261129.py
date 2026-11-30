"""Bundle only this project's cited old text evidence and the new candidate supplement."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import zipfile

ART = Path(__file__).resolve().parents[1]
PROJECT = ART.parent
OUT = ART/'records/reference-evidence-recheck-20261129'


def sha(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def walk(value):
    if isinstance(value, dict):
        if value.get('path') and value.get('exists') and value.get('sha256'):
            yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def main():
    audit = json.loads((OUT/'audit.json').read_text(encoding='utf-8'))
    paths = {}
    for row in walk(audit):
        original = Path(row['path']).resolve()
        if not original.is_relative_to(PROJECT) or original.suffix.lower() not in {'.json', '.csv', '.md', '.txt'}:
            continue
        if original.is_relative_to(OUT):
            continue
        assert sha(original) == row['sha256']
        paths[str(original)] = row['sha256']
    copies = []
    for name, digest in sorted(paths.items()):
        original = Path(name)
        copied = OUT/'evidence'/original.relative_to(PROJECT)
        copied.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(original, copied)
        assert sha(copied) == digest
        copies.append({'originalAbsolutePath': name, 'archivedCopy': copied.relative_to(ART).as_posix(),
                       'sha256': digest, 'operation': 'Byte-identical existing in-project text evidence; no history rewritten.'})
    index = {'scope': 'Only cited in-project old text records; no external references, upstream clone, credentials or caches copied.',
             'evidenceCopies': copies, 'externalPathsAreOnlyRecordedIdentities': True}
    (OUT/'evidence-copy-index.json').write_text(json.dumps(index, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
    archive = ART/'delivery/yifu_zhen_wanyao_picture_finish_and_classic_candidates_20261129.zip'
    if archive.exists():
        raise FileExistsError('Keep the existing frozen supplement ZIP')
    members = set()
    for folder in [OUT, ART/'candidates/classic-heroes-v1-20261129']:
        members.update(p for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
    members.update([ART/'records/picture-delivery-acceptance-20261129.json',
                    ART/'source/finalize_picture_delivery_20261129.py', Path(__file__)])
    entries = []
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as package:
        for p in sorted(members):
            name = 'yifu_zhen_wanyao_art/'+p.relative_to(ART).as_posix()
            package.write(p, name)
            entries.append({'file': p.relative_to(ART).as_posix(), 'sha256': sha(p), 'zipPath': name})
    with zipfile.ZipFile(archive) as package:
        assert package.testzip() is None
        for row in entries:
            assert hashlib.sha256(package.read(row['zipPath'])).hexdigest() == row['sha256']
    digest = sha(archive)
    archive.with_suffix('.zip.sha256').write_text(digest+'  '+archive.name+'\n', encoding='ascii')
    report = {'file': str(archive), 'size': archive.stat().st_size, 'sha256': digest,
              'entryCount': len(entries), 'crcAndAllEntryHashesPassed': True, 'entries': entries,
              'baseRuntimePicturesRemainInOriginalPlusV3Packages': True,
              'newClassicCharactersAreCandidatesNotAdoptedRuntimeIds': True}
    (ART/'records/picture-finish-supplement-package-20261129.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
    print(json.dumps({'archivedEvidenceRecords': len(copies), 'supplementBytes': archive.stat().st_size,
                      'entryCount': len(entries), 'sha256': digest}, ensure_ascii=False))


if __name__ == '__main__':
    main()
