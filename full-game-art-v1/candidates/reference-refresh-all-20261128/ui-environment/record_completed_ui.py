"""Record completed builtin reference calls; does not generate or edit formal art."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NATIVE = Path(r'C:\Users\luyua\.codex\generated_images\01a181fa-1d1a-7e70-a40d-92378e616268')
RECEIPTS = {
    '01-ability-pack-a': 'exec-053721d4-b9f2-43a9-b4fc-67c1ada64ea1.png',
    '02-ability-pack-b': 'exec-ba801d62-931d-4155-bfc1-86c2893209f7.png',
    '03-ability-pack-c': 'exec-7bf4aa90-7535-4c4d-9638-097d678b0375.png',
    '17-base-ability-icons': 'exec-c0b84608-c119-4a92-9d7f-021ad1f3585c.png',
    '18-chest-states': 'exec-73f9ff10-382f-44f6-ace1-1289c286fa10.png',
    '19-clean-panel': 'exec-486f1d95-b475-47b5-9d7c-a02318ac3ac4.png',
    '20-consumable-icons': 'exec-66d4d377-0911-453b-b728-945feb00d8fb.png',
    '21-hero-roster': 'exec-b0e677e6-e24e-41c6-b2ee-d546383a9bae.png',
    '22-ui-kit': 'exec-4f4ee240-38e4-4656-80bd-47e5882883e7.png',
    '26-battle-ground': 'exec-07194c74-39ce-48f1-9a93-100943b6b019.png',
}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inspect():
    for suffix, color in [('light',(238,234,219,255)), ('dark',(35,42,47,255))]:
        sheet = Image.new('RGB',(1280, 5 * 286), color[:3])
        draw = ImageDraw.Draw(sheet)
        for index, key in enumerate(RECEIPTS):
            im = Image.open(HERE/(key+'.png')).convert('RGBA')
            im.thumbnail((610,250))
            b = Image.new('RGBA',im.size,color);b.alpha_composite(im)
            x=(index%2)*640+(640-im.width)//2;y=(index//2)*286+24
            sheet.paste(b.convert('RGB'),(x,y));draw.text(((index%2)*640+12,(index//2)*286+5),key,fill='white' if suffix=='dark' else 'black')
        sheet.save(HERE/('ui-environment-inspection-'+suffix+'.jpg'),quality=88)

def record():
    old = json.loads((ROOT/'records/history-reference-review/audit.json').read_text('utf-8-sig'))
    groups={g['group']:g for g in old['groups']}
    notes={
        1:'六物件身份与3x2顺序保持，玉绿象牙暖金材质统一；尚待逐件切片、游戏尺寸和目验。',
        2:'六道具身份与顺序保持；细节有所重绘，尚待格子导出、目验。',
        3:'五图标身份保持，第六格空；薄光效延伸较宽，需切片时复核半透明边缘。',
        17:'四基础图标完整，身份与顺序保持，待逐件导出及目验。',
        18:'闭合、开启中、打开三态身份保持；盖角与基座须在实际切片注册后验连播，当前仅静态候选。',
        19:'暖纸空面板与四角、细边保持，深底合成外部透明正常；九宫格与伸缩未验。',
        20:'四消耗品身份与顺序保持，透明外边正常；尚待游戏尺寸和目验。',
        21:'三英雄身份、服装和道具保持；原窄分栏仍较拥挤，不能直接套用旧切片或声称与旧44行走帧兼容。',
        22:'六个空面板/控件和选中状态保持；三列宽度并非严格均等，正式采用前需新切片与九宫格验收。',
        26:'俯视中性低对比地面；已查看3x3可见轻微重复网格，边缘非像素连续，本候选未通过严格无缝验收，需修缝复验后才能正式采用。',
    }
    records=[]
    for key, original in RECEIPTS.items():
        request=json.loads((HERE/(key+'.request.json')).read_text('utf-8-sig'))
        file=HERE/(key+'.png');native=NATIVE/original
        assert file.is_file() and native.is_file() and sha(file)==sha(native)
        refs=[]
        for i,path in enumerate(request['referenced_image_paths']):
            ref=Path(path);assert ref.is_file()
            previews=request.get('referenceInspectionPreviews',[])
            refs.append({'path':str(ref),'purpose':request['referencePurposes'][i], 'sha256':sha(ref),
                         'actuallyViewed':True,'viewedAtUtc':request['referenceViewedAtUtc'],
                         'viewMethod':'original opened; actual image visually inspected directly or via a faithful full-image reduced inspection preview',
                         'inspectionPreview':previews[i] if i<len(previews) else None})
        im=Image.open(file);im.load();a=np.array(im.getchannel('A')) if 'A' in im.getbands() else None
        border=np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]) if a is not None else None
        group=request['sourceGroup'];source=Path(groups[group]['source']) if group in groups else ROOT/'assets/native/env_battle_ground_01.png'
        output={'file':str(file),'width':im.width,'height':im.height,'mode':im.mode,'sha256':sha(file),
                'alphaRange':[int(a.min()),int(a.max())] if a is not None else None,
                'alphaZeroFraction':float((a==0).mean()) if a is not None else 0,
                'outerBorderAlphaMax':int(border.max()) if border is not None else None,
                'byteIdenticalToToolSavedNative':True}
        data={'schemaVersion':1,'id':key,'sourceGroup':group,'sourceFile':str(source),'sourceSha256':sha(source),
              'historicalInputFactsPreserved':True,'tool':'image_gen.imagegen','route':'builtin','actualModel':None,'actualQuality':None,
              'modelQualityDisclosure':'Builtin tool exposes no model/quality selector or returned model identity.',
              'actualSubmittedToolArguments':{k:request[k] for k in ['prompt','referenced_image_paths','transparent_background']},
              'references':refs,'actualCallCompleted':True,'rawGeneratedFile':str(native),
              'toolResultRecordedAtUtc':datetime.now(timezone.utc).isoformat(),
              'nativeFileMtimeObservedUtc':datetime.fromtimestamp(native.stat().st_mtime,timezone.utc).isoformat(),
              'timeEvidence':'Native file mtime observed; not claimed as exact remote generation time.',
              'output':output,'formalReplacement':False,'userVisualApproval':False,
              'visualReview':{'viewed':True,'method':'Tool result and actual local light/dark alpha composite contact sheet',
                              'note':notes[group],'style':'Daoist chibi jade/ivory/mellow gold hand-painted',
                              'normalizationCompleted':False,'animationCompatibilityVerified':False,'unityVerified':False},
              'candidateStatus':'pending-user-visual-review-and-production-normalization'}
        (HERE/(key+'.generation.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        lines=['# '+key,'','成图：`'+str(file)+'`。实际内置image_gen附图生成，待目验与规格导出，未替换正式。','',notes[group],'','## 参考图','']
        lines += ['- `'+r['path']+'`：'+r['purpose']+'；实际图像输入，SHA `'+r['sha256']+'`。' for r in refs]
        lines += ['','完整提示词、真实调用参数、查看与成图检查见同名generation.json；工具未披露实际型号/质量，均记null。']
        (HERE/(key+'.README.md')).write_text('\n'.join(lines)+'\n',encoding='utf-8');records.append(data)
    (HERE/'manifest.json').write_text(json.dumps({'schemaVersion':1,'completedGroupCount':len(records),'groups':records,'formalChanges':0},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Recorded',len(records),'actual completed reference calls; formal images unchanged')

if __name__=='__main__':
    import sys
    inspect() if '--inspect' in sys.argv else record()
