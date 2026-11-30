"""Faithful, labelled QA thumbnails of every final screen; never repaint art."""
from pathlib import Path
import hashlib,json,math
from PIL import Image,ImageDraw,ImageFont

V=Path(__file__).resolve().parents[1]


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def main():
    report=V/'render-report-spring.json';data=json.loads(report.read_text(encoding='utf-8-sig'))
    assert data['passed'] and len(data['outputs'])==131
    font=ImageFont.truetype(str(V.parent/'assets/fonts/noto-cjk-sc/NotoSansCJKsc-Regular.otf'),15)
    dest=V/'previews';dest.mkdir(parents=True,exist_ok=True);sheets=[]
    for offset in range(0,131,24):
        rows=data['outputs'][offset:offset+24];height=math.ceil(len(rows)/4)*320+48
        canvas=Image.new('RGB',(1600,height),'#eee7d7');draw=ImageDraw.Draw(canvas)
        draw.text((14,10),f'春节UI · {offset+1:03d}–{offset+len(rows):03d} / 131 · 布局全量审图',font=font,fill='#244b43')
        for i,row in enumerate(rows):
            p=Path(row['file']);assert sha(p)==row['sha256']
            with Image.open(p) as im:
                im=im.convert('RGB');im.thumbnail((390,275),Image.Resampling.LANCZOS)
                x=(i%4)*400+(400-im.width)//2;y=(i//4)*320+45+(275-im.height)//2
                canvas.paste(im,(x,y))
            label=f'{offset+i+1:03d} {row["screen"]} {row["orientation"]}'
            draw.text(((i%4)*400+8,(i//4)*320+323),label,font=font,fill='#244b43')
        p=dest/f'ui-contact-{offset//24+1:02d}.jpg';canvas.save(p,quality=93,subsampling=0)
        sheets.append({'file':str(p),'sha256':sha(p),'sourceScreens':[{'file':r['file'],'sha256':r['sha256']} for r in rows]})
    selected=[]
    for row in data['outputs']:
        if (row['group']=='preserved' and row['screen'] in ['01-main','04-inventory','06-pause']) or (row['group']=='functional' and ('buyable' in row['screen'] or 'hud' in row['screen'] or 'results_win' in row['screen'])):
            p=Path(row['file']);destp=dest/f'{row["group"]}-{row["orientation"]}-{row["screen"]}.jpg'
            with Image.open(p) as im:
                im=im.convert('RGB');im.thumbnail((1200,1100),Image.Resampling.LANCZOS);im.save(destp,quality=95,subsampling=0)
            selected.append({'file':str(destp),'sha256':sha(destp),'sourceFile':str(p),'sourceSha256':row['sha256']})
    result={'sourceReport':str(report),'sourceReportSha256':sha(report),'uiCount':131,'allThumbnailsFaithful':True,
            'notReferenceInputsToAIGeneration':True,'rootActuallyViewed':False,'sheets':sheets,'representatives':selected}
    (dest/'visual-review-index.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'sheets':len(sheets),'representedScreens':131,'representatives':len(selected)}))


if __name__=='__main__':main()
