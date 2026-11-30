"""Representative label QA; not a substitute for all 131-screen real-ink checks."""
from pathlib import Path
import hashlib,json
from PIL import Image,ImageDraw,ImageFont,ImageChops

ROOT=Path(__file__).resolve().parent
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    manifest=ROOT/'assets.json';data=json.loads(manifest.read_text(encoding='utf-8'))
    font_path=Path('C:/Windows/Fonts/msyh.ttc')
    font=ImageFont.truetype(str(font_path),24)
    caption=ImageFont.truetype(str(font_path),18)
    canvas=Image.new('RGB',(1020,900))
    entries=[]
    for panel,bg in enumerate([(244,239,224),(24,43,39)]):
        ImageDraw.Draw(canvas).rectangle((0,panel*450,1019,panel*450+449),fill=bg)
        for col,kind in enumerate(['primary','secondary']):
            for i,state in enumerate(['normal','pressed','disabled']):
                row=next(x for x in data['assets'] if x['id'].startswith('assets/common/') and x['kind']==kind and x['state']==state)
                im=Image.open(row['file']).convert('RGBA')
                mask=Image.open(row['decorationMaskFile']).getchannel('A')
                label='暂无可用' if state=='disabled' else '开始修行' if kind=='primary' else '查看详情'
                ink=Image.new('L',im.size)
                pos=(im.width/2,im.height/2)
                ImageDraw.Draw(ink).text(pos,label,font=font,anchor='mm',fill=255)
                hit=ImageChops.multiply(ink,mask)
                overlap=hit.point(lambda v:255 if v>1 else 0).histogram()[255]
                assert overlap==0
                color=(245,237,209,255) if kind=='primary' and state!='disabled' else (30,66,48,255)
                ImageDraw.Draw(im).text(pos,label,font=font,anchor='mm',fill=color)
                x=col*510+18;y=panel*450+i*145+38
                canvas.paste(im,(x,y),im)
                ImageDraw.Draw(canvas).text((x,panel*450+i*145+9),kind+' / '+state,font=caption,fill=(24,65,52) if panel==0 else (245,235,208))
                if panel==0:
                    bbox=ink.getbbox()
                    entries.append({'id':row['id'],'file':row['file'],'sha256':row['sha256'],'label':label,'fontFile':str(font_path),'fontSize':24,'actualInkBounds':list(bbox),'newDecoratedEndMaskOverlapPixels':overlap,'maskFile':row['decorationMaskFile'],'maskSha256':row['decorationMaskSha256'],'minimumCenterWidth':row['minimumCenterWidthAtNativeCanvas'],'actualInkWidth':bbox[2]-bbox[0]})
    out=ROOT/'buttons-six-states-with-labels-light-dark.jpg';canvas.save(out,quality=95)
    qa={'schemaVersion':1,'status':'representative-label-check-passed','manifestFile':str(manifest),'manifestSha256':sha(manifest),'checks':entries,'allSixStateRepresentativeInkChecksPassed':True,'representsAll131Screens':False,'previewFile':str(out),'previewSha256':sha(out),'fontBinaryCopied':False,'note':'实际输出尺寸、四字24px代表文字与新端饰真实alpha不相交。全131页所有真实字符串/字号/绘制border仍由重放器逐实例检查，不据样例夸大。'}
    (ROOT/'representative-label-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({'representativeSixPassed':True,'overlapPixels':[x['newDecoratedEndMaskOverlapPixels'] for x in entries],'preview':str(out)},ensure_ascii=False))

if __name__=='__main__':main()
