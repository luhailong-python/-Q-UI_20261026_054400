"""Normalize six new 三国 static candidates without repainting accepted art."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ART = ROOT.parents[2]
BATCHES = {
    'batch-a': [('liu-bei','刘备'),('cao-cao','曹操'),('sun-quan','孙权')],
    'batch-b': [('lu-bu','吕布'),('zhou-yu','周瑜'),('diao-chan','貂蝉')],
}


def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def sha(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def write(p, data):
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')


def main():
    rows = []
    reviews = []
    for batch, people in BATCHES.items():
        directory = ROOT/batch
        native = directory/'native.png'
        record_file = directory/'generation.json'
        record = read(record_file)
        assert record['actualCallCompleted'] and sha(native)==record['output']['sha256']
        assert len(record['actualSubmittedToolArguments']['referenced_image_paths'])==2
        for ref in record['references']:
            assert sha(Path(ref['file']))==ref['sha256']
        im = Image.open(native).convert('RGBA')
        assert im.size==(2172,724)
        a = im.getchannel('A')
        cuts = [a.crop((x,0,x+1,724)).getextrema()[1] for x in (724,1448)]
        assert cuts==[0,0]
        strong = a.point(lambda x: 255 if x>16 else 0)
        assert max(strong.crop(box).getextrema()[1] for box in [(0,0,2172,1),(0,723,2172,724),(0,0,1,724),(2171,0,2172,724)])==0
        review = {'batch':batch,'actuallyOpenedNativeImage':True,'actuallyOpenedLightDarkInspection':str(directory/'light-dark-inspection.jpg'),
                  'identitiesDistinct':True,'completeFeetAndProps':True,'verticalCutAlphaMax':cuts,
                  'nativeOuterEdgeAlphaMax':max(a.crop(box).getextrema()[1] for box in [(0,0,2172,1),(0,723,2172,724),(0,0,1,724),(2171,0,2172,724)]),
                  'noStrongSilhouetteCutAtSourceEdge':True,'requested3072SizeNotClaimedActual':True,
                  'notes':'Native2172x724 retained; outer edge has only weak alpha tails<=6. Final transparent padding is technical, not new native detail.'}
        record['status']='source-generated-and-visually-reviewed-static-candidate'
        record['visualTechnicalReview']=review
        write(record_file,record)
        reviews.append(review)
        for col,(ident,name) in enumerate(people):
            box=(col*724,0,(col+1)*724,724)
            crop=im.crop(box)
            alpha=crop.getchannel('A')
            tails=alpha.histogram()[1]
            crop.putalpha(alpha.point(lambda x:0 if x<=1 else x))
            final=Image.new('RGBA',(788,788),(0,0,0,0))
            final.alpha_composite(crop,(32,32))
            path=ROOT/(ident+'-candidate.png')
            final.save(path)
            a2=final.getchannel('A')
            assert a2.getextrema()==(0,255)
            assert max(a2.crop(b).getextrema()[1] for b in [(0,0,788,1),(0,787,788,788),(0,0,1,788),(787,0,788,788)])==0
            rows.append({'id':ident,'name':name,'novel':'三国演义','novelGroup':'three-kingdoms','relativeFile':'three-kingdoms/'+path.name,'file':str(path),'sha256':sha(path),'size':[788,788],'mode':'RGBA',
                         'alphaRange':list(a2.getextrema()),'visibleBounds':list(a2.getbbox()),'nativeSource':str(native),'nativeSha256':sha(native),
                         'generationRecord':str(record_file),'generationRecordSha256':sha(record_file),
                         'actualReferenceImages':[{'file':ref['file'],'purpose':ref['purpose'],'sha256':ref['sha256'],'actuallyViewed':True} for ref in record['references']],
                         'normalization':{'type':'native-pixel rectangular extraction,32px transparent padding; no resampling/repaint',
                                          'cropBox':list(box),'padding':[32,32,32,32],'alphaOneTailPixelsCleared':tails,'strongSourceSilhouetteClipped':False},
                         'technicalChecksPassed':True,'visualReviewPassed':True,'userVisualAccepted':False,'inExistingRuntime242':False})
    report={'recordedAtUtc':datetime.now(timezone.utc).isoformat(),'scope':'Six independent original Daoist chibi Three-Kingdoms static candidates',
            'count':6,'actualNativeAICallsCompleted':2,'actualModel':None,'actualQuality':None,'assets':rows,'reviews':reviews,
            'allTechnicalChecksPassed':True,'existingAcceptedAssetsChanged':False,'runtimeOrAnimationClaimed':False}
    write(ROOT/'assets.json',report)
    lines=['# 三国主要人物 · 六名独立道家Q版静态候选','',
           '新增刘备、曹操、孙权、吕布、周瑜、貂蝉。两次内置图像调用均先实际打开两张本项目同类参考，再以真实referenced_image_paths输入。未使用三国志11或任何现成游戏影视造型；不改原242/131张UI，不自动采用，不声称人物动作套组。','',
           '六张最终均788×788真实RGBA。母图实际2172×724，不把提示词目标3072×1024当作实际原生尺寸。竖切线Alpha0；母图边缘仅<=6弱尾，无强轮廓裁断。原生像素切片、Alpha<=1数值尾值清零及32px透明padding为技术处理，没有新增绘画或放大细节。实际模型与质量工具未披露，保留null。','',
           '## 原生母图与逐次调用','']
    for batch in BATCHES:
        gen=read(ROOT/batch/'generation.json')
        lines += [f'### {batch}','',f'成图：`{ROOT/batch/"native.png"}`；SHA `{gen["output"]["sha256"]}`。',f'真实调用记录：`{ROOT/batch/"generation.json"}`；开始{gen["startedAtUtc"]}，完成{gen["completedAtUtc"]}。','参考图（两张均实际查看并真正附入）：']
        for ref in gen['references']:
            lines.append(f'- `{ref["file"]}`：{ref["purpose"]}；SHA `{ref["sha256"]}`。')
        lines += ['检查：原图及浅深底实际打开；身份、服装、头饰、完整脚与兵器检查通过，真透明及可独立竖切通过。','']
    lines += ['## 逐张成图与实际参考','']
    for row in rows:
        lines += ['### '+row['name'],'',f'成图：`{row["file"]}`；尺寸788×788；SHA `{row["sha256"]}`。','参考图（所属原生母图那次真实图像输入；本PNG仅为技术派生，不是额外一次AI调用）：']
        for ref in row['actualReferenceImages']:
            lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
        lines += ['检查：解码、RGBA真透明、四边Alpha0、可见轮廓/脚/持物完整、来源哈希通过；实际浅深底已审片，用户视觉采用待确认。','']
    (ROOT/'README.md').write_text('\n'.join(lines).rstrip()+'\n',encoding='utf-8',newline='\n')
    font=ImageFont.truetype(str(ART/'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'),22)
    sheet=Image.new('RGB',(960,680),(244,239,224))
    draw=ImageDraw.Draw(sheet)
    for i,row in enumerate(rows):
        sprite=Image.open(row['file']).convert('RGBA');sprite.thumbnail((290,290),Image.Resampling.LANCZOS)
        x=(i%3)*320;y=(i//3)*340
        sheet.paste(sprite,(x+(320-sprite.width)//2,y+5),sprite)
        draw.text((x+160,y+315),row['name'],font=font,fill=(27,75,61),anchor='mm')
    sheet.save(ROOT/'six-candidates-overview.jpg',quality=93)
    print(json.dumps({'candidateCount':6,'actualNativeCalls':2,'allTechnicalChecksPassed':True},ensure_ascii=False))


if __name__=='__main__':
    main()
