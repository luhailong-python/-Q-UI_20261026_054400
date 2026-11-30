"""Export nine static candidates; preserve real calls and all earlier accepted art."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ART = ROOT.parents[1]
GROUPS = {
    'three-kingdoms': [('zhuge-liang', '诸葛亮'), ('zhao-yun', '赵云'), ('zhang-fei', '张飞')],
    'water-margin': [('lin-chong', '林冲'), ('lu-zhishen', '鲁智深'), ('hu-sanniang', '扈三娘')],
    'journey-west': [('tang-sanzang', '唐僧'), ('zhu-bajie', '猪八戒'), ('sha-wujing', '沙悟净')],
}


def read(p):
    return json.loads(p.read_text(encoding='utf-8-sig'))


def sha(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def write(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')


def clear_tail(im):
    a = im.getchannel('A')
    count = a.histogram()[1]
    im.putalpha(a.point(lambda x: 0 if x <= 1 else x))
    return count


def main():
    rows, group_reviews = [], []
    for group, names in GROUPS.items():
        folder = ROOT/group
        native = folder/'native.png'
        gen = read(folder/'generation.json')
        assert gen['actualCallCompleted'] and sha(native) == gen['output']['sha256']
        for ref in gen['references']:
            assert sha(Path(ref['path'])) == ref['sha256']
        atlas = Image.open(native).convert('RGBA')
        assert atlas.size == (2172, 724)
        a = atlas.getchannel('A')
        assert a.crop((724, 0, 725, 724)).getextrema()[1] <= 1
        assert a.crop((1448, 0, 1449, 724)).getextrema()[1] <= 1
        strong = a.point(lambda v: 255 if v > 16 else 0)
        assert max(strong.crop(box).getextrema()[1] for box in [(0,0,2172,1),(0,723,2172,724),(0,0,1,724),(2171,0,2172,724)]) == 0
        group_reviews.append({'group': group, 'actuallyOpenedLightAndDark': str(folder/'light-dark-inspection.jpg'),
                              'identitiesAndPropsReviewed': True, 'noStrongSilhouetteClippedAtSourceEdge': True,
                              'nativeOuterEdgeMayContainWeakAlphaTail': True})
        for col, (ident, name) in enumerate(names):
            record = folder/'generation.json'
            native_source = native
            refs = gen['references']
            if ident == 'zhu-bajie':
                record = folder/'rake-repair-generation.json'
                repair = read(record)
                assert repair['actualCallCompleted'] and repair['visualReview']['nineSeparateRakeTeethCounted']
                native_source = folder/'zhu-bajie-nine-teeth-native.png'
                assert sha(native_source) == repair['output']['sha256']
                refs = repair['references']
                for ref in refs:
                    assert sha(Path(ref['path'])) == ref['sha256']
                im = Image.open(native_source).convert('RGBA')
                tails = clear_tail(im)
                bbox = im.getchannel('A').getbbox()
                im = im.crop(bbox)
                scale = min(1.0, 700/im.height, 700/im.width)
                size = (round(im.width*scale), round(im.height*scale))
                im = im.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA')
                tails += clear_tail(im)
                final = Image.new('RGBA', (788, 788))
                position = ((788-im.width)//2, 750-im.height)
                final.alpha_composite(im, position)
                operation = {'type': 'Corrected native tight crop, premultiplied-alpha Lanczos downsample and transparent registration',
                             'nativeVisibleBox': list(bbox), 'scale': scale, 'paste': list(position),
                             'oldEightToothAtlasVersionNotSelected': True, 'nineToothCountActuallyReviewed': True}
            else:
                box = (col*724, 0, (col+1)*724, 724)
                im = atlas.crop(box)
                tails = clear_tail(im)
                final = Image.new('RGBA', (788, 788))
                final.alpha_composite(im, (32, 32))
                operation = {'type': 'Native-pixel rectangular extraction, 32px transparent padding; no resampling or repaint', 'cropBox': list(box)}
            out = folder/(ident+'-candidate.png')
            final.save(out)
            alpha = final.getchannel('A')
            assert alpha.getextrema()[0] == 0 and alpha.getextrema()[1] > 240
            assert max(alpha.crop(box).getextrema()[1] for box in [(0,0,788,1),(0,787,788,788),(0,0,1,788),(787,0,788,788)]) == 0
            rows.append({'id': ident, 'name': name, 'novelGroup': group, 'file': str(out), 'relativeFile': out.relative_to(ROOT).as_posix(),
                         'sha256': sha(out), 'size': [788, 788], 'mode': 'RGBA', 'alphaRange': list(alpha.getextrema()),
                         'visibleBounds': list(alpha.getbbox()), 'alphaOneTailPixelsCleared': tails,
                         'nativeSource': str(native_source), 'nativeSha256': sha(native_source),
                         'nativeGenerationRecord': str(record), 'nativeGenerationRecordSha256': sha(record),
                         'actualReferenceImagesForLastNativeAICall': refs, 'normalization': operation,
                         'technicalChecksPassed': True, 'userVisualAccepted': False, 'inExistingRuntime242': False})

    old = read(ROOT.parent/'classic-heroes-v1-20261129/candidate-manifest.json')
    prior = []
    for ident, row in zip(['guan-yu', 'wu-song', 'sun-wukong'], old['assets']):
        p = Path(row['file'])
        assert sha(p) == row['sha256']
        prior.append(dict(row, id=ident, byteIdenticalReuse=True, relativeFile='../classic-heroes-v1-20261129/'+p.name))
    manifest = {'createdAtUtc': datetime.now(timezone.utc).isoformat(), 'scope': '9 new static classic-character candidates plus3 existing byte-identical candidates',
                'newCount': 9, 'reusedCount': 3, 'combinedCount': 12, 'newActualAICallsCompleted': 4,
                'requestedModelQualityNotReturned': True, 'actualModel': None, 'actualQuality': None,
                'allNewUseActuallyOpenedMatchingImageInputs': True, 'newAssets': rows, 'existingAssets': prior,
                'groupVisualReviews': group_reviews, 'pictureCandidateProductionComplete': True,
                'allCharactersFromThreeNovelsComplete': False, 'allUserVisualAccepted': False,
                'existingRuntime242OrFrozenUiChanged': False, 'notAnAnimationOrGameIntegrationClaim': True}
    write(ROOT/'candidate-manifest.json', manifest)
    with (ROOT/'candidate-files.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, ['id','name','novelGroup','file','sha256','size','actualReferenceImagesForLastNativeAICall'])
        writer.writeheader()
        for row in rows:
            writer.writerow({key: json.dumps(row[key], ensure_ascii=False) if isinstance(row[key], (list,dict)) else row[key] for key in writer.fieldnames})

    lines = ['# 三国、水浒、西游记人物 · 第二批道家Q版原画', '',
             '本轮实际新增9人，连同上一批关羽、武松、孙悟空共12人。均为独立透明静态人物候选，待用户目验；不替换原11身份，不自动并入242运行ID，不称三部小说的全部人物或完整动作套组已制作。', '',
             '三张分组母图各实际附入已确认同类英雄参考；猪八戒原稿只有8个耙齿，已追加一次真正附图AI编辑修成9齿，原稿及修正输入保留为追溯，未当最终采用。4次真实内置调用的prompt、完整参数、实际参考、时间、原生文件和SHA均保存；实际模型与质量未披露，记录null。', '',
             '当前9张导出均788×788真实RGBA；8张为原生像素切片加32px透明留白，猪八戒从1254²修正原图按预乘Alpha缩小注册。Alpha<=1数值尾值清零已记录。原生三人图实际2172×724，不把提示词里的3072×1024当实际输出。', '',
             '## 逐张成图与实际参考', '']
    for group in GROUPS:
        gen = read(ROOT/group/'generation.json')
        lines += [f'### {group} 原生母图', '', f'成图：`{ROOT/group/"native.png"}`；SHA `{gen["output"]["sha256"]}`。',
                  f'- 实际参考图：`{gen["references"][0]["path"]}`：{gen["references"][0]["purpose"]}。',
                  '- 检查：实际打开浅深底，三身份、服装与持物可分，竖切间隙和强轮廓边界检查通过。西游母图中的8齿猪八戒已被独立修正版替换。', '']
    for row in rows:
        lines += ['### '+row['name'], '', f'成图：`{row["file"]}`；SHA `{row["sha256"]}`。',
                  '参考图（最后一次原生AI调用中真正附入；本PNG为技术派生，不是另一次调用）：']
        for ref in row['actualReferenceImagesForLastNativeAICall']:
            lines.append(f'- `{ref["path"]}`：{ref["purpose"]}。')
        if row['id'] == 'zhu-bajie':
            lines += [f'- 祖先风格参考（上一调用，非本次同时输入）：`{ART/"candidates/reference-refresh-all-20261128/ui-environment/21-hero-roster.png"}`：本项目已确认的Q版比例和玉绿象牙暖金色材。',
                      f'- 修正原生成图：`{ROOT/"journey-west/zhu-bajie-nine-teeth-native.png"}`；已实际显示并数清9齿。']
        lines += ['- 检查：解码、尺寸、真实透明、四边留白、原生来源及SHA通过；身份/衣饰/脚/兵器在浅深底实际审片。用户视觉采用待确认。', '']
    lines += ['## 上一批三人：按字节复用', '', '不是本轮新增的3次生图，来源继续见 ../classic-heroes-v1-20261129/README.md。', '']
    for row in prior:
        lines += [f'- {row["name"]}：`{row["file"]}`；实际最后AI输入 `{row["actualInputForLastAICall"]}`，锁定原三名身份并拉开间距；祖先风格输入 `{row["ancestralStyleInputForFirstAICall"]}`。当前文件SHA保持原样。']
    lines += ['', '查看：index.html；浅深底12人总览：overview-12.jpg。所有原图/参考图都来自本项目选定输入；未使用三国志11或任何现成游戏影视角色图。', '']
    (ROOT/'README.md').write_text('\n'.join(lines).rstrip()+'\n', encoding='utf-8', newline='\n')

    byid = {r['id']: r for r in rows+prior}
    order = [['guan-yu','zhuge-liang','zhao-yun','zhang-fei'], ['wu-song','lin-chong','lu-zhishen','hu-sanniang'], ['sun-wukong','tang-sanzang','zhu-bajie','sha-wujing']]
    font = ImageFont.truetype(str(ART/'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'), 22)
    canvas = Image.new('RGB', (1056, 1032), (245,240,226))
    draw = ImageDraw.Draw(canvas)
    for rowindex, group in enumerate(order):
        for col, ident in enumerate(group):
            row = byid[ident]
            image = Image.open(row['file']).convert('RGBA')
            image.thumbnail((250,280), Image.Resampling.LANCZOS)
            x,y = col*264, rowindex*344
            canvas.paste(image, (x+(264-image.width)//2,y+12), image)
            draw.text((x+132,y+304), row['name'], font=font, fill=(27,75,61), anchor='mm')
    canvas.save(ROOT/'overview-12.jpg', quality=93)
    print(json.dumps({'newCandidates':9, 'totalCandidates':12, 'actualCalls':4, 'newImages':len(rows), 'allTechnicalChecksPassed':True}, ensure_ascii=False))


if __name__ == '__main__':
    main()
