"""Record the user's explicit batch visual adoption without rewriting source evidence."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib

V=Path(__file__).resolve().parents[1]
A=V.parent
C=A/'candidates/classic-main-cast-30-v1-20261130'


def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def write(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def evidence(p):return {'file':str(p),'sha256':sha(p)}


def main():
    receipt={'source':'Direct user reply to asynchronous visual-adoption question',
             'questionItemId':'["request_user_input_async","call_2ac0b35f13204ce6bd9e7ec644fe2cbf",0]',
             'questionScope':'131张春节UI和30名人物的原画、头像、图鉴卡面是否采用这批视觉',
             'answer':'确认采用这批视觉（推荐）','clientDate':'2026-11-30','clientTimezone':'America/New_York',
             'granularity':'batch visual-direction and picture adoption; not a claim that the user read every pixel',
             'newGameplayRolesOrSkillsSpecifiedByThisReply':False}
    now=datetime.now(timezone.utc).isoformat();technical=read(V/'technical-manifest.json')
    report=read(V/'render-report-spring.json');assert report['passed'] and len(report['outputs'])==131
    ui=[]
    for row in report['outputs']:
        p=Path(row['file']);assert sha(p)==row['sha256']
        ui.append({'screen':row['screen'],'group':row['group'],'orientation':row['orientation'],'file':str(p),'sha256':row['sha256'],
                   'referenceFile':str(p.with_suffix('.references.json')),'referenceSha256':sha(p.with_suffix('.references.json')),'userVisualAdopted':True})
    full=read(C/'main-cast-manifest.json');portraits=read(C/'portraits-v1/manifest.json');cards=read(C/'cards-v1/manifest.json')
    by_portrait={r['id']:r for r in portraits['assets']};by_card={r['id']:r for r in cards['assets']};library=[]
    for row in full['assets']:
        outputs=[]
        for kind,r in [('fullbody',row),('portrait',by_portrait[row['id']]),('gallery-card',by_card[row['id']])]:
            assert sha(Path(r['file']))==r['sha256']
            outputs.append({'kind':kind,'file':r['file'],'sha256':r['sha256'],'userVisualAdopted':True})
        library.append({'id':row['id'],'name':row['name'],'novel':row['novel'],'purpose':'Approved full-body, portrait and gallery-card picture library; no new gameplay configuration implied.','outputs':outputs})
    assert len(library)==30 and len(ui)==131
    runtime=read(A/'records/runtime-art-manifest-v3.json');baseline=read(A/'records/complete-art-manifest.json')
    source_ids={}
    for row in baseline['assets']:
        if row.get('sourceFile'):
            try:logical=Path(row['sourceFile']).relative_to(A.parent).as_posix()
            except ValueError:continue
            source_ids.setdefault(logical,[]).append(row['id'])
    overrides=[]
    components=read(V/'components/components-manifest.json')['assets']
    for row in components:
        assert sha(Path(row['file']))==row['sha256']
        for asset_id in source_ids[row['id']]:
            overrides.append({'id':asset_id,'logicalSource':row['id'],'file':row['file'],'sha256':row['sha256'],'size':row['size'],
                              'source':'approved Spring UI component selection','componentManifest':str(V/'components/components-manifest.json'),
                              'recommendedRenderBorder':row.get('recommendedRenderBorder'),'originalBorderContract':row['borderContract'],
                              'unityVerifiedForThisNewSelection':False})
    backgrounds=read(A/'candidates/spring-ui-v1-20261130/backgrounds/assets.json')['assets']
    for row in backgrounds:
        for prefix in ['assets/backgrounds/','original-monsters-v1/assets/context/']:
            logical=prefix+'bg_courtyard_'+row['orientation']+'.png'
            for asset_id in source_ids[logical]:
                overrides.append({'id':asset_id,'logicalSource':logical,'file':row['file'],'sha256':row['sha256'],'source':'approved Spring courtyard','unityVerifiedForThisNewSelection':False})
    by_override={row['id']:row for row in overrides};assert len(overrides)==len(by_override)==35
    selected_runtime=[]
    for row in runtime['assets']:
        new=by_override.get(row['id'])
        selected_runtime.append({'id':row['id'],'file':new['file'] if new else str(A/row['file']),'sha256':new['sha256'] if new else row['sha256'],
                                 'sourceSelection':'approved-spring-overlay' if new else 'preserved-approved-v3'})
    assert len(selected_runtime)==242
    selection_path=A/'records/picture-art-selection-v4-20261130.json'
    selection={'schemaVersion':4,'recordedAtUtc':now,'status':'user-approved-picture-selection','userApprovalEvidence':receipt,
               'userVisualAccepted':True,'configuredPictureFinalAcceptedForUserPictureOnlyScope':True,'missingRequiredConfiguredPictures':[],
               'configuredRuntimeImages':242,'selectedUiPictures':131,'configuredPictureCount':373,'existingActorIdentities':11,'existingWalkHoverKeyFrames':44,
               'approvedAdditionalCharacterLibraryPictures':90,'newPlayableRolesConfigured':0,'newBattleAnimationSetsClaimed':False,
               'selectedRuntimeManifest':evidence(A/'records/runtime-art-manifest-v3.json'),'immutableRuntimeOverrides':evidence(A/'runtime-overrides-v3/manifest.json'),
               'selectedUiVersion':str(V),'ui':ui,'literaryCharacterLibrary':library,
               'runtimePictureSelection':selected_runtime,'runtimePictureOverrides':overrides,'runtimePictureOverrideCount':35,
               'productionEvidenceSnapshots':[evidence(V/'technical-manifest.json'),evidence(C/'main-cast-manifest.json'),evidence(C/'portraits-v1/manifest.json'),evidence(C/'cards-v1/manifest.json')],
               'adoptionRecord':str(A/'records/visual-adoption-20261130.json'),'wholeGameSoftwareReleaseAccepted':False,
               'historicalMotherInputEvidenceNotRewritten':True}
    assert selection['immutableRuntimeOverrides']['sha256']=='b0eef979b62594e9525b59bc4933a562469cc2d820ad95014c55a8ea8ef682f6'
    write(selection_path,selection)
    package=read(A/'records/spring-ui-and-portraits-package-20261130.json')
    adoption={'schemaVersion':1,'recordedAtUtc':now,'status':'explicit-user-visual-adoption-recorded','userApprovalEvidence':receipt,
              'adoptedUiPictures':131,'adoptedCharacterFullBodies':30,'adoptedCharacterPortraits':30,'adoptedCharacterGalleryCards':30,
              'currentSelection':evidence(selection_path),'approvedPictureArchive':{'file':package['file'],'sha256':package['sha256'],'bytes':package['bytes']},
              'imagePixelsChangedAfterApproval':False,'newAICallsAfterApproval':0,'sourceGenerationRecordsChanged':False,
              'olderPendingFlagsMeaning':'Historical production-time snapshots before this user reply; this adoption record applies by exact image SHA.',
              'picturesFinalAcceptedForCurrentConfiguredScope':True,'wholeGameSoftwareReleaseAccepted':False,'newPlayableRoleConfigurationImplied':False,
              'historicalReferenceCaveat':'Prior runtime242 audit retains188 explicit,8 conversation-only,41 unverified mother calls,5 procedural. This receipt does not retroactively prove old inputs.'}
    write(A/'records/visual-adoption-20261130.json',adoption)
    status_path=A/'records/art-picture-status-20261130.json';status=read(status_path)
    status.update(checkedAtUtc=now,pendingVisualAdoption=[],configuredPictureFinalAccepted=True,userVisualAdoption=evidence(A/'records/visual-adoption-20261130.json'),
                  latestApprovedPictureSelection=evidence(selection_path),pictureProductionCompleteDoesNotGrantUserVisualApproval=True,
                  userExplicitVisualApprovalNowRecorded=True,previouslyPendingFlagsAreProductionTimeSnapshots=True)
    status['springUi']['userVisualAccepted']=True;status['classicCharacters']['userVisualAccepted']=True
    status['classicCharacters']['scope']='30 user-adopted literary-character picture-library identities,10 per novel; fullbody/portrait/gallery-card outputs.'
    write(status_path,status)
    print(json.dumps({'uiAdopted':131,'characterPicturesAdopted':90,'currentConfiguredPictureScopeFinalAccepted':True,'sourceEvidenceUnchanged':True}))


if __name__=='__main__':main()
