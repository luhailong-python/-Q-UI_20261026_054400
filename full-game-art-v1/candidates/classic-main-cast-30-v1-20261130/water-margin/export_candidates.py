"""Technical exports for six referenced Water Margin static candidates only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ART = ROOT.parents[2]
PARTS = [
    ('batch-a', 'alpha-repaired-native.png', 'alpha-repair-generation.json', [('song-jiang','宋江'),('wu-yong','吴用'),('li-kui','李逵')]),
    ('batch-b', 'native.png', 'generation.json', [('chao-gai','晁盖'),('yan-qing','燕青'),('gong-sun-sheng','公孙胜')]),
]


def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def sha(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def write(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')


def main():
    rows, reviews = [], []
    for batch, source_name, record_name, names in PARTS:
        directory = ROOT/batch
        native = directory/source_name
        record = directory/record_name
        data = read(record)
        assert data['actualCallCompleted'] and data['output']['sha256'] == sha(native)
        for ref in data['references']:
            assert sha(Path(ref['file'])) == ref['sha256']
        im = Image.open(native).convert('RGBA')
        assert im.size == (2172,724)
        alpha = im.getchannel('A')
        assert alpha.getextrema() == (0,255)
        cut_values = [alpha.crop((x,0,x+1,724)).getextrema()[1] for x in [724,1448]]
        assert max(cut_values) <= 1
        strong = alpha.point(lambda x: 255 if x > 16 else 0)
        assert max(strong.crop(box).getextrema()[1] for box in [(0,0,2172,1),(0,723,2172,724),(0,0,1,724),(2171,0,2172,724)]) == 0
        reviews.append({'batch':batch, 'selectedNative':str(native), 'selectedNativeSha256':sha(native),
                        'lastGenerationRecord':str(record), 'actuallyOpenedLightAndDarkComposite':str(directory/(source_name.replace('.png','')+'-light-dark.jpg')),
                        'identityClothingPropsComplete':True, 'trueAlphaPassed':True,
                        'cutLineMaxAlpha':cut_values, 'sourceStrongSilhouetteEdgesClearAtAlpha16':True,
                        'sourceWeakNumericalEdgeAlphaNotHidden':True})
        for column, (ident, name) in enumerate(names):
            crop_box = (column*724,0,(column+1)*724,724)
            cut = im.crop(crop_box)
            a = cut.getchannel('A')
            removed_tail_pixels = a.histogram()[1]
            cut.putalpha(a.point(lambda v: 0 if v <= 1 else v))
            final = Image.new('RGBA',(788,788))
            final.alpha_composite(cut,(32,32))
            out = ROOT/(ident+'-candidate.png')
            final.save(out)
            out_alpha = final.getchannel('A')
            assert out_alpha.getextrema() == (0,255)
            edge_max = max(out_alpha.crop(box).getextrema()[1] for box in [(0,0,788,1),(0,787,788,788),(0,0,1,788),(787,0,788,788)])
            assert edge_max == 0
            row = {'id':ident,'name':name,'novelGroup':'water-margin','file':str(out),'relativeFile':out.name,
                   'sha256':sha(out),'size':[788,788],'mode':'RGBA','alphaRange':[0,255],'edgeAlphaMax':edge_max,
                   'visibleBounds':list(out_alpha.getbbox()),'nativeSource':str(native),'nativeSha256':sha(native),
                   'generationRecord':str(record),'generationRecordSha256':sha(record),
                   'actualReferenceImages':data['references'],
                   'normalization':{'operation':'native-pixel rectangular extraction, transparent32px padding; no resampling or repaint',
                                    'cropBox':list(crop_box),'paddingLeftTop':[32,32],'alphaAtMostOneTailPixelsCleared':removed_tail_pixels},
                   'technicalChecksPassed':True,'visualReviewActuallyOpened':True,'userVisualAccepted':False,
                   'inOriginal242RuntimeAssets':False,'notAnAnimationSet':True}
            if batch == 'batch-a':
                original = read(directory/'generation.json')
                row['ancestralStyleReferencesNotSimultaneousLastInputs'] = original['references']
                row['originalGenerationRecord'] = str(directory/'generation.json')
                row['originalNativeFailedAlpha'] = {'file':str(directory/'native.png'),'alphaRange':[20,252],
                                                  'status':'preserved rejected native background, not selected export source'}
            rows.append(row)
    report = {'schemaVersion':1,'createdAtUtc':datetime.now(timezone.utc).isoformat(),'scope':'6 new independent Water Margin static candidates',
              'assets':rows,'count':6,'actualCompletedBuiltinImageCalls':3,'selectedMotherImages':2,
              'actualModel':None,'actualQuality':None,'allTechnicalChecksPassed':True,'allUserVisualAccepted':False,
              'originalAssetsOrOtherDirectoriesModified':False,'visualReviews':reviews,
              'originalBatchAAlphaFailedAndActuallyAIRepaired':True}
    write(ROOT/'assets.json',report)
    lines = ['# 水浒主要人物 · 六张道家Q版独立透明静态候选','',
             '宋江、吴用、李逵、晁盖、燕青、公孙胜；各788×788真实RGBA，四边Alpha0。原生像素矩形切片加32px透明留白，Alpha<=1尾值清零有记录；没有代码补画或语义抠图。未加入原242运行资源，未制作或声称完整动作套组，用户视觉采用待确认。','',
             '共3次真实内置调用：两张三人原画母图，以及一次真正附图的首组透明背景修复。首组原生Alpha20..252及雾底不合格，原图/诊断完整保留，正式候选取修复图，不把技术失败改写成通过。实际型号与质量未披露，记录null。完整prompt、参数、输入、起止UTC及原生文件SHA在各generation.json；两组三人原生实际2172×724，不把提示词3072×1024当实际输出。','',
             '## 原生图与实际参考','']
    for batch in ['batch-a','batch-b']:
        g = read(ROOT/batch/'generation.json')
        lines += [f'成图：`{ROOT/batch/"native.png"}`。','参考图（该次原生调用实际输入）：']
        for ref in g['references']:
            lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
        lines += ['检查：首组原生背景Alpha不合格，保留为历史未采用；第二组解码/身份/完整轮廓/透明间隙通过。' if batch=='batch-a' else '检查：已打开浅深底，晁盖塔棍、燕青竹笛、公孙胜拂尘与符牌完整；真实Alpha与竖切间隙通过。','']
    repair = read(ROOT/'batch-a/alpha-repair-generation.json')
    lines += [f'修复成图：`{ROOT/"batch-a/alpha-repaired-native.png"}`。','参考图（这次AI编辑真正输入）：']
    for ref in repair['references']:
        lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
    lines += ['检查：实际打开浅深底，宋江卷轴/吴用羽扇竹简/李逵双斧与身份保留；真实Alpha0..255、两条竖切线Alpha0。','', '## 逐张最终候选参考与检查','']
    for row in rows:
        lines += ['### '+row['name'],'',f'成图：`{row["file"]}`；SHA `{row["sha256"]}`。','实际参考图（最后一次原生AI调用中真实附入；本PNG为其技术派生，不是另一次生图）：']
        for ref in row['actualReferenceImages']:
            lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
        if row.get('ancestralStyleReferencesNotSimultaneousLastInputs'):
            lines += ['祖先调用的风格参考（不是与修复调用同时附入）：']
            for ref in row['ancestralStyleReferencesNotSimultaneousLastInputs']:
                lines.append(f'- `{ref["file"]}`：{ref["purpose"]}。')
        lines += ['检查：PNG解码、788×788、真实Alpha、四边Alpha0、强轮廓/脚/器物完整、源与导出SHA通过；浅深底实际打开审片，用户视觉采用待确认。','']
    (ROOT/'README.md').write_text('\n'.join(lines).rstrip()+'\n',encoding='utf-8',newline='\n')
    font = ImageFont.truetype(str(ART/'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'),19)
    canvas = Image.new('RGB',(768,1160),(244,239,224))
    draw = ImageDraw.Draw(canvas)
    for background_index, color in enumerate([(244,239,224,255),(20,48,45,255)]):
        for index,row in enumerate(rows):
            x,y=(index%3)*256,background_index*580+(index//3)*290
            photo=Image.open(row['file']).convert('RGBA');photo.thumbnail((250,250),Image.Resampling.LANCZOS)
            bg=Image.new('RGBA',(256,290),color);bg.alpha_composite(photo,((256-photo.width)//2,0))
            canvas.paste(bg.convert('RGB'),(x,y))
            draw.text((x+128,y+270),row['name'],font=font,fill=(27,75,61) if background_index==0 else (244,235,206),anchor='mm')
    canvas.save(ROOT/'six-candidates-light-dark.jpg',quality=93)
    print(json.dumps({'count':6,'transparentRgba':True,'sourceAiCalls':3,'assetsManifest':str(ROOT/'assets.json'),'allTechnicalChecksPassed':True},ensure_ascii=False))


if __name__=='__main__':
    main()
