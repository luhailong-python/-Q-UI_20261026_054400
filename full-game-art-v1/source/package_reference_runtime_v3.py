"""Package the approved runtime overlay with current real-editor evidence."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,zipfile

ROOT=Path(__file__).resolve().parents[1];PROJECT=ROOT.parent
OUT=ROOT/'records/reference-runtime-v3';ZIP=ROOT/'delivery/yifu_zhen_wanyao_reference_runtime_v3_20261128.zip'

def read(p):return json.loads(p.read_text('utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    assert not ZIP.exists(),'Frozen ZIP already exists; choose another revision for later work.'
    adopted=read(ROOT/'runtime-overrides-v3/manifest.json');runtime=read(ROOT/'records/runtime-art-manifest-v3.json')
    engine=PROJECT/'unity-project-v1/IntegrationReports/v3-reference-refresh'
    report=read(engine/'playmode-review.json');bound=read(engine/'bound-evidence.json')
    assert len(adopted['assets'])==115 and len(runtime['assets'])==242 and len(runtime['screens'])==131
    assert report['passed'] and report['checkedAssetCount']==115 and bound['passed']
    assert report['manifestSha256']==sha(ROOT/'runtime-overrides-v3/manifest.json')
    browser=read(ROOT/'records/review-stage/browser-validation.json');assert browser['passed']
    OUT.mkdir(parents=True,exist_ok=True)
    files={}
    def add(file,name=None):
        assert file.is_file()
        relative=name or file.relative_to(ROOT).as_posix()
        assert '..' not in Path(relative).parts and not Path(relative).is_absolute()
        files['yifu_zhen_wanyao_art/'+relative]=file
    for directory in ['runtime-overrides-v3','runtime-overrides-v2','candidates/reference-refresh-all-20261128','candidates/reference-refresh-20261128']:
        for f in (ROOT/directory).rglob('*'):
            if f.is_file() and '__pycache__' not in f.parts and f.suffix not in ['.log','.pyc']:add(f)
    for name in ['records/runtime-art-manifest-v3.json','records/runtime-reference-coverage-v3.json',
                 'records/complete-art-manifest.json','records/reference-coverage-20261128.json',
                 'records/reference-coverage-20261128.md','records/review-stage/browser-validation.json',
                 'docs/REFERENCE_RUNTIME_V3_20261128.md','docs/REFERENCE_IMAGE_WORKFLOW.md',
                 'source/adopt_reference_refresh.py','source/build_review_catalog.py','source/qa_review_stage.cjs',
                 'source/package_reference_runtime_v3.py','source/verify_reference_runtime_v3_package.py',
                 'source/qa_reference_refresh_review.cjs']:
        add(ROOT/name)
    for name in ['index.html','catalog.js','catalog.css','catalog-view.js','review-player.js','review-player.css',
                 'playback.html','composite-playback.html','fx-playback.html']:
        add(ROOT/'previews'/name)
    for f in (ROOT/'previews/review-stage').glob('*.png'):add(f)
    for f in engine.rglob('*'):
        if f.is_file() and f.suffix in ['.json','.png']:
            add(f,'records/reference-runtime-v3/unity/'+f.relative_to(engine).as_posix())
    add(PROJECT/'unity-project-v1/IntegrationReports/playmode-review.json','records/reference-runtime-v3/unity/full-review13.json')
    for row in runtime['assets']:
        f=ROOT/row['file'];assert sha(f)==row['sha256']
    base=read(ROOT/'records/complete-delivery-package.json')
    status={'recordedAtUtc':datetime.now(timezone.utc).isoformat(),'runtimeIds':242,'referenceRefreshAdoptedIds':115,
            'originalUIDesignsPreserved':131,'retainedReferencedWalkFrames':44,
            'unityReferenceRefreshReviewPassed':True,'unityCheckedReplacementIds':115,
            'unitySixActualArtSceneCaptures':True,'browserRuntimeGalleryAndPlaybackPassed':True,
            'currentActualReferenceBackedRuntimeIds':166,'oldPreservedPerCallInputUnverifiedIds':74,'proceduralTextureIds':2,
            'wholeGameFinalAccepted':False,'realCombatGameplayVerified':False,'physicalInputDevicesVerified':False,
            'dependencies':[{'file':'yifu_zhen_wanyao_complete_art_20261029.zip',
                             'sha256':'0d3508919e88fa2eb56a8dab9be6f02b006df41f5955e3988e5f90d5e0d7d9a4',
                             'purpose':'127 retained runtime images,131 frozenUI and original source art. Extract both ZIPs into the same yifu_zhen_wanyao_art root.'}],
            'candidateStageV2RequiredForRestoration':False,'externalSharedReferencesRequiredAtRuntime':False,
            'sourceInputs':'Each adopted PNG lists actual absolute reference paths, purposes and hashes; external shared reference images are recorded, not republished as runtime assets.'}
    (OUT/'status.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');add(OUT/'status.json')
    entries=[{'name':name,'source':str(f),'size':f.stat().st_size,'sha256':sha(f)} for name,f in sorted(files.items())]
    manifest={'zip':str(ZIP),'entryCount':len(entries),'entries':entries,'selfManifestNotInZip':True,'wholeGameFinalAccepted':False}
    with zipfile.ZipFile(ZIP,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for name,f in sorted(files.items()):z.write(f,name)
    with zipfile.ZipFile(ZIP) as z:
        assert z.testzip() is None and set(z.namelist())=={e['name'] for e in entries}
        for e in entries:
            data=z.read(e['name']);assert len(data)==e['size'] and hashlib.sha256(data).hexdigest()==e['sha256']
    manifest.update(zipSha256=sha(ZIP),zipSize=ZIP.stat().st_size,allEntryHashesAndCrcVerified=True)
    (OUT/'package-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    ZIP.with_suffix('.zip.sha256').write_text(manifest['zipSha256']+'  '+ZIP.name+'\n',encoding='ascii',newline='\n')
    print(json.dumps({k:manifest[k] for k in ['zip','zipSha256','zipSize','entryCount','allEntryHashesAndCrcVerified']}))

if __name__=='__main__':main()
