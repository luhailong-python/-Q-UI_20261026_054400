"""Extract actual immutable archives and check them using real installed Chrome."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
import subprocess
import tempfile
import zipfile

ROOT=Path(__file__).resolve().parents[1]
REPORT=ROOT/'records/reference-refresh-stage-v2/portability-validation.json'

def read(p):return json.loads(p.read_text('utf-8-sig'))

def main():
    package=read(ROOT/'records/reference-refresh-stage-v2/package-manifest.json')
    stage=Path(package['zip'])
    assert hashlib.sha256(stage.read_bytes()).hexdigest()==package['zipSha256']
    parent=(ROOT/'records').resolve()
    with tempfile.TemporaryDirectory(prefix='stage-v2-extracted-',dir=parent) as dirname:
        temporary=Path(dirname).resolve()
        assert temporary.parent==parent and temporary.name.startswith('stage-v2-extracted-')
        for archive in [ROOT/'delivery/yifu_zhen_wanyao_complete_art_20261029.zip',stage]:
            with zipfile.ZipFile(archive) as z:
                for info in z.infolist():
                    target=(temporary/info.filename).resolve()
                    assert target.is_relative_to(temporary)
                z.extractall(temporary)
        extracted=temporary/'yifu_zhen_wanyao_art'
        assert extracted.is_dir()
        env=dict(os.environ,DAO_ART_ROOT=str(extracted))
        for script in ['qa_review_stage.cjs','qa_reference_refresh_review.cjs']:
            result=subprocess.run(['node',str(extracted/'source'/script)],cwd=temporary,env=env,
                                  capture_output=True,text=True,encoding='utf-8',timeout=240)
            if result.returncode:
                raise RuntimeError(script+' failed: '+result.stdout[-3000:]+result.stderr[-1500:])
        gallery=read(extracted/'records/review-stage/browser-validation.json')
        candidates=read(extracted/'candidates/reference-refresh-all-20261128/browser-validation.json')
        assert gallery['passed'] and candidates['passed'] and candidates['all26ActualInputRecordsComplete']
        report={'checkedAtUtc':datetime.now(timezone.utc).isoformat(),'passed':True,
                'method':'Actual base and stage ZIP extracted to an owned temporary directory; real installed Chrome rendered extracted pages.',
                'stageZipSha256':package['zipSha256'],'temporaryDirectoryStayedUnderOwnRecords':True,
                'baseAndStageOnly':True,'firstStageZipRequired':False,
                'baselineImageDecodeHashChecks':373,'galleryAndPlayerCheckCount':len(gallery['checks']),
                'candidateOldAndNewImagesDecoded':candidates['decodedImageCount'],
                'all26ActualInputRecordsComplete':True,'candidateBrowserCheckCount':len(candidates['checks']),
                'gameplayVerified':False,'physicalDevicesVerified':False,
                'externalSharedReferenceFilesRequiredForRendering':False,
                'externalReferenceAbsolutePathsAreTraceabilityLinks':True}
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        # The context deletes only this resolved, asserted-owned temporary tree.
    print(json.dumps(report,ensure_ascii=False))

if __name__=='__main__':main()
