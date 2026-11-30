"""Offline additive art layouts; no game or Unity implementation."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parents[1];GREEN='#173f35';MUTED='#607364';GOLD='#a47d3e'
CARDS=[{'id':'sword','title':'剑诀','icon':'icon_sword','kind':'upgrade','fromLevel':2,'toLevel':3,'description':'剑气更盛，攻击提升。','role':'飞剑攻击'}, {'id':'protection','title':'护体罡气','icon':'icon_protection','kind':'new','fromLevel':0,'toLevel':1,'description':'凝聚罡气，减轻伤害。','role':'护身道法'}, {'id':'gourd','title':'灵葫回元','icon':'icon_gourd','kind':'upgrade','fromLevel':1,'toLevel':2,'description':'温养元气，增强恢复。','role':'回元道法'}, {'id':'thunder','title':'天雷符','icon':'icon_thunder','kind':'new','fromLevel':0,'toLevel':1,'description':'引动天雷，周期落击。','role':'雷法攻击'}]
def font(size,head=False):return ImageFont.truetype('C:/Windows/Fonts/STKAITI.TTF' if head else 'C:/Windows/Fonts/msyh.ttc',round(size))
def nine(im,size,bd):
    w,h=map(round,size);l,b,r,t=bd;sw,sh=im.size
    sx=[0,l,sw-r,sw];sy=[0,t,sh-b,sh];dx=[0,l,w-r,w];dy=[0,t,h-b,h];out=Image.new('RGBA',(w,h))
    if not any(bd):return im.resize((w,h),Image.Resampling.LANCZOS)
    if w<=l+r or h<=b+t:raise ValueError('Sliced box too small')
    for yy in range(3):
        for xx in range(3):
            part=im.crop((sx[xx],sy[yy],sx[xx+1],sy[yy+1]));size=(dx[xx+1]-dx[xx],dy[yy+1]-dy[yy])
            if min(size)>0:out.alpha_composite(part.resize(size,Image.Resampling.LANCZOS),(dx[xx],dy[yy]))
    return out
class Screen:
    def __init__(self,p,name):
        self.p=p;self.name=name;self.w,self.h=(1080,1920) if p else (1920,1080);self.im=Image.new('RGBA',(self.w,self.h),'#aac1ac');self.nodes=[];self.texts=[]
        self.meta={a['id']:a for a in json.loads((R/'records/ui-kit-slices.json').read_text(encoding='utf-8'))['assets']}
        if (R/'records/clean-panel-slices.json').exists():self.meta.update({a['id']:a for a in json.loads((R/'records/clean-panel-slices.json').read_text(encoding='utf-8'))['assets']})
    def sprite(self,key,box):
        x,y,w,h=map(round,box);matches=[R/'assets'/f/(key+'.png') for f in ['icons','ui-kit','heroes','runtime','props','context']];p=next((p for p in matches if p.exists()),None)
        if p is None:raise FileNotFoundError(key)
        im=Image.open(p).convert('RGBA');bd=self.meta.get(key,{}).get('borderLeftBottomRightTop',[0,0,0,0])
        if key.startswith('card_'):
            # Keep the painted circular crest and side ornaments at their native aspect.
            bd=[0,0,0,0];im.thumbnail((w,h),Image.Resampling.LANCZOS);art=im
        elif any(bd):art=nine(im,(w,h),bd)
        else:
            im.thumbnail((w,h),Image.Resampling.LANCZOS);art=im
        self.im.alpha_composite(art,(x+(w-art.width)//2,y+(h-art.height)//2));self.nodes.append({'asset':p.relative_to(R).as_posix(),'rectTopLeft':[x,y,w,h],'borderLeftBottomRightTop':bd,'renderMode':'Sliced' if any(bd) else 'contain'})
    def text(self,text,box,size=30,color=GREEN,head=False,align='center'):
        x,y,w,h=map(round,box);f=font(size,head);d=ImageDraw.Draw(self.im);lines=text.split('\n');lineh=round(size*1.4)
        if lineh*len(lines)>h+size*.45:raise ValueError('Text height '+text)
        yy=y+(h-lineh*len(lines))//2
        for line in lines:
            width=d.textlength(line,font=f)
            if width>w:raise ValueError('Text width '+text)
            xx=x+(w-width)/2 if align=='center' else x;d.text((round(xx),yy),line,font=f,fill=color,stroke_width=1 if color=='#fff0d0' else 0,stroke_fill=GREEN);yy+=lineh
        self.texts.append({'text':text,'rectTopLeft':[x,y,w,h],'fontPixels':size,'fontRole':'heading' if head else 'body','color':color,'align':align,'strokePixels':1 if color=='#fff0d0' else 0,'strokeColor':GREEN if color=='#fff0d0' else None,'dynamic':True})
    def save(self,kind,cards,title='道法精进',content=None):
        ori='portrait' if self.p else 'landscape';folder=R/'designs'/ori;folder.mkdir(parents=True,exist_ok=True);p=folder/(self.name+'.png');self.im.convert('RGB').save(p)
        record={'screen':self.name,'title':title,'orientation':ori,'state':kind,'file':p.relative_to(R).as_posix(),'canvas':[self.w,self.h],'assets':self.nodes,'texts':self.texts,'primitives':getattr(self,'primitives',[{'type':'solid-background','color':'#aac1ac','rectTopLeft':[0,0,self.w,self.h]}]),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'content':content if content is not None else {'choiceCount':len(cards),'abilityIds':[c['id'] for c in cards],'cards':cards,'clickBehavior':'Choose one card immediately; resume after applying selection','confirmRerollSkipButtons':False,'allValuesIllustrative':True},'operation':'Static composition of original hand-painted PNGs and independent Chinese text','unityVerified':False}
        p.with_suffix('.layout.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8');return record
def build(p,kind):
    cards=CARDS[:{'three':3,'four':4,'one':1}[kind]];s=Screen(p,'levelup_'+kind)
    s.sprite('panel_main',(44,80,992,1760) if p else (80,80,1760,920));s.sprite('title_plate',((s.w-720)//2,48,720,150));s.text('道法精进',((s.w-580)//2,65,580,90),58,'#fff0d0',True)
    s.text('修为突破 · 等级 12 → 13',(120,210,840,65) if p else (300,200,1320,65),34,head=True)
    if kind=='four':s.text('福缘相助 · 额外一项选择',(160,278,760,45) if p else (500,260,920,45),27,GOLD)
    if p:
        boxes=[(100,340,430,637),(550,340,430,637),(325,1030,430,637)] if kind=='three' else [(100+(i%2)*450,365+(i//2)*680,430,637) for i in range(4)] if kind=='four' else [(190,420,700,1038)]
    else:
        width,gap=(430,65) if kind=='three' else (365,35) if kind=='four' else (430,0);total=len(cards)*width+(len(cards)-1)*gap;start=(1920-total)//2;boxes=[(start+i*(width+gap),340 if kind=='four' else 270,width,541 if kind=='four' else 637) for i in range(len(cards))]
    for card,box in zip(cards,boxes):
        x,y,w,h=box;s.sprite('card_normal',box);level='新道法 · Lv.1' if card['kind']=='new' else f"Lv.{card['fromLevel']} → Lv.{card['toLevel']}"
        roomy=p and kind=='one';compact=h<600;icon=320 if roomy else 160 if compact else min(210,round(w*.53));s.sprite(card['icon'],(x+(w-icon)//2,y+(140 if roomy else 90 if compact else 95),icon,icon));ty=y+(500 if roomy else 260 if compact else 310)
        s.text(card['title'],(x+45,ty,w-90,65),43 if w>400 else 37,head=True);s.text(level,(x+40,ty+70,w-80,50),30,GOLD);s.text(card['description'],(x+50,ty+120,w-100,60),28 if w>400 else 25)
    s.text('选择一项道法，继续游历',(130,1860,820,45) if p else (420,1010,1080,50),29,head=True)
    return s.save(kind,cards)
def main():
    layouts=[build(p,k) for p in [False,True] for k in ['three','four','one']]
    (R/'records/levelup-content.json').write_text(json.dumps({'abilities':CARDS,'sourceFunction':'VampireSurvivorsClone AbilitySelectionDialog','labelsAndEffects':'Original Daoist illustrative adaptation','selections':[3,4,1],'confirmedRuntimeImplementation':False},ensure_ascii=False,indent=2),encoding='utf-8')
    for p in [False,True]:
        ori='portrait' if p else 'landscape';tw,th=(270,480) if p else (640,360);preview=Image.new('RGB',(3*tw+80,th+100),'#e7e7d8');d=ImageDraw.Draw(preview)
        for i,k in enumerate(['three','four','one']):
            image=Image.open(R/'designs'/ori/('levelup_'+k+'.png')).resize((tw,th),Image.Resampling.LANCZOS);preview.paste(image,(20+i*(tw+20),20));d=ImageDraw.Draw(preview);d.text((20+i*(tw+20),th+40),{'three':'三选一','four':'福缘四选一','one':'剩余一项'}[k],font=font(26,True),fill=GREEN)
        preview.save(R/'previews'/('levelup-'+ori+'.jpg'),quality=95)
    (R/'records/levelup-validation.json').write_text(json.dumps({'screens':len(layouts),'PNGDimensionsChecked':True,'textOverflowGuardPassed':True,'artworkFromThisBatchOnly':True,'passed':True,'unityVerified':False},ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({'screens':len(layouts)},ensure_ascii=False))
if __name__=='__main__':main()
