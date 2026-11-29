"""Copy adopted art exactly and emit Unity6 import/animation contracts."""
from pathlib import Path
from datetime import datetime,timezone
from PIL import Image
import json,hashlib,shutil,os,math
from collections import Counter
R=Path(__file__).resolve().parents[1];ART=R.parent/'full-game-art-v1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
def confined_file(relative, allowed):
    value=Path(relative)
    if value.is_absolute() or '..' in value.parts:raise ValueError('Absolute/traversal source path '+str(relative))
    path=(ART/value).resolve()
    if not any(path.is_relative_to(base.resolve()) for base in allowed):raise ValueError('Source outside authorized overlay '+str(relative))
    if not path.is_file():raise ValueError('Missing source '+str(path))
    return path

def selected_art_sources():
    source=json.loads((ART/'records/complete-art-manifest.json').read_text(encoding='utf-8'))
    originals={a['id']:a for a in source['assets']}
    if len(originals)!=242 or len(source['assets'])!=242:raise ValueError('Frozen baseline must contain242unique IDs')
    selected={key:(a,'baseline',ART/a['file']) for key,a in originals.items()}
    layer_records=[]
    v2={}
    # Always validate every frozen source even when a newer layer supersedes it.
    for key,a in originals.items():
        if sha(ART/a['file'])!=a['sha256']:raise ValueError('Frozen baseline changed '+key)
    for layer,expected_count in [('v2',1),('v3',115)]:
        manifest=ART/f'runtime-overrides-{layer}/manifest.json'
        if not manifest.exists():continue
        data=json.loads(manifest.read_text(encoding='utf-8'))
        if data.get('schemaVersion')!=1 or not isinstance(data.get('assets'),list):raise ValueError('Invalid overlay schema '+layer)
        rows=data['assets'];ids=[a['id'] for a in rows]
        if len(rows)!=expected_count or len(set(ids))!=expected_count:raise ValueError(f'{layer} requires{expected_count}unique entries')
        for a in rows:
            key=a['id']
            if key not in originals:raise ValueError('Unknown override ID '+key)
            base=originals[key]
            if a.get('userAdoptionApproved') is not True:raise ValueError('Unapproved override '+key)
            if a.get('baselineFile')!=base['file'] or a.get('baselineSha256')!=base['sha256']:raise ValueError('Baseline binding mismatch '+key)
            if a.get('size')!=base['size']:raise ValueError('Changed canvas contract '+key)
            pivot=a.get('pivot');border=a.get('borderLeftBottomRightTop')
            if not isinstance(pivot,list) or len(pivot)!=2 or any(not isinstance(x,(int,float)) or not math.isfinite(x) or not 0<=x<=1 for x in pivot):raise ValueError('Invalid pivot '+key)
            if pivot!=(base.get('pivot') or [.5,.5]):raise ValueError('Changed pivot contract '+key)
            if not isinstance(border,list) or len(border)!=4 or any(not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 for x in border):raise ValueError('Invalid border '+key)
            if border!=(base.get('borderLeftBottomRightTop') or [0,0,0,0]):raise ValueError('Changed border contract '+key)
            if border[0]+border[2]>a['size'][0] or border[1]+border[3]>a['size'][1]:raise ValueError('Border exceeds canvas '+key)
            if layer=='v3' and key=='combat__weapon_dagger' and key in v2 and a['file']==v2[key]['file']:
                if a['sha256']!=v2[key]['sha256']:raise ValueError('v3 dagger does not match approvedv2')
                allowed=[ART/'runtime-overrides-v2/assets']
            else:allowed=[ART/f'runtime-overrides-{layer}/assets']
            original=confined_file(a['file'],allowed)
            if sha(original)!=a['sha256']:raise ValueError('Override source hash mismatch '+key)
            with Image.open(original) as image:
                image.load()
                if list(image.size)!=a['size']:raise ValueError('Override dimensions mismatch '+key)
            selected[key]=(a,layer,original)
            if layer=='v2':v2[key]=a
        layer_records.append({'layer':layer,'file':str(manifest),'sha256':sha(manifest),'assetCount':len(rows)})
    return source,selected,layer_records

def main():
    source,selected_sources,layer_records=selected_art_sources()
    frames=json.loads((ART/'records/walk-exports.json').read_text(encoding='utf-8'))
    rows=[];proof=[];ids={};textures={'env_battle_ground_01','env_repeat_noise'}
    for a in source['assets']:
        baseline=ART/a['file'];key=a['id'];dest=R/'Assets/Resources/DaoArt'/f'{key}.png';dest.parent.mkdir(parents=True,exist_ok=True)
        if sha(baseline)!=a['sha256']:raise ValueError('Frozen baseline changed '+str(baseline))
        selected,layer,original=selected_sources[key]
        if sha(original)!=selected['sha256']:raise ValueError('Source changed '+str(original))
        if not dest.exists() or sha(dest)!=selected['sha256']:shutil.copyfile(original,dest)
        if sha(dest)!=selected['sha256']:raise ValueError('Copy mismatch')
        row={'id':key,'resource':'DaoArt/'+key,'kind':a.get('kind','branding'),'sourceSha256':selected['sha256'],'width':selected['size'][0],'height':selected['size'][1],'pivot':selected.get('pivot') or [.5,.5],'border':selected.get('borderLeftBottomRightTop') or [0,0,0,0],'textureOnly':key in textures,'baselineSha256':a['sha256'],'runtimeOverride':layer!='baseline','sourceFile':selected['file'],'sourceLayer':layer}
        rows.append(row);ids[key]=row
        proof.append({'id':key,'source':str(original),'file':dest.relative_to(R).as_posix(),'sha256':sha(dest),'bytes':dest.stat().st_size,'baselineSha256':a['sha256'],'runtimeOverride':layer!='baseline','sourceLayer':layer})
    actors=[]
    for clip in frames['clips']:
        actor=clip['actor']
        if actor.startswith('hero_'):static='original-base__'+actor
        elif actor in ['orig_mob05','orig_mob06']:static=actor+'_runtime'
        else:static='original-base__'+actor+'_runtime_E'
        rec=next(a for a in source['assets'] if a['id']==static)
        with Image.open(selected_sources[static][2]) as im:
            b=im.getchannel('A').point(lambda x:255 if x>=16 else 0).getbbox();height=b[3]-b[1]
        names=[actor+f'_walk_{i:02d}' for i in range(4)]
        if any(k not in ids for k in names):raise ValueError('Missing frames '+actor)
        actors.append({'id':actor,'name':clip['name'],'staticArt':static,'frames':names,'seconds':[f['durationMs']/1000 for f in clip['frames']],'displayHeight':1.8 if actor.startswith('orig_boss') else 1.35 if actor.startswith('hero') else 1.05,'staticVisibleHeightPx':height,'floating':clip['animationKind']=='hover-walk'})
    write(R/'Assets/Resources/DaoArtCatalog.json',{'gameName':'一符镇万妖','assets':rows,'actors':actors,'runtimeOverrideLayers':layer_records,'sourceLayerCounts':dict(Counter(a['sourceLayer'] for a in rows))})
    fonts=json.loads((ART/'records/font-sources.json').read_text(encoding='utf-8'))
    for f in fonts['fontFiles']:
        dest=R/'Assets/Resources/DaoFonts'/Path(f['fontFile']).name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ART/f['fontFile'],dest)
        if sha(dest)!=f['fontSha256']:raise ValueError('Font mismatch')
        license_dest=R/'Assets/ThirdPartyNotices'/f['id']/'OFL.txt';license_dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ART/f['licenseFile'],license_dest)
    if not (R/'Packages/manifest.json').exists():
        write(R/'Packages/manifest.json',{'dependencies':{'com.unity.2d.sprite':'1.0.0','com.unity.ugui':'2.6.0','com.unity.modules.animation':'1.0.0','com.unity.modules.audio':'1.0.0','com.unity.modules.imageconversion':'1.0.0','com.unity.modules.imgui':'1.0.0','com.unity.modules.jsonserialize':'1.0.0','com.unity.modules.physics':'1.0.0','com.unity.modules.physics2d':'1.0.0','com.unity.modules.ui':'1.0.0'}})
    settings=R/'ProjectSettings';settings.mkdir(exist_ok=True)
    if not (settings/'ProjectVersion.txt').exists():
        (settings/'ProjectVersion.txt').write_text('m_EditorVersion: 6000.6.0f1\nm_EditorVersionWithRevision: 6000.6.0f1 (f7f8ed4d1e24)\n',encoding='utf-8')
    if not (settings/'ProjectSettings.asset').exists(): (settings/'ProjectSettings.asset').write_text('''%YAML 1.1
%TAG !u! tag:unity3d.com,2011:
--- !u!129 &1
PlayerSettings:
  m_ObjectHideFlags: 0
  serializedVersion: 28
  companyName: Independent
  productName: 一符镇万妖
  defaultScreenWidth: 1920
  defaultScreenHeight: 1080
  defaultIsNativeResolution: 0
  runInBackground: 1
  resizableWindow: 1
  fullscreenMode: 3
  activeInputHandler: 0
''',encoding='utf-8')
    # Stable script/data/folder GUIDs; Unity supplies importer payload on first real import.
    for p in sorted((R/'Assets').rglob('*')):
        if p.suffix=='.meta':continue
        meta=Path(str(p)+'.meta')
        if meta.exists():continue
        guid=hashlib.sha256(('yifu-art-integration-v1/'+p.relative_to(R).as_posix()).encode()).hexdigest()[:32]
        content='fileFormatVersion: 2\nguid: '+guid+'\n'
        if p.is_dir():content+='folderAsset: yes\nDefaultImporter:\n  externalObjects: {}\n'
        elif p.suffix=='.cs':content+='MonoImporter:\n  externalObjects: {}\n  serializedVersion: 2\n  defaultReferences: []\n  executionOrder: 0\n  icon: {instanceID: 0}\n  userData:\n  assetBundleName:\n  assetBundleVariant:\n'
        meta.write_text(content,encoding='utf-8')
    editor=Path(os.environ.get('UNITY_EDITOR_PATH','E:/u3d/6000.6.0f1/Editor/Unity.exe'))
    write(R/'IntegrationReports/disk-preparation.json',{'completedAtUtc':datetime.now(timezone.utc).isoformat(),'diskPreparationPassed':True,'sourcePNGCount':len(rows),'actorCount':len(actors),'walkFrameCount':sum(len(a['frames']) for a in actors),'fontCount':len(fonts['fontFiles']),'allCopiesByteIdenticalToSelectedSource':True,'allCopiesByteIdenticalToFrozenBaseline':all(a['sourceLayer']=='baseline' for a in rows),'approvedRuntimeOverrideCount':sum(a['sourceLayer']!='baseline' for a in rows),'sourceLayerCounts':dict(Counter(a['sourceLayer'] for a in rows)),'runtimeOverrideLayers':layer_records,'unityEditorDetected':editor.is_file(),'editorExecutableProbe':str(editor),'unityCompilationVerified':False,'unityImportVerified':False,'runtimePlaybackVerified':False,'scopeNote':'Disk preparation only. Prioritybaseline<v2<v3, each manifest/source hash and fixed import contract independently validated; real Editor evidence is separate.','expectedGeneratedAfterUnityRun':{'actorPrefabs':11,'animationClips':22,'animatorControllers':11,'reviewScenes':1},'copies':proof})
    print(json.dumps({'copiedPNGs':len(rows),'actorContracts':len(actors),'fontFiles':len(fonts['fontFiles']),'UnityActualValidation':'See separate real Editor and PlayMode reports'},ensure_ascii=False))
if __name__=='__main__':main()
