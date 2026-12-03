"""Assemble approved pictures by byte copy; no art editing or new AI generation."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import argparse, copy, hashlib, json, re, shutil, zipfile
from PIL import Image

OUT=Path(__file__).resolve().parents[1]
ART=OUT.parent
PROJECT=ART.parent
ZIP=ART/'delivery/yifu_zhen_wanyao_complete_approved_pictures_v1_20261203.zip'
PREFIX='yifu_zhen_wanyao_art'
SELECTION=ART/'records/picture-art-selection-v4-20261130.json'


def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def write(p,d):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def safe_id(s):
    assert re.fullmatch(r'[A-Za-z0-9_-]+',s),s
    return s


def stage():
    if (OUT/'manifest.json').exists():raise FileExistsError('Assembly already exists; do not rewrite frozen output.')
    selected=read(SELECTION);runtime=read(ART/'records/runtime-art-manifest-v3.json')
    adopted=read(ART/'runtime-overrides-v3/manifest.json')
    assert selected['userVisualAccepted'] and selected['configuredPictureFinalAcceptedForUserPictureOnlyScope']
    assert selected['newPlayableRolesConfigured']==0 and not selected['missingRequiredConfiguredPictures']
    assert sha(ART/'runtime-overrides-v3/manifest.json')=='b0eef979b62594e9525b59bc4933a562469cc2d820ad95014c55a8ea8ef682f6'
    original_hashes={str(SELECTION):sha(SELECTION)}
    images=[];reference_rows=[];evidence_index={}
    def evidence(path,purpose):
        p=Path(path)
        if not p.is_file():return None
        assert p.resolve().is_relative_to(PROJECT.resolve()),'Do not publish another project file: '+str(p)
        digest=sha(p);dest=OUT/'evidence'/(digest+p.suffix.lower())
        if not dest.exists():dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
        assert sha(dest)==digest
        entry={'file':dest.relative_to(OUT).as_posix(),'sha256':digest,'purpose':purpose,'originalFile':str(p.resolve())}
        evidence_index.setdefault(entry['file'],entry)
        original_hashes[str(p)]=digest
        return entry
    selected_evidence=evidence(SELECTION,'用户已确认的v4正式图片选择；本包逐图按其SHA装配')
    adoption_evidence=evidence(ART/'records/visual-adoption-20261130.json','用户明确确认采用131春节UI和30人90张图库图片')
    history=read(ART/'records/reference-evidence-recheck-20261129/audit.json')
    history_by_id={r['id']:r for r in history['assets']}
    history_evidence=evidence(ART/'records/reference-evidence-recheck-20261129/audit.json','旧运行242图参考证据审计；统计是当时范围，不能套到本包新版35项覆盖')
    runtime_evidence=evidence(ART/'records/runtime-art-manifest-v3.json','沿用运行ID、尺寸、Pivot、动作及特效规格；不改写已绑定Unity的旧清单')
    approved_native={r['id']:r for r in adopted['assets']}
    runtime_metadata={r['id']:r for r in runtime['assets']}
    overrides={r['id']:r for r in selected['runtimePictureOverrides']}
    component_manifest_path=ART/'spring-ui-v1-20261130/components/components-manifest.json'
    component_manifest=read(component_manifest_path)
    components={r['id']:r for r in component_manifest['assets']}
    backgrounds=read(ART/'candidates/spring-ui-v1-20261130/backgrounds/assets.json')['assets']
    by_background_sha={r['sha256']:r for r in backgrounds}

    def make_image(source,id,file,category,kind,name,metadata,evidence_rows,native_refs=None,recorded_status=None):
        p=Path(source['file']);assert p.is_file() and sha(p)==source['sha256'],str(p)
        assert p.resolve().is_relative_to(ART.resolve())
        dest=OUT/file;assert dest.resolve().is_relative_to(OUT.resolve())
        dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
        assert sha(dest)==source['sha256']
        with Image.open(dest) as im:im.load();width,height=im.size;mode=im.mode
        assert dest.suffix=='.png' and mode in ['RGB','RGBA','L','LA']
        original_hashes[str(p)]=source['sha256']
        ref_file='references/'+category+'/'+safe_id(id)+'.json'
        refs={'outputFile':file,'outputSha256':source['sha256'],'operation':'Byte-identical copy of user-approved pixels; no crop, resize, recolor or AI edit.',
              'actualNewAICalls':0,'sourceFile':str(p.resolve()),'sourceSha256':source['sha256'],
              'actualTechnicalInputs':[{'file':str(p.resolve()),'sha256':source['sha256'],'purpose':'本交付图片的唯一像素输入；按字节复制已采用成图'}],
              'recordedNativeReferences':native_refs or [],'nativeReferenceEvidenceStatus':recorded_status or 'See unchanged source evidence; no retroactive input assertion.',
              'localEvidenceFiles':[e for e in evidence_rows if e],'sourceMetadata':metadata,
              'userVisualAdopted':True,'approvalEvidenceFile':adoption_evidence['file'],
              'referenceMeaning':'Native references are inherited historical generation/edit inputs, not fresh calls for this copy. Absolute historical paths are provenance text, not package runtime dependencies.'}
        write(OUT/ref_file,refs)
        row={'id':id,'file':file,'sha256':source['sha256'],'width':width,'height':height,'mode':mode,'category':category,'kind':kind,'name':name,
             'referenceFile':ref_file,'referenceSha256':sha(OUT/ref_file),'userVisualAccepted':True,'sourceFile':str(p.resolve())}
        if category=='runtime':
            row['pivot']=metadata.get('pivot',[0.5,0.5]);row['borderLeftBottomRightTop']=metadata.get('borderLeftBottomRightTop',[0,0,0,0])
        images.append(row);reference_rows.append({'id':id,'file':file,'referenceFile':ref_file,'referenceSha256':row['referenceSha256']})
        return row

    for chosen in selected['runtimePictureSelection']:
        id=chosen['id'];old=runtime_metadata[id];meta=copy.deepcopy(old);refs=[];facts=[];native=[];status=None
        if id in overrides:
            change=overrides[id];meta.update(currentApprovedPictureSelection=change,oldMetadataIsHistorical=True)
            if change['logicalSource'] in components:
                item=components[change['logicalSource']]
                facts=[evidence(component_manifest_path,'本轮春节控件的实际技术输入与母图来源')]
                native=item.get('actualNativeAIReferenceImages') or component_manifest['actualDecorationNativeReferenceImages']
                meta['springComponent']=item
                meta['effectiveRenderBorderOrder']='left,top,right,bottom (recommended source border); old layout border separately retained'
                if item.get('recommendedRenderBorder'):meta['recommendedRenderBorder']=item['recommendedRenderBorder']
                status='Current referenced Spring component; source base ancestry remains separately recorded.'
                if item.get('nativeGenerationRecord'):facts.append(evidence(item['nativeGenerationRecord'],'实际附图按钮母图调用记录'))
                else:facts.append(evidence(component_manifest['actualSpringDecorationNativeGeneration'],'实际附图春节饰件母图调用记录'))
            else:
                item=by_background_sha[chosen['sha256']];meta['springBackground']=item
                native=item['actualReferenceImages'];facts=[evidence(item['generationRecord'],'实际附图春节庭院母图调用记录')]
                status='Current referenced Spring courtyard edit; actual input image identity recorded.'
        elif id in approved_native:
            item=approved_native[id];meta['adoptedNativeReplacement']=item
            native=item.get('actualReferenceImagesForNativeCandidate') or item.get('actualReferenceImages') or []
            facts=[evidence(item['nativeGenerationRecord'],'用户已采用v3实际附图母图及技术归一来源')]
            status='Selected approved referenced v3 replacement; not a new generation.'
        else:
            old_evidence=history_by_id.get(id)
            if old_evidence:
                meta['historicalInputEvidence']=old_evidence;native=old_evidence.get('recordedReferenceIdentities',[])
                status=old_evidence['status']
                for row in old_evidence.get('generationEvidence',[]):
                    if row.get('exists'):facts.append(evidence(row['path'],'历史原调用证据原样保存，不补记参考'))
            for key in ['sourceFile','source']:
                if not old.get(key):continue
                native_path=Path(old[key]);native_path=native_path if native_path.is_absolute() else ART/native_path
                for candidate in [native_path.with_suffix(native_path.suffix+'.generation.json'),native_path.with_suffix('.generation.json')]:
                    if candidate.is_file():
                        record=read(candidate);facts.append(evidence(candidate,'已验素材的原始生成记录，字段原样保留'))
                        if not native:native=record.get('references') or record.get('actualReferenceImages') or []
                        meta.setdefault('sourceCallRecord',record)
                        if not status:status='Existing accepted art with unchanged native generation record; see actual arguments, not configured targets.'
                        break
        item=make_image(chosen,id,'images/runtime/'+safe_id(id)+'.png','runtime',old.get('kind','branding'),old.get('name',id),meta,
                        [selected_evidence,runtime_evidence]+facts,native,status)
        if id in overrides and meta.get('recommendedRenderBorder'):item['recommendedRenderBorder']=meta['recommendedRenderBorder']
    by_runtime_id={r['id']:r for r in images}
    old_file_to_id={r['file']:r['id'] for r in runtime['assets']}
    clips=[]
    for clip in runtime['clips']:
        frames=[]
        for f in clip['frames']:
            id=old_file_to_id[f['file']];out=by_runtime_id[id]
            assert out['sha256']==f['sha256']
            frames.append({'id':id,'file':out['file'],'sha256':out['sha256'],'durationMs':f['durationMs']})
        assert len(frames)==4
        clips.append({'id':clip['id'],'actor':clip['actor'],'name':clip['name'],'action':clip['action'],'animationKind':clip.get('animationKind','walk'),
                      'loop':clip['loop'],'durationMs':clip['durationMs'],'frames':frames,'pivot':clip['pivot'],
                      'baseFacing':'as-approved-reference','mirrorSupported':True,'existingFourKeyPoseLoop':True,'notNewlyGeneratedAnimation':True})
    assert len(clips)==11 and sum(len(c['frames']) for c in clips)==44
    write(OUT/'animations.json',{'clips':clips,'frameFilesAlreadyIncludedInRuntime242':True,'newPlayableCharactersConfigured':0,
                               'importNote':'Use original shared pivot and frame timing. Mirror for opposite lateral direction; this does not create new hand-painted facings.'})

    for chosen in selected['ui']:
        id='ui__'+chosen['group']+'__'+chosen['orientation']+'__'+chosen['screen']
        old_refs=Path(chosen['referenceFile']);assert sha(old_refs)==chosen['referenceSha256']
        layout=Path(chosen['file']).with_suffix('.layout.json');layout_data=read(layout)
        fact=evidence(old_refs,'该春节界面的逐图实际输入、母图参考、拼图原图及历史证据状态')
        layout_fact=evidence(layout,'界面原始文字、状态、尺寸、绘制次序和实际ink保护检查')
        file='images/ui/'+chosen['group']+'/'+chosen['orientation']+'/'+chosen['screen']+'.png'
        row=make_image(chosen,id,file,'ui',chosen['orientation'],layout_data.get('title',chosen['screen']),
                       {'screen':chosen['screen'],'group':chosen['group'],'state':layout_data.get('state'),'canvas':layout_data['canvas'],
                        'layoutEvidenceFile':layout_fact['file'],'originalUiReferenceEvidenceFile':fact['file']},
                       [selected_evidence,fact,layout_fact],[], 'Deterministic UI composition; exact real image dependencies and inherited native references in local evidence.')
        row['screen']=chosen['screen'];row['state']=layout_data.get('state');row['group']=chosen['group']

    cast_root=ART/'candidates/classic-main-cast-30-v1-20261130'
    full=read(cast_root/'main-cast-manifest.json');portraits=read(cast_root/'portraits-v1/manifest.json');cards=read(cast_root/'cards-v1/manifest.json')
    lookup={'fullbody':{r['id']:r for r in full['assets']},'portrait':{r['id']:r for r in portraits['assets']},'gallery-card':{r['id']:r for r in cards['assets']}}
    manifests={'fullbody':cast_root/'main-cast-manifest.json','portrait':cast_root/'portraits-v1/manifest.json','gallery-card':cast_root/'cards-v1/manifest.json'}
    for person in selected['literaryCharacterLibrary']:
        for chosen in person['outputs']:
            kind=chosen['kind'];meta=lookup[kind][person['id']]
            native=meta.get('actualReferenceImages') or meta.get('inheritedActualLastAICallReferenceImages') or meta.get('springDecorationMotherActualReferences') or []
            facts=[evidence(manifests[kind],'该人物图片的技术来源与真实母图引用链；制作期待采用字段为历史快照')]
            gen=meta.get('generationRecord') or meta.get('ancestralGenerationRecord')
            if gen:facts.append(evidence(gen,'人物实际附参考母图／修复调用原记录'))
            row=make_image(chosen,'library__'+person['id']+'__'+kind,'images/library/'+safe_id(person['id'])+'/'+kind+'.png','library',kind,
                           person['name']+' · '+person['novel'],meta,[selected_evidence]+facts,native,
                           'User-adopted literary-character picture library; inherited native inputs are not new AI calls for technical portraits/cards.')
            row.update(characterId=person['id'],novel=person['novel'])

    fonts=[]
    for family,folder,fontfile in [('马善政','ma-shan-zheng','MaShanZheng-Regular.ttf'),('Noto Sans CJK SC','noto-cjk-sc','NotoSansCJKsc-Regular.otf')]:
        entry={'family':family}
        for key,name in [('file',fontfile),('licenseFile','OFL.txt'),('noticeFile','NOTICE-FONT-METADATA.txt')]:
            source=ART/'assets/fonts'/folder/name;dest=OUT/'fonts'/folder/name
            dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,dest);assert sha(source)==sha(dest)
            entry[key]=dest.relative_to(OUT).as_posix();entry['sha256' if key=='file' else key.replace('File','Sha256')]=sha(dest)
        fonts.append(entry)
    assert len(fonts)==2
    for record,purpose in [('records/picture-delivery-acceptance-20261129.json','原配置图片完整性记录'),
                           ('records/spring-ui-approved-browser-qa-20261130.json','已采用后的两层恢复与221图片离线验收'),
                           ('spring-ui-v1-20261130/render-report-spring.json','131春节UI技术验收'),
                           ('records/spring-ui-audit-20261130/actors-applicability.json','实际角色动作适用范围；旧头像0为制作前快照'),
                           ('records/walk-playback-review.json','11组44关键帧的实际动作美术审片'),
                           ('records/complete-art-manifest.json','固定游戏需求及原全量242/131基线')]:
        evidence(ART/record,purpose)
    counts=dict(Counter(r['category'] for r in images));assert counts=={'runtime':242,'ui':131,'library':90}
    counts.update(totalImages=463,actors=11,locomotionFrames=44,literaryCharacters=30,fontFamilies=2)
    manifest={'schemaVersion':1,'assembledAtUtc':datetime.now(timezone.utc).isoformat(),'title':'一符镇万妖','status':'approved-picture-final',
              'counts':counts,'images':images,'fonts':fonts,'animationsFile':'animations.json','allImagePixelsByteIdenticalToApprovedSelection':True,
              'actualNewAICalls':0,'userVisualAccepted':True,'approvalEvidenceFile':adoption_evidence['file'],'selectionEvidenceFile':selected_evidence['file'],
              'pictureScopeFinalAccepted':True,'wholeGameSoftwareReleaseAccepted':False,'newPlayableCharactersConfigured':0,
              'historicalInputEvidenceCaveat':'The prior runtime242 audit was188 explicit /8 conversation-only /41 unverified /5 procedural. Those are historical audit counts, not recomputed counts for the35 current Spring overrides. No historical input fact is rewritten.',
              'nativeInputImagesRequiredForUsingThisPicturePackage':False,'windowsFontsIncluded':False,'localEvidenceIndexFile':'evidence-index.json'}
    write(OUT/'manifest.json',manifest)
    write(OUT/'evidence-index.json',{'records':sorted(evidence_index.values(),key=lambda r:r['file']),'historicalAbsolutePathsAreMetadataNotRuntimeDependencies':True})
    write(OUT/'input-references.json',{'actualNewAICalls':0,'images':reference_rows,'evidenceIndexFile':'evidence-index.json',
             'scope':'每张成图的实际技术像素输入、继承母图参考、用途、SHA及历史证据原样保留；引用的外部绝对路径为历史事实，不是运行依赖。'})
    (OUT/'gallery-data.js').write_text('window.ART_DELIVERY='+json.dumps({'title':manifest['title'],'images':images,'clips':clips,'fonts':fonts},ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8',newline='\n')
    (OUT/'README.md').write_text('''# 一符镇万妖 · 已采用的整款图片终版

解压后直接打开 index.html，不用恢复旧完整包或叠加补丁。所有图片保持已验收成图原始字节，本次只整理交付目录，没有新生图或重绘。

- images/runtime：242个正式图片ID，含场景、控件、图标、特效、11角色44帧及7张Logo/徽记。
- images/ui：131张道家Q版春节界面，横65、竖66；采用原已确认状态和布局。
- images/library：三国、水浒、西游各10人，共30原画、30头像、30图鉴卡面，已正式采用为人物图片库。
- animations.json：原11组四关键帧行走／浮游循环，帧序、时长与Pivot齐；反侧使用镜像，未声称新绘八方向或30套战斗动作。
- fonts：马善政与Noto CJK SC，两款字体各附OFL与说明；未分发Windows字体。

## 采用与使用范围

用户已明确“只要做完图”，并确认采用本批131张春节UI及30人物原画／头像／卡面。该采用按成图SHA生效，receipt原样复制于evidence；manifest的463个逻辑图片条目均可直接使用。图库展示可按类别搜索、查看透明底与原11组动作。新增30人未配置成30个可玩角色，不能把静态图库当作30套战斗动画。游戏软件、完整玩法和设备发布验收不在图片交付结论内。

## 参考图

input-references.json按每张成图链接本包references记录：列实际技术输入的绝对路径、用途、SHA，继承的真实AI母图引用与本包内证据。外部绝对路径是原始来源事实，不是使用图片所需依赖；本包图片、字体、动作及图库使用的链接均为可迁移相对路径。

旧运行242图的历史审计为188项明确参数／回执、8项会话说明但绝对身份未全证、41项母图调用未证、5项程序资源。当前35项春节覆盖有独立来源链，不能套用旧比例冒称本包全历史调用都已附图。原制作期manifest中的待采用字段保留为历史快照，最新采用以manifest列的receipt和准确SHA为准。

## 引擎使用

manifest保留ID、原Pivot和border；新春节按钮的recommendedRenderBorder另列，实际窄按钮适配及界面绘制证据在逐图记录，不把新35项图片复制当作已做新一轮Unity接入。这里交付的是已验图片和规格。不要再次缩放成图并称增加了原生细节。无需重新渲染、安装字体或访问其它项目即可查看和使用PNG。
''',encoding='utf-8',newline='\n')
    unchanged=all(Path(p).is_file() and sha(Path(p))==digest for p,digest in original_hashes.items())
    assert unchanged
    write(OUT/'assembly-check.json',{'checkedAtUtc':datetime.now(timezone.utc).isoformat(),'approvedSourceFilesUnchanged':unchanged,
           'approvedSelectionSha256':sha(SELECTION),'imagesCopied':len(images),'logicalPictureIds':463,'originalSelectedUniqueSourcePaths':len({r['sourceFile'] for r in images}),
           'actualNewAICalls':0,'imageEditingPerformed':False,'runtimeOverridesV3Unchanged':True,'sourceFilesProtected':original_hashes})
    print(json.dumps({'assembled':len(images),'counts':counts,'fontFamilies':2,'clips':11,'originalSourceFilesUnchanged':unchanged,'evidenceRecords':len(evidence_index)}))


def package():
    assert not ZIP.exists(),'Frozen final ZIP exists; do not overwrite.'
    manifest=read(OUT/'manifest.json');assert manifest['userVisualAccepted'] and len(manifest['images'])==463
    for item in manifest['images']:assert sha(OUT/item['file'])==item['sha256'] and sha(OUT/item['referenceFile'])==item['referenceSha256']
    required=['index.html','gallery.js','gallery.css','gallery-data.js','README.md','manifest.json','animations.json','input-references.json','evidence-index.json','assembly-check.json']
    for name in required:assert (OUT/name).is_file(),name
    files=[]
    for p in OUT.rglob('*'):
        if p.is_file() and not p.is_symlink() and 'qa' not in p.relative_to(OUT).parts and '__pycache__' not in p.parts and p.suffix!='.pyc':files.append(p)
    files=sorted(files);payload=[];package_inputs=[]
    for p in files:
        assert p.resolve().is_relative_to(OUT.resolve())
        relative=p.relative_to(OUT).as_posix();assert '..' not in Path(relative).parts and not Path(relative).is_absolute()
        package_inputs.append((p,PREFIX+'/'+relative))
    ZIP.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(ZIP,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p,name in package_inputs:
            data=p.read_bytes();digest=hashlib.sha256(data).hexdigest()
            z.writestr(name,data)
            payload.append({'file':name,'sha256':digest,'bytes':len(data)})
    for p,name in package_inputs:
        expected=next(r['sha256'] for r in payload if r['file']==name)
        assert sha(p)==expected,'Package input changed during assembly: '+str(p)
    with zipfile.ZipFile(ZIP) as z:
        assert z.testzip() is None and len(z.infolist())==len(payload)
        for row in payload:assert hashlib.sha256(z.read(row['file'])).hexdigest()==row['sha256']
    digest=sha(ZIP);ZIP.with_suffix('.zip.sha256').write_text(digest+'  '+ZIP.name+'\n',encoding='ascii')
    write(ART/'records/unified-final-package-20261203.json',{'createdAtUtc':datetime.now(timezone.utc).isoformat(),'file':str(ZIP),'sha256':digest,
          'bytes':ZIP.stat().st_size,'archiveRoot':PREFIX,'entryCount':len(payload),'payload':payload,'sourceManifestSha256':sha(OUT/'manifest.json'),
          'counts':manifest['counts'],'userVisualAccepted':True,'allImagePixelsByteIdenticalToApprovedSelection':True,'actualNewAICalls':0,
          'allPayloadHashesVerified':True,'crcPassed':True,'restorePreviousArchivesRequired':False})
    print(json.dumps({'file':str(ZIP),'bytes':ZIP.stat().st_size,'sha256':digest,'entries':len(payload)}))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--stage',action='store_true');p.add_argument('--package',action='store_true');args=p.parse_args()
    if args.stage:stage()
    if args.package:package()
