"""Bind each Spring PNG to its actual recoverable inputs and inherited AI evidence."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import hashlib,json,sys
from PIL import Image,ImageDraw,ImageFont
V=Path(__file__).resolve().parents[1];ART=V.parent
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def write(p,data):Path(p).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def main():
    report=read(V/'render-report-spring.json');index=read(V/'source-input-index.json');assert report['phase']==index['phase']=='spring' and len(report['outputs'])==131
    source_functions=[r for r in index['copyItems'] if r['category']=='legacy-python']
    components=index['themeComponentManifestSnapshot'];bylogical={r['id']:r for r in components['assets']}
    backgrounds={r['file']:r for r in read(ART/'candidates/spring-ui-v1-20261130/backgrounds/assets.json')['assets']}
    runtimes={r['logicalProjectRelative']:r for r in read(V/'runtime-input-overrides.json')['assets']} if (V/'runtime-input-overrides.json').is_file() else {}
    rows=[];issues=[]
    for output in report['outputs']:
        p=Path(output['file']);layout=read(p.with_suffix('.layout.json'));legacy=read(layout['legacyFrozenLayout']);assert sha(p)==output['sha256']
        with Image.open(p) as im:im.load();assert list(im.size)==output['size']==legacy['canvas']
        assert layout['state']==legacy['state'] and layout['texts']==legacy['texts']
        original_nodes=[(r['asset'],r['rectTopLeft'],r.get('renderMode','contain').lower()) for r in legacy['assets']]
        new_nodes=[(r['asset'],r['rectTopLeft'],r.get('renderMode','contain').lower()) for r in layout['assets'] if not r.get('springDefaultBackground')]
        # Functional source starts with solid color; the Spring background is an explicit extra underlay.
        if any(r.get('springDefaultBackground') for r in layout['assets']) and original_nodes and original_nodes[0][1]==[0,0,*legacy['canvas']]:
            new_nodes=[(r['asset'],r['rectTopLeft'],r.get('renderMode','contain').lower()) for r in layout['assets']]
        rects_preserved=original_nodes==new_nodes
        if not rects_preserved:issues.append('AssetRectOrModeChanged:'+str(p))
        inputs=[];seen=set();native_refs=[];refseen=set();generation_records=[]
        def addref(r,via):
            key=(r.get('file'),r.get('sha256'))
            if key in refseen:return
            assert Path(r['file']).is_file() and sha(r['file'])==r['sha256']
            included=[]
            for original in r.get('includedOriginalImages',[]):
                preserved=original.get('archivedByteIdenticalCopy') or original.get('file') or original.get('originalFileAtCompositeCreation')
                assert preserved and Path(preserved).is_file() and sha(preserved)==original['sha256']
                included.append(dict(original,recoverableVerifiedFile=preserved,recoverableSha256Verified=True))
            verified=dict(r,inheritedVia=via,directAICallForThisUIScreen=False,currentInputFileSha256Verified=True)
            if included:verified['includedOriginalImages']=included
            refseen.add(key);native_refs.append(verified)
        for dep in output['technicalImageInputs']:
            source=dep.get('recoveryFile') or dep.get('actualInputSourceFile') or dep['readFile'];digest=dep.get('recoverySha256') or dep.get('actualInputSourceSha256') or dep['readSha256'];key=(source,digest)
            if key in seen:continue
            seen.add(key);assert Path(source).is_file() and sha(source)==digest
            logical=dep.get('logicalProjectRelative');comp=bylogical.get(logical);runtime=runtimes.get(logical);bg=backgrounds.get(dep.get('actualInputSourceFile'))
            row={'file':source,'sha256':digest,'purpose':'该界面的实际像素输入；源函数按原绘制顺序读取。','logicalSource':logical,'actualReadFile':dep['readFile'],'actualReadSha256':dep['readSha256'],'actualInputSourceFile':dep.get('actualInputSourceFile'),'actualInputSourceSha256':dep.get('actualInputSourceSha256'),'recoveryFile':source,'recoverySha256':digest,'recoverySha256Verified':True,'inputType':dep.get('type'),'themeInput':dep.get('themeInput',False),'notASeparateAIGeneration':True}
            if comp:
                row.update(componentManifestFile=str(V/'components/components-manifest.json'),componentTechnicalInputs=comp.get('actualTechnicalImageInputs',[]),springTreatment=comp.get('springTreatment'))
                if comp.get('newReferencedNativeButtonVariant'):
                    for ref in comp.get('actualNativeAIReferenceImages',[]):addref(ref,comp.get('nativeGenerationRecord'))
                    generation_records.append(comp.get('nativeGenerationRecord'))
                elif comp.get('decorativePlacements'):
                    for ref in components.get('actualDecorationNativeReferenceImages',[]):addref(ref,components.get('actualSpringDecorationNativeGeneration'))
                    generation_records.append(components.get('actualSpringDecorationNativeGeneration'))
                row['historicalBaseAIInputEvidenceNotRetroactivelyAsserted']=True
            elif runtime:
                row.update(adoptedRuntimeId=runtime['adoptedRuntimeId'],sourceRuntimeFile=runtime['sourceRuntimeFile'],sourceRuntimeSha256=sha(runtime['sourceRuntimeFile']),nativeCandidate=runtime.get('nativeCandidate'),nativeCandidateSha256=runtime.get('nativeCandidateSha256'),nativeGenerationRecord=runtime.get('nativeGenerationRecord'),nativeGenerationRecordSha256=runtime.get('nativeGenerationRecordSha256'))
                for ref in runtime.get('actualReferenceImages',[]):addref(ref,runtime.get('nativeGenerationRecord'))
                generation_records.append(runtime.get('nativeGenerationRecord'))
            elif bg:
                row.update(nativeGenerationRecord=bg['generationRecord'])
                for ref in bg['actualReferenceImages']:addref(ref,bg['generationRecord'])
                generation_records.append(bg['generationRecord'])
            elif logical and logical.startswith('assets/spring-compact-buttons/'):
                row.update(purpose='窄按钮采用真实附参考春节饰件合成的已存档紧凑福字版；保留原字宽与交互矩形。',nativeGenerationRecord=components.get('actualSpringDecorationNativeGeneration'))
                for ref in components.get('actualDecorationNativeReferenceImages',[]):addref(ref,components.get('actualSpringDecorationNativeGeneration'))
                generation_records.append(components.get('actualSpringDecorationNativeGeneration'))
            elif dep.get('type') in ['newly-rendered-underlay','procedural-data-regenerated-in-shadow']:
                row['purpose']='同次原函数重放得到的中间底图/几何；已按读取时原始字节保存恢复副本。'
            else:
                row.update(purpose='已验同类旧道家Q版资源的精确快照；本次直接合成输入。',historicalBaseAIInputEvidenceNotRetroactivelyAsserted=True)
            inputs.append(row)
        generation_evidence=[{'file':g,'sha256':sha(g),'fileExistsAndSha256Recorded':True} for g in sorted(set(x for x in generation_records if x))]
        refs={'file':str(p),'sha256':output['sha256'],'operation':'Deterministic technical composition by copied production functions; not a new AI generation.','actualPixelInputs':inputs,'inheritedActualAIReferenceImages':native_refs,'inheritedNativeGenerationRecords':sorted(set(x for x in generation_records if x)),'inheritedNativeGenerationEvidence':generation_evidence,'executedWorkerFile':report['executedWorkerFile'],'executedWorkerSha256':report['executedWorkerSha256'],'sourceFunctionSnapshots':source_functions,
            'referenceCompositeCaveat':'如实际AI输入为拼图，所含原图保留在该条includedOriginalImages中；不能把原图误记成与拼图同时直接上传。','historicalAIInputMissingEvidenceRetained':True,'newAICallsForThisImage':0,'userVisualAccepted':False,'unityVerified':False,'textProtection':layout['textProtection'],'originalAssetRectsModesAndTextDefinitionsPreserved':rects_preserved,'inheritedSourceScreens':layout.get('inheritedSourceScreens',[])}
        refpath=p.with_suffix('.references.json');write(refpath,refs)
        rows.append(dict(output,state=layout['state'],layoutFile=str(p.with_suffix('.layout.json')),layoutSha256=sha(p.with_suffix('.layout.json')),referenceFile=str(refpath),referenceSha256=sha(refpath),actualPixelInputCount=len(inputs),inheritedActualAIReferenceImageCount=len(native_refs),assetRectsAndModesPreserved=rects_preserved))
    data={'createdAtUtc':datetime.now(timezone.utc).isoformat(),'status':'technical-render-complete-awaiting-user-visual-review' if report['passed'] and not issues else 'technical-render-needs-correction','count':len(rows),'orientationCounts':dict(Counter(x['orientation'] for x in rows)),'stateCounts':dict(Counter(x['state'] for x in rows)),
        'renderReportFile':str(V/'render-report-spring.json'),'renderReportSha256':sha(V/'render-report-spring.json'),'sourceIndexFile':str(V/'source-input-index.json'),'sourceIndexSha256':sha(V/'source-input-index.json'),'sourcePngSnapshotCount':len(index['acceptedImageSnapshots']),'sourceFunctionCount':len(source_functions),'originalFilesUnchanged':report['originalFilesUnchanged'],'businessTextsPreserved':report['businessTextPreservedCount']==131,'actualTextInkProtectionPassedCount':sum(x['textProtection']['passed'] for x in rows),'allInputRecoveryFilesVerified':True,'allInheritedActualAIReferenceFilesVerified':True,'newAICallsFor131Compositions':0,'userVisualAccepted':False,'wholeGameFinalClaimed':False,'unityVerified':False,'issues':issues,'outputs':rows}
    write(V/'technical-manifest.json',data);print(json.dumps({k:data[k] for k in ['status','count','orientationCounts','actualTextInkProtectionPassedCount','issues']},ensure_ascii=False))
    if '--contacts' not in sys.argv:return
    previews=V/'previews';previews.mkdir(exist_ok=True);font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',15)
    for orientation in ['landscape','portrait']:
        group=[x for x in rows if x['orientation']==orientation];tw,th=(384,216) if orientation=='landscape' else (216,384);cols=4;gap=16;caption=52
        for start in range(0,len(group),16):
            page=group[start:start+16];countrows=(len(page)+cols-1)//cols;canvas=Image.new('RGB',(gap+(tw+gap)*cols,70+gap+(th+caption+gap)*countrows),'#e8e2d1');draw=ImageDraw.Draw(canvas);draw.text((gap,20),'Spring Festival UI / '+orientation+' / '+str(start+1)+'-'+str(start+len(page)),font=font,fill='#254e43')
            for j,item in enumerate(page):
                x=gap+(j%cols)*(tw+gap);y=70+gap+(j//cols)*(th+caption+gap)
                with Image.open(item['file']) as im:canvas.paste(im.resize((tw,th),Image.Resampling.LANCZOS),(x,y))
                draw.text((x,y+th+5),item['group']+' / '+item['screen'][:32],font=font,fill='#254e43');draw.text((x,y+th+25),str(start+j+1)+' / '+item['state'][:32],font=font,fill='#795b3e')
            canvas.save(previews/('all-'+orientation+'-'+str(start//16+1).zfill(2)+'.jpg'),quality=92)
if __name__=='__main__':main()
