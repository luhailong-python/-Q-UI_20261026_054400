"""Freeze a review-stage overlay; no art generation or baseline overwrite."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parent
OUT = ROOT/'records/reference-refresh-stage-v2'
ZIP = ROOT/'delivery/yifu_zhen_wanyao_reference_refresh_stage_v2a_20261128.zip'

def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    if ZIP.exists():
        raise SystemExit('Existing stage ZIP is immutable; use another version for later changes.')
    review=read(ROOT/'candidates/reference-refresh-all-20261128/review-summary.json')
    browser=read(ROOT/'candidates/reference-refresh-all-20261128/browser-validation.json')
    baseline=read(ROOT/'records/complete-art-verification.json')
    unity=read(PROJECT/'unity-project-v1/IntegrationReports/playmode-review.json')
    dagger=read(PROJECT/'unity-project-v1/IntegrationReports/dagger-override-review.json')
    assert review['generatedGroupCount']==26 and review['actualReferenceCallConfirmedCount']==26
    assert not review['integrityErrors'] and browser['passed'] and browser['all26ActualInputRecordsComplete']
    assert browser['decodedImageCount']==52 and baseline['passed'] and not baseline['frozenImagesOrArchivesModified']
    assert unity['passed'] and unity['functionalChecksPassed'] and unity['editorSessionClean']
    assert len(unity['checks'])==13 and not unity['runtimeErrors'] and not unity['editorDiagnostics']
    assert dagger['passed'] and dagger['editorSessionClean']
    OUT.mkdir(parents=True,exist_ok=True)
    selected={}
    def add(file,rel=None):
        assert file.is_file()
        name=rel or file.relative_to(ROOT).as_posix()
        assert not name.startswith('/') and '..' not in Path(name).parts
        selected['yifu_zhen_wanyao_art/'+name]=file
    for dirname in ['candidates/reference-refresh-all-20261128','candidates/reference-refresh-20261128','runtime-overrides-v2']:
        for f in (ROOT/dirname).rglob('*'):
            if f.is_file() and '__pycache__' not in f.parts and f.suffix not in ['.pyc','.log']:add(f)
    for name in ['docs/REFERENCE_REFRESH_STAGE_V2_20261128.md','docs/ACCEPTANCE.md','docs/REFERENCE_IMAGE_WORKFLOW.md',
                 'records/reference-coverage-20261128.json','records/reference-coverage-20261128.csv','records/reference-coverage-20261128.md',
                 'records/complete-art-verification.json','records/review-stage/browser-validation.json',
                 'records/review-stage/gallery-browser.json','source/qa_review_stage.cjs',
                 'source/build_reference_refresh_review.py','source/qa_reference_refresh_review.cjs','source/build_reference_coverage.py',
                 'source/adopt_approved_dagger.py','source/finalize_reference_refresh_stage.py']:
        add(ROOT/name)
    for name in ['index.html','catalog.js','catalog.css','catalog-view.js','review-player.js','review-player.css',
                 'playback.html','composite-playback.html','fx-playback.html']:
        add(ROOT/'previews'/name)
    for f in (ROOT/'previews/review-stage').glob('*.png'):
        add(f)
    evidence=['playmode-review.json','playmode-review-batch-repro.json','playmode-review-normal-repro.json',
              'dagger-override-review.json','dagger-override-first-attempt.json','search-startup-race-review.json',
              'disk-validation.json','csharp-syntax.json','meta-validation.json']
    for name in evidence:add(PROJECT/'unity-project-v1/IntegrationReports'/name,'records/reference-refresh-stage-v2/unity/'+name)
    for f in (PROJECT/'unity-project-v1/IntegrationReports/captures').glob('*.png'):
        add(f,'records/reference-refresh-stage-v2/unity/captures/'+f.name)
    status={'recordedAtUtc':datetime.now(timezone.utc).isoformat(),'stage':'reference-backed-candidates-and-approved-dagger-runtime',
            'generatedSourceGroups':26,'confirmedActualReferenceCallGroups':26,'newCandidateGroupsAdopted':0,
            'approvedDaggerRuntimeOverrideAdopted':True,'frozenBaselineImagesModified':False,
            'unityReviewChecksPassed':13,'unityEditorSessionClean':True,'candidateBrowserPassed':True,
            'realCombatGameplayVerified':False,'physicalInputDevicesVerified':False,'wholeGameFinalAccepted':False,
            'remaining':['User visual review of26 candidate groups','Production slicing/pivots/9-slice and native-scale checks',
                         'Character candidate identity/outline matching against approved walk frames',
                         'Ground seam repair and repeat recheck before adoption','Real combat/UI workflows and physical device review'],
            'dependencies':[{'file':'yifu_zhen_wanyao_complete_art_20261029.zip','sha256':baseline['archiveSha256'],
                             'purpose':'Existing baseline source art directory; extract this stage into the same yifu_zhen_wanyao_art root.'}],
            'unityProjectRecovery':'Use the own-project Git LFS branch; this overlay is not a game installer.',
            'historicalReferenceFactsPreserved':True,'motherLibraryUpdated':False}
    (OUT/'status.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    add(OUT/'status.json')
    entries=[{'name':name,'source':str(file),'size':file.stat().st_size,'sha256':sha(file)} for name,file in sorted(selected.items())]
    record={'stage':'reference-refresh-v2','zip':str(ZIP),'entryCount':len(entries),'entries':entries,
            'selfManifestNotInsideArchive':True,'purpose':'Review-stage overlay, not whole-game final acceptance.'}
    (OUT/'package-manifest.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    ZIP.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(ZIP,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as archive:
        for name,file in sorted(selected.items()):archive.write(file,name)
    expected={e['name']:e for e in entries}
    with zipfile.ZipFile(ZIP) as archive:
        assert archive.testzip() is None and set(archive.namelist())==set(expected)
        for name,e in expected.items():
            raw=archive.read(name)
            assert len(raw)==e['size'] and hashlib.sha256(raw).hexdigest()==e['sha256']
    digest=sha(ZIP)
    ZIP.with_suffix('.zip.sha256').write_text(digest+'  '+ZIP.name+'\n',encoding='ascii')
    record.update(zipSha256=digest,zipSize=ZIP.stat().st_size,archiveCrcAndAllEntryHashesVerified=True)
    (OUT/'package-manifest.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:record[k] for k in ['zip','zipSha256','zipSize','entryCount','archiveCrcAndAllEntryHashesVerified']}))

if __name__=='__main__':main()
