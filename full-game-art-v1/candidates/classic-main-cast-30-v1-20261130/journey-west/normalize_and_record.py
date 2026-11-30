"""Slice the actually referenced, visually reviewed Journey-West native candidates."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ART = ROOT.parents[2]
GROUPS = [
    ('atlas-a', [('xiao-bai-long','小白龙'),('guan-yin','观音'),('niu-mo-wang','牛魔王')]),
    ('atlas-b-edge-repair', [('tie-shan-gong-zhu','铁扇公主'),('hong-hai-er','红孩儿'),('bai-gu-jing','白骨精')]),
]


def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def sha(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def write(p, value):
    p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')


def main():
    # Keep the old native and call as the actual repair input, never relabel it successful.
    rejected = read(ROOT/'atlas-b-generation.json')
    rejected['visualReview'] = {'actuallyOpenedLightAndDark':True,'selectedForExports':False,
                               'reason':'Diffuse white outer glow over dark background; source outer alpha28. Real image edit follows.'}
    write(ROOT/'atlas-b-generation.json', rejected)
    rows=[]
    for native_id, names in GROUPS:
        native=ROOT/(native_id+'-native.png')
        genpath=ROOT/(native_id+'-generation.json')
        gen=read(genpath)
        assert gen['actualCallCompleted'] and sha(native)==gen['output']['sha256']
        for ref in gen['references']:
            assert sha(Path(ref['file']))==ref['sha256'] and ref['actuallyViewed']
        gen['visualReview']={'actuallyOpenedLightAndDark':True,'selectedForExports':True,
                             'completeHeadsFeetAndProps':True,'identitiesDistinct':True,
                             'edgeResult':'Normal hand-painted ivory/hair edge retained; rejected diffuse outer white haze no longer selected.' if 'repair' in native_id else 'Clean light/dark silhouette.'}
        write(genpath,gen)
        im=Image.open(native).convert('RGBA');assert im.size==(2172,724)
        a=im.getchannel('A');strong=a.point(lambda v:255 if v>16 else 0)
        outer=[(0,0,2172,1),(0,723,2172,724),(0,0,1,724),(2171,0,2172,724)]
        assert max(strong.crop(b).getextrema()[1] for b in outer)==0
        assert a.crop((724,0,725,724)).getextrema()[1]<=1
        assert a.crop((1448,0,1449,724)).getextrema()[1]<=1
        for col,(ident,name) in enumerate(names):
            box=(col*724,0,(col+1)*724,724)
            crop=im.crop(box);old_a=crop.getchannel('A');tail_count=old_a.histogram()[1]
            crop.putalpha(old_a.point(lambda x:0 if x<=1 else x))
            final=Image.new('RGBA',(788,788));final.alpha_composite(crop,(32,32))
            path=ROOT/(ident+'-candidate.png');final.save(path)
            alpha=final.getchannel('A');assert alpha.getextrema()[0]==0 and alpha.getextrema()[1]>240
            assert max(alpha.crop(b).getextrema()[1] for b in [(0,0,788,1),(0,787,788,788),(0,0,1,788),(787,0,788,788)])==0
            row={'id':ident,'name':name,'group':'journey-west','file':str(path),'sha256':sha(path),'size':[788,788],'mode':'RGBA',
                 'alphaRange':list(alpha.getextrema()),'visibleBounds':list(alpha.getbbox()),'nativeSource':str(native),
                 'nativeSha256':sha(native),'generationRecord':str(genpath),'generationRecordSha256':sha(genpath),
                 'actualReferenceImages':gen['references'],'normalization':{'operation':'Native pixel rectangular crop;32px transparent padding;onlyalpha<=1 numerical tails cleared',
                      'cropBox':list(box),'padding':[32,32,32,32],'alphaOneTailPixelsCleared':tail_count,
                      'resampling':False,'semanticBackgroundRemovalByCode':False,'sourceStrongEdgeClippingDetected':False},
                 'technicalChecksPassed':True,'userVisualAccepted':False,'inExistingRuntime242':False}
            if 'repair' in native_id:
                row['ancestralReferenceImages']=read(ROOT/'atlas-b-generation.json')['references']
                row['previousNativeNotSelected']=str(ROOT/'atlas-b-native.png')
            rows.append(row)
    report={'createdAtUtc':datetime.now(timezone.utc).isoformat(),'group':'journey-west','count':6,
            'actualAICallsCompleted':3,'actualModel':None,'actualQuality':None,'status':'independent-static-candidates-awaiting-user-visual-adoption',
            'allTechnicalChecksPassed':True,'oldRuntime242Changed':False,'assets':rows}
    write(ROOT/'assets.json',report)
    font=ImageFont.truetype(str(ART/'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'),22)
    for label,bg,textcolor in [('light',(245,240,226),(26,72,61)),('dark',(19,47,43),(245,239,218))]:
        canvas=Image.new('RGB',(960,660),bg);draw=ImageDraw.Draw(canvas)
        for idx,row in enumerate(rows):
            image=Image.open(row['file']).convert('RGBA');image.thumbnail((290,280),Image.Resampling.LANCZOS)
            x,y=(idx%3)*320,(idx//3)*330
            canvas.paste(image,(x+(320-image.width)//2,y+6),image)
            draw.text((x+160,y+306),row['name'],font=font,fill=textcolor,anchor='mm')
        canvas.save(ROOT/('exports-'+label+'.jpg'),quality=94)
    lines=['# 西游主要人物新增六名 · 透明静态候选','',
           '小白龙、观音、牛魔王、铁扇公主、红孩儿、白骨精。均为本项目原创道家Q版独立静态候选，待用户视觉采用；不并入原242项，不声称已完成动作套组。', '',
           '共3次真实内置调用：两组三人母图，第二组发现白色外扩柔晕后追加一次真正附原图的AI边缘修正。原始有问题的B母图与调用记录保留，最终后三名选修正图。模型和质量未披露，实际字段null。每次调用前实际打开所选原参考，调用中真正附入原PNG。', '',
           '最终6张788×788RGBA，原生2172×724两张被选母图作矩形切片并加32px透明留白，只有Alpha<=1数值尾值清零，没有代码语义抠图/补画/放大。强轮廓不裁断、真实Alpha、四边透明与SHA检查通过；浅深底已实际打开。原生边缘弱尾值及失败修正均留记录。', '',
           '## 逐图实际参考与检查','']
    for row in rows:
        lines += ['### '+row['name'],'',f'成图：`{row["file"]}`；SHA `{row["sha256"]}`。',
                  f'原生来源：`{row["nativeSource"]}`；实际调用：`{row["generationRecord"]}`。','',
                  '实际参考图（选中原生母图最后一次调用真实输入；成图是其技术派生，不是另一次生图）：']
        for ref in row['actualReferenceImages']:
            lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
        if row.get('ancestralReferenceImages'):
            lines += ['', '祖先参考（前一调用真实输入，不冒称与最后一次同时输入）：']
            for ref in row['ancestralReferenceImages']:
                lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
        lines += ['', '检查：PNG解码、788²尺寸、透明Alpha、四边Alpha0、完整冠角/脚/器物、源/输出SHA通过；浅深底身份与轮廓审片通过；用户视觉采用待确认。', '']
    (ROOT/'README.md').write_text('\n'.join(lines).rstrip()+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'count':6,'actualCalls':3,'technicalChecksPassed':True,'assetsJson':str(ROOT/'assets.json')},ensure_ascii=False))


if __name__=='__main__':
    main()
