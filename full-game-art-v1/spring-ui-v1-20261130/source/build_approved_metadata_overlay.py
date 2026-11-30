"""Keep approved pixels immutable; publish the user's adoption as a tiny overlay."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,zipfile

V=Path(__file__).resolve().parents[1]
A=V.parent
C=A/'candidates/classic-main-cast-30-v1-20261130'


def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def main():
    adoption=read(A/'records/visual-adoption-20261130.json')
    assert adoption['status']=='explicit-user-visual-adoption-recorded'
    selection=read(A/'records/picture-art-selection-v4-20261130.json')
    assert selection['userVisualAccepted'] and len(selection['ui'])==131 and len(selection['literaryCharacterLibrary'])==30
    files=[A/'records/visual-adoption-20261130.json',A/'records/picture-art-selection-v4-20261130.json',A/'records/art-picture-status-20261130.json',
           A/'docs/ART_PICTURE_STATUS_20261130.md',V/'index.html',V/'README.md',C/'index.html',C/'preview.css',C/'README.md',C/'cards-v1/index.html',
           V/'source/record_visual_adoption.py',V/'source/restore_approved_delivery.ps1',Path(__file__).resolve()]
    for p in files:assert p.is_file() and p.resolve().is_relative_to(A.resolve()) and not p.is_symlink()
    files=sorted(files);payload=[{'file':p.relative_to(A).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size} for p in files]
    archive=A/'delivery/yifu_zhen_wanyao_spring_ui_adopted_metadata_20261130.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in files:z.write(p,p.relative_to(A).as_posix())
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None and len(z.infolist())==len(files)
        for r in payload:assert hashlib.sha256(z.read(r['file'])).hexdigest()==r['sha256']
    digest=sha(archive)
    archive.with_suffix('.zip.sha256').write_text(digest+'  '+archive.name+'\n',encoding='ascii')
    record={'createdAtUtc':datetime.now(timezone.utc).isoformat(),'status':'user-adopted-metadata-overlay','file':str(archive),'sha256':digest,
            'bytes':archive.stat().st_size,'entryCount':len(files),'payload':payload,'crcPassed':True,'allEntryHashesVerified':True,
            'pictureArchiveUnchanged':adoption['approvedPictureArchive'],'newImagePixels':0,'newAICalls':0,
            'restoreOrder':['spring-ui-and-portraits-package-20261130.json','spring-ui-approved-metadata-package-20261130.json']}
    (A/'records/spring-ui-approved-metadata-package-20261130.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'metadataEntries':len(files),'bytes':archive.stat().st_size,'sha256':digest,'pixelArchiveUnchanged':True}))


if __name__=='__main__':main()
