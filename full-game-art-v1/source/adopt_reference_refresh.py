"""Merge the approved referenced technical exports over the immutable242 baseline."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'runtime-overrides-v3'

def read(p):return json.loads(p.read_text('utf-8-sig'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    base=read(ROOT/'records/complete-art-manifest.json')
    originals={a['id']:a for a in base['assets']}
    historical=read(ROOT/'records/history-reference-review/audit.json')
    required={a['id'] for g in historical['groups'] for a in g['formalDerivedAssets']}
    required.update(a['id'] for a in base['assets'] if a.get('kind') in ['new-static','environment'])
    assert len(required)==115
    sources=['characters-overrides.json','combat-overrides.json','environment-utility-overrides.json','ui-icons-overrides.json']
    adopted=[];parts=[]
    for name in sources:
        file=OUT/name;part=read(file);parts.append({'file':str(file),'sha256':sha(file),'count':len(part['assets'])})
        for row in part['assets']:
            old=originals[row['id']];target=(ROOT/row['file']).resolve()
            assert target.is_relative_to(ROOT.resolve()) and target.is_file()
            assert target.is_relative_to(OUT.resolve()) or (row['id']=='combat__weapon_dagger' and target.is_relative_to((ROOT/'runtime-overrides-v2').resolve()))
            assert row['userAdoptionApproved'] and sha(target)==row['sha256']
            assert row['baselineSha256']==old['sha256']
            assert row['size']==old['size'] and row['pivot']==old.get('pivot',[0.5,0.5]),row['id']
            assert row['borderLeftBottomRightTop']==old.get('borderLeftBottomRightTop',[0,0,0,0]),row['id']
            with Image.open(target) as im:
                im.load();assert list(im.size)==old['size'];mode=im.mode
                assert row['id']=='env_battle_ground_01' or (mode=='RGBA' and im.getchannel('A').getextrema()[0]==0)
            native=Path(row['nativeCandidate']);record=Path(row['nativeGenerationRecord'])
            assert sha(native)==row['nativeCandidateSha256'] and sha(record)==row['nativeGenerationRecordSha256']
            refs=row.get('actualReferenceImagesForNativeCandidate',row.get('actualReferenceImages'))
            assert refs,row['id']+' missing actual reference chain'
            for ref in refs:
                ref_file=Path(ref.get('file',ref.get('path')))
                expected=ref.get('sha256',ref.get('currentSha256',ref.get('recordedSha256')))
                assert expected and sha(ref_file)==expected
            item=dict(row,mode=mode,baselineFile=old['file'],sourceLayer='approved-reference-refresh-v3')
            # These subtask flags described preparation-time state. Engine evidence is
            # kept in a separately timestamped real-editor report, never guessed here.
            for key in ['unityImportVerified','unityPlayModeResourceVerified','actualUnityVerified','unityVerified']:
                item.pop(key,None)
            item['actualReferenceImagesForNativeCandidate']=refs
            adopted.append(item)
    assert len(adopted)==115 and {a['id'] for a in adopted}==required
    assert len({a['id'] for a in adopted})==115
    manifest={'schemaVersion':1,'createdAtUtc':datetime.now(timezone.utc).isoformat(),
              'scope':'115 approved reference-guided runtime replacements over immutable242baseline;131UI pixels preserved.',
              'userApprovalEvidence':'2026-11-28 explicit reply: 确认这批视觉方向，继续完成正式接入（推荐）',
              'sourceManifests':parts,'assets':adopted,'normalizationComplete':True,
              'engineVerificationReport':'../unity-project-v1/IntegrationReports/reference-refresh-review.json',
              'realCombatGameplayVerified':False,'physicalInputDevicesVerified':False,'wholeGameFinalAccepted':False}
    (OUT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    byid={r['id']:r for r in adopted};effective=[]
    for old in base['assets']:
        row=dict(old);replacement=byid.get(old['id'])
        if replacement:
            row.update({k:replacement[k] for k in ['file','sha256','size','mode','pivot','borderLeftBottomRightTop']})
            row['sourceLayer']='approved-reference-refresh-v3';row['baselineFile']=old['file'];row['sourceFile']=replacement['nativeCandidate'];row['sourceSha256']=replacement['nativeCandidateSha256']
        else:row['sourceLayer']='preserved-baseline'
        effective.append(row)
    runtime=dict(base,assembledAtUtc=datetime.now(timezone.utc).isoformat(),assets=effective,
                 sourceRefreshAdoptedCount=115,frozenBaselinePreserved=True,wholeGameFinalAccepted=False,
                 artComplete=False,artCompleteMeaning='Runtime asset coverage present; whole-game combat/device/final visual acceptance remains unverified.')
    (ROOT/'records/runtime-art-manifest-v3.json').write_text(json.dumps(runtime,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    coverage=read(ROOT/'records/reference-coverage-20261128.json')
    # Keep the baseline audit intact. This is an additional current-runtime ledger.
    current={'schemaVersion':1,'recordedAtUtc':datetime.now(timezone.utc).isoformat(),
             'runtimeIdCount':242,'newReferenceBackedReplacements':115,
             'existingReferenceBackedMotionAndBrand':51,'currentActualReferenceBackedCount':166,
             'preservedPerCallInputUnverifiedCount':74,'proceduralTextureCount':2,
             'historicalPureTextOriginsStillSelected':0,'frozenUIDesignCount':131,
             'frozenUIOriginalPerCallInputClaim':'Not reconstructed or retroactively asserted.',
             'wholeGameFinalAccepted':False,
             'replacedAssets':[{'id':r['id'],'file':r['file'],'sha256':r['sha256'],
                                'nativeCandidate':r['nativeCandidate'],
                                'nativeGenerationRecord':r['nativeGenerationRecord'],
                                'actualReferenceImages':r['actualReferenceImagesForNativeCandidate']} for r in adopted]}
    (ROOT/'records/runtime-reference-coverage-v3.json').write_text(json.dumps(current,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    lines=['# 实际附参考美术 · 已确认方向后的正式归一与接入','',
           '用户已明确确认26组视觉方向，并要求继续完成正式接入。本层将115个历史纯文来源的运行ID改选为真正附图生成的新版本；获批匕首沿用v2独立实体。原242张冻结PNG、131张UI、历史记录和旧ZIP均保留原字节。','',
           '裁切、等比采样、透明尾值、影子Alpha、Pivot与地面周期化属于已记录的技术归一，不冒称新增原生细节或另一次AI绘画。11身份旧44行走帧原本就有真实图像输入，本次检查身份衔接后保留；实际运行证据由Unity独立报告记录。','',
           '当前运行选取242张中166张有可核实的最近源调用附图，74张旧保留素材逐调用输入未确认，2张为程序纹理；131张冻结UI不补造历史输入。不能把“整库所有图都在生成时附过图”作为结论。','',
           '完整正式索引：../records/runtime-art-manifest-v3.json；逐图参考覆盖：../records/runtime-reference-coverage-v3.json。整款真实战斗、实体设备与最终发布验收仍未完成。','',
           '## 逐图参考与检查','']
    for row in adopted:
        lines += ['### '+row['id'],'','成图：`'+str(ROOT/row['file'])+'`；尺寸'+str(row['size'])+'；Pivot'+str(row['pivot'])+'；SHA `'+row['sha256']+'`。','',
                  '参考图（原生新候选那次实际调用输入；本文件是其技术派生）：']
        for ref in row['actualReferenceImagesForNativeCandidate']:
            lines.append('- `'+ref.get('file',ref.get('path'))+'`：'+ref.get('purpose',ref.get('role','见原生调用记录'))+'。')
        lines += ['','检查：PNG解码、尺寸、真实透明、Pivot/Border合同和源/输出哈希通过；具体裁切、归一与运行检查见manifest及各组记录。','']
    (OUT/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'adoptedRuntimeIds':115,'effectiveRuntimeIds':242,'preservedUI':len(base['screens']),'parts':{Path(p['file']).name:p['count'] for p in parts}},ensure_ascii=False))

if __name__=='__main__':main()
