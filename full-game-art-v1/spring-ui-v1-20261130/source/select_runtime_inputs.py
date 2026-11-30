"""Use already approved referenced v3 art in new UI instead of stale source PNGs."""
from pathlib import Path
import hashlib
import json
import shutil
from PIL import Image

VERSION=Path(__file__).resolve().parents[1]
ART=VERSION.parent


def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    with p.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def main():
    audit=read(ART/'records/spring-ui-audit-20261130/production-audit.json')
    runtime_manifest=ART/'runtime-overrides-v3/manifest.json'
    frozen_hash=sha(runtime_manifest)
    assert frozen_hash=='b0eef979b62594e9525b59bc4933a562469cc2d820ad95014c55a8ea8ef682f6'
    adopted=read(runtime_manifest)
    controls={r['id'] for r in read(VERSION/'components/components-manifest.json')['assets']}
    bysha={}
    for row in adopted['assets']:bysha.setdefault(row['baselineSha256'],[]).append(row)
    selected=[];overrides={}
    for old in audit['actualImageDependencies']+audit['extraStateReviewImageInputs']:
        logical=old['projectRelative']
        if logical in controls or old['sha256'] not in bysha:continue
        matches=bysha[old['sha256']]
        assert len({r['sha256'] for r in matches})==1, 'Ambiguous old shared image '+logical
        row=matches[0];src=ART/row['file'];assert sha(src)==row['sha256']
        old_snapshot=VERSION/'source-inputs'/logical
        if not old_snapshot.is_file():
            old_snapshot=ART/'assets/final'/row['baselineFile'].split('assets/final/',1)[-1]
        with Image.open(src) as newim,Image.open(old_snapshot) as oldim:
            newim.load();oldim.load();assert newim.size==oldim.size,(logical,newim.size,oldim.size)
            size=list(newim.size);mode=newim.mode
        dest=VERSION/'selected-runtime-inputs'/logical
        dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dest);assert sha(dest)==row['sha256']
        refs=row.get('actualReferenceImagesForNativeCandidate') or row.get('actualReferenceImages')
        assert refs
        for ref in refs:assert Path(ref['file']).is_file() and sha(Path(ref['file']))==ref['sha256']
        generation=Path(row['nativeGenerationRecord']);assert sha(generation)==row['nativeGenerationRecordSha256']
        selected.append({'logicalProjectRelative':logical,'file':str(dest),'sha256':row['sha256'],'size':size,'mode':mode,
                         'sourceRuntimeFile':str(src),'adoptedRuntimeId':row['id'],'oldSha256':old['sha256'],
                         'operation':'Byte-identical selection of the already approved v3 runtime PNG; no new AI call or repaint.',
                         'nativeCandidate':row['nativeCandidate'],'nativeCandidateSha256':row['nativeCandidateSha256'],
                         'nativeGenerationRecord':str(generation),'nativeGenerationRecordSha256':row['nativeGenerationRecordSha256'],
                         'actualReferenceImages':refs,'userApprovalEvidence':adopted['userApprovalEvidence']})
        overrides[logical]=str(dest)
    assert len(selected)==15
    data={'scope':'春节新UI同步15个已采用的v3人物/道具/技能输入；原冻结UI不动。','count':15,'newAICalls':0,
          'sourceRuntimeManifest':str(runtime_manifest),'sourceRuntimeManifestSha256':frozen_hash,'assetOverrides':overrides,'assets':selected}
    out=VERSION/'runtime-input-overrides.json';out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    assert sha(runtime_manifest)==frozen_hash
    print(json.dumps({'selectedApprovedRuntimeInputs':len(selected),'sameDimensions':True,'runtimeManifestUnchanged':True}))


if __name__=='__main__':main()
