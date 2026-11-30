"""Base art composition library. Rebuild all deliverables with complete_all_art.py."""
from pathlib import Path
import json, hashlib, math
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'designs'; PRE=ROOT/'previews'; REC=ROOT/'records'
GREEN='#153e34'; MUTED='#627163'; GOLD='#ae8647'; CREAM='#fff2d0'; RED='#a84c3f'
FONT=Path('C:/Windows/Fonts/msyh.ttc'); HEAD=Path('C:/Windows/Fonts/STKAITI.TTF')
ASSETS={}; META={}; LAYOUTS=[]

def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def auxiliary_assets():
    # Elementary alpha masks/selection geometry, not hand-painted art or AI output.
    folder=ROOT/'assets'/'common'; folder.mkdir(parents=True,exist_ok=True)
    recipes=[]
    for key,size,kind in [('overlay_dim',(16,16),'uniform dark translucent quad'),('cooldown_mask',(128,128),'rounded dark translucent quad'),('slot_selection',(128,128),'warm gold rounded selection stroke')]:
        im=Image.new('RGBA',size,(0,0,0,0)); d=ImageDraw.Draw(im)
        if key=='overlay_dim': d.rectangle((0,0,15,15),fill=(14,36,31,255))
        elif key=='cooldown_mask': d.rounded_rectangle((0,0,127,127),radius=16,fill=(15,40,34,150))
        else: d.rounded_rectangle((3,3,124,124),radius=18,outline='#d9ad54',width=5)
        path=folder/(key+'.png'); im.save(path)
        recipes.append({'id':key,'file':str(path.relative_to(ROOT)).replace('\\','/'),'width':size[0],'height':size[1],'sha256':digest(path),'operation':'procedural_ui_mask_or_outline','recipe':kind,'notAIGenerated':True,'source':'source/compose_ui.py#auxiliary_assets','borderLeftBottomRightTop':[20,20,20,20] if key=='slot_selection' else [16,16,16,16] if key=='cooldown_mask' else [0,0,0,0],'pivot':[.5,.5],'usage':'UI mask/selection; preserve alpha. overlay_dim opacity is set per instance.'})
    (REC/'ui-auxiliary-assets.json').write_text(json.dumps({'assets':recipes},ensure_ascii=False,indent=2),encoding='utf-8')
def load_assets():
    global ASSETS, META
    ASSETS.clear()
    for folder in ('common','icons','characters','backgrounds'):
        for p in (ROOT/'assets'/folder).glob('*.png'): ASSETS[p.stem]=p
    for p in (ROOT/'assets'/'monsters').rglob('*.png'):
        if p.stem in ASSETS: raise ValueError('Duplicate asset id: '+p.stem)
        ASSETS[p.stem]=p
    required=['panel_main','title_plate','button_primary','button_secondary','hero_demo','bg_courtyard_landscape','bg_courtyard_portrait']
    missing=[k for k in required if k not in ASSETS]
    if missing: raise RuntimeError('Awaiting production assets: '+', '.join(missing))
    source=json.loads((REC/'reused-assets.json').read_text(encoding='utf-8-sig'))
    META={a['id']:a for a in source['assets']}

def font(sz, heading=False): return ImageFont.truetype(str(HEAD if heading else FONT), round(sz))
def opened(key): return Image.open(ASSETS[key]).convert('RGBA')
def nine(src,size,border):
    w,h=map(round,size); l,b,r,t=map(round,border); sw,sh=src.size
    if not any(border): return src.resize((w,h),Image.Resampling.LANCZOS)
    # Corners retain their pixel dimensions; stretch only the nine designated cells.
    if w<l+r or h<t+b: raise ValueError(f'Nine-slice target too small: {size} {border}')
    out=Image.new('RGBA',(w,h))
    sx=[0,l,sw-r,sw]; sy=[0,t,sh-b,sh]; dx=[0,l,w-r,w]; dy=[0,t,h-b,h]
    for yy in range(3):
        for xx in range(3):
            part=src.crop((sx[xx],sy[yy],sx[xx+1],sy[yy+1]))
            target=(dx[xx+1]-dx[xx],dy[yy+1]-dy[yy])
            if min(target)>0:
                if part.size!=target: part=part.resize(target,Image.Resampling.LANCZOS)
                out.alpha_composite(part,(dx[xx],dy[yy]))
    return out

class Screen:
    def __init__(self,name,title,portrait=False,shade=0):
        self.name=name; self.title=title; self.portrait=portrait
        self.w,self.h=(1080,1920) if portrait else (1920,1080)
        bg=opened('bg_courtyard_portrait' if portrait else 'bg_courtyard_landscape')
        self.im=ImageOps.fit(bg,(self.w,self.h),Image.Resampling.LANCZOS)
        self.nodes=[{'asset':str(ASSETS['bg_courtyard_portrait' if portrait else 'bg_courtyard_landscape'].relative_to(ROOT)).replace('\\','/'),'rectTopLeft':[0,0,self.w,self.h],'renderMode':'cover','sourceNativeSize':list(bg.size),'resampling':'Lanczos; display adaptation, not native detail'}]; self.text_boxes=[]
        if shade: self.sprite('overlay_dim',(0,0,self.w,self.h),mode='stretch',opacity=shade)
    def sprite(self,key,box,mode='contain',border=None,opacity=255):
        if key not in ASSETS: raise KeyError(key)
        x,y,w,h=map(round,box); src=opened(key)
        if border is not None:
            border=META.get(key,{}).get('borderLeftBottomRightTop',border)
            art=nine(src,(w,h),border)
        elif mode=='cover': art=ImageOps.fit(src,(w,h),Image.Resampling.LANCZOS)
        elif mode=='stretch': art=src.resize((w,h),Image.Resampling.NEAREST)
        else: art=ImageOps.contain(src,(w,h),Image.Resampling.LANCZOS)
        if opacity<255: art.putalpha(art.getchannel('A').point(lambda v: v*opacity//255))
        ax=x+(w-art.width)//2; ay=y+(h-art.height)//2
        self.im.alpha_composite(art,(ax,ay))
        self.nodes.append({'asset':str(ASSETS[key].relative_to(ROOT)).replace('\\','/'),'rectTopLeft':[x,y,w,h],'renderMode':'sliced' if border else mode,'borderLeftBottomRightTop':border,'alpha':opacity})
    def text(self,text,box,size=28,color=GREEN,heading=False,align='left',valign='center',stroke=None):
        x,y,w,h=map(round,box); f=font(size,heading); d=ImageDraw.Draw(self.im)
        lines=str(text).split('\n'); step=round(size*1.45); total=step*len(lines)
        if stroke is None: stroke=1 if color==CREAM else 0
        if total>h+size*.5: raise ValueError(f'Text height overflow {self.name}: {text}')
        yy=y+(h-total)//2 if valign=='center' else y
        for line in lines:
            length=d.textlength(line,font=f)
            if length>w: raise ValueError(f'Text width overflow {self.name}: {text} {length}>{w}')
            xx=x+(w-length)/2 if align=='center' else x+w-length if align=='right' else x
            d.text((round(xx),yy),line,font=f,fill=color,stroke_width=stroke,stroke_fill=GREEN)
            yy+=step
        self.text_boxes.append({'text':str(text),'rectTopLeft':[x,y,w,h],'fontPixels':size,'fontRole':'heading' if heading else 'body','color':color,'align':align,'strokePixels':stroke,'strokeColor':GREEN if stroke else None,'dynamic':True})
    def line(self,xy,color=GOLD,width=2): ImageDraw.Draw(self.im).line(xy,fill=color,width=width)
    def panel(self,box): self.sprite('panel_main',box,border=[76,79,76,79])
    def card(self,box):
        key='card_paper' if 'card_paper' in ASSETS else 'stat_field'
        src=opened(key); border=[18,18,18,18] if min(src.size)>60 else [10,10,10,10]
        self.sprite(key,box,border=border)
    def titlebar(self,label=None):
        w=690 if not self.portrait else 650; x=(self.w-w)//2
        self.sprite('title_plate',(x,30,w,128))
        self.text(label or self.title,(x+80,50,w-160,80),57,CREAM,True,'center')
        self.sprite('close',(self.w-164,72,76,76))
    def button(self,label,box,kind='primary',state='normal'):
        base='button_'+kind; key=base+('_'+state if state!='normal' and base+'_'+state in ASSETS else '')
        bd=[66,30,66,30] if kind=='primary' else [30,27,30,27]
        self.sprite(key,box,border=bd)
        x,y,w,h=box
        self.text(label,(x+25,y+8,w-50,h-10),32,CREAM if kind=='primary' and state!='disabled' else GREEN,True,'center')
    def tabs(self,labels,box,selected=0):
        x,y,w,h=box; cw=(w-12*(len(labels)-1))/len(labels)
        for i,label in enumerate(labels):
            key='button_primary' if i==selected else 'button_secondary'
            self.sprite(key,(x+i*(cw+12),y,cw,h),border=[30,24,30,24])
            self.text(label,(x+i*(cw+12)+8,y+4,cw-16,h-4),29,CREAM if i==selected else GREEN,True,'center')
    def icon(self,key,box): self.sprite(key,box)
    def hero(self,box): self.sprite('hero_demo',box)
    def badge(self,text,box,key='badge_taiji'):
        x,y,w,h=box; self.card(box); self.sprite(key,(x+14,y+10,h-20,h-20))
        self.text(text,(x+h+2,y+3,w-h-15,h-4),25)
    def bar(self,box,fraction,color,label=None):
        x,y,w,h=map(round,box)
        self.sprite('slider_track',(x,y,w,h),border=[7,7,7,7])
        self.sprite('slider_fill',(x,y,max(14,round(w*fraction)),h),border=[7,7,7,7])
        if label: self.text(label,(x,y,w,h),22,CREAM,align='center',stroke=2)
    def save(self,state='normal'):
        direction='portrait' if self.portrait else 'landscape'
        folder=OUT/direction; folder.mkdir(parents=True,exist_ok=True)
        path=folder/f'{self.name}.png'; self.im.convert('RGB').save(path)
        record={'screen':self.name,'title':self.title,'orientation':direction,'state':state,'file':str(path.relative_to(ROOT)).replace('\\','/'),'canvas':[self.w,self.h],'operation':'static_composition','notNativeGeneratedScreen':True,'assets':self.nodes,'texts':self.text_boxes,'sha256':digest(path),'coordinateOrigin':'top-left','sampleData':True,'unityValidated':False}
        (folder/f'{self.name}.layout.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
        for node in self.nodes:
            x,y,w,h=node['rectTopLeft']
            if min(x,y)<0 or x+w>self.w or y+h>self.h: raise ValueError(f'Asset bounds {self.name}: {node}')
        LAYOUTS.append(record); return self

def shell(name,title,p,shade=55):
    s=Screen(name,title,p,shade); s.panel((50,102,980,1758) if p else (90,100,1740,918)); s.titlebar(); return s

def main(p):
    s=Screen('01-main','游历',p,8)
    s.sprite('title_plate',((s.w-650)//2,45,650,130)); s.text('游历',((s.w-500)//2,64,500,90),64,CREAM,True,'center')
    if p:
        s.badge('道友  ·  Lv.12',(70,205,500,96)); s.badge('3,200',(600,205,410,96),'reward_coin_tile')
        s.hero((170,360,740,850)); s.card((90,1210,900,500))
        s.text('山门初启',(160,1250,760,70),49,heading=True,align='center')
        s.text('循着云阶，开启新的游历。',(150,1330,780,60),30,align='center')
        s.button('开始游历',(255,1420,570,110))
        for i,(label,icon) in enumerate([('角色','badge_taiji'),('背包','icon_scroll'),('任务','notice_icon'),('图鉴','mob01_portrait'),('设置','badge_compass')]):
            x=120+i*174; s.sprite(icon,(x+24,1570,100,100)); s.text(label,(x,1665,148,50),29,heading=True,align='center')
        s.text('道家 Q 版 UI  ·  静态美术预览',(100,1800,880,55),24,CREAM,align='center')
    else:
        s.badge('道友  ·  Lv.12',(75,70,370,90)); s.badge('铜钱  3,200',(1460,70,380,90),'reward_coin_tile')
        s.hero((265,250,620,725)); s.panel((1100,300,650,600))
        s.text('山门初启',(1180,365,490,75),49,heading=True,align='center')
        s.text('循着云阶，开启新的游历。',(1170,460,510,60),30,align='center')
        s.button('开始游历',(1175,555,500,110))
        for i,(label,icon) in enumerate([('角色','badge_taiji'),('背包','icon_scroll'),('任务','notice_icon'),('图鉴','mob01_portrait'),('设置','badge_compass')]):
            x=1150+i*110; s.icon(icon,(x+10,710,80,80)); s.text(label,(x,805,100,50),26,heading=True,align='center')
        s.text('道家 Q 版 UI  ·  静态美术预览',(95,995,920,50),24,CREAM)
    return s.save()

def settings(p):
    s=shell('02-settings','设置',p,100)
    if p:
        s.tabs(['声音','画面','操作'],(125,205,830,80)); x=150; w=780; rows=[380,620,860]
    else:
        s.tabs(['声音','画面','操作'],(250,215,1420,75)); x=310; w=1300; rows=[350,500,650]
    for label,value,y in zip(['背景音乐','音效音量','提示音量'],[.72,.85,.60],rows):
        s.text(label,(x,y,w,55),34,heading=True)
        s.sprite('slider_track',(x,y+80,w-90,35),border=[12,10,12,10])
        s.sprite('slider_fill',(x+7,y+86,(w-104)*value,22),border=[8,8,8,8])
        s.sprite('slider_thumb',(x+(w-104)*value-14,y+66,62,62))
        s.text(f'{round(value*100)}%',(x+w-80,y+62,90,60),27,align='right')
    y=1170 if p else 815
    s.text('音量调整即时预览；点击保存后保留。',(x,y,w,70),26,MUTED,align='center')
    if p:
        s.button('恢复默认',(170,1430,740,100),'secondary'); s.button('保存设置',(170,1580,740,110))
    else:
        s.button('恢复默认',(650,900,300,87),'secondary'); s.button('保存设置',(1000,900,300,87))
    return s.save()

def character(p):
    s=shell('03-character','角色',p)
    if p:
        s.tabs(['属性','装备','技能'],(125,205,830,75)); s.text('无名道友 · 道童',(190,300,700,65),39,heading=True,align='center')
        s.hero((285,400,510,690)); slots=[(140,440),(140,640),(140,840),(790,440),(790,640),(790,840)]
        statbox=(120,1130,840,420); sx=165; sy=1200; col=400; row=95
    else:
        s.tabs(['属性','装备','技能'],(260,215,1400,75)); s.text('无名道友 · 道童',(250,310,690,65),39,heading=True,align='center')
        s.hero((390,350,475,570)); slots=[(220,420),(220,590),(220,760),(920,420),(920,590),(920,760)]
        statbox=(1130,350,590,490); sx=1185; sy=420; col=265; row=120
    for (x,y),key in zip(slots,['icon_sword','icon_boots','icon_scroll','icon_talisman','icon_gourd','badge_taiji']):
        s.card((x,y,145,145)); s.icon(key,(x+15,y+15,115,115))
    s.card(statbox)
    for i,(label,value) in enumerate([('等级','12'),('气血','1,280'),('灵力','360'),('攻击','168'),('防御','92'),('身法','105')]):
        x=sx+(i%2)*col; y=sy+(i//2)*row
        s.text(label,(x,y,col-25,40),27,MUTED); s.text(value,(x,y+43,col-25,47),33,heading=True)
    if p:
        s.button('查看外观',(135,1660,380,100),'secondary'); s.button('查看装备',(565,1660,380,100))
    else:
        s.button('查看外观',(1170,890,235,88),'secondary'); s.button('查看装备',(1440,890,235,88))
    return s.save()

def inventory(p,empty=False):
    s=shell('04-inventory-empty' if empty else '04-inventory','背包',p)
    if p:
        s.tabs(['全部','装备','道具','材料'],(115,205,850,75)); gx=142; gy=335; cell=180; gap=25; cols=4; n=12
        detail=(115,1020,850,560); tx=315; ty=1080
    else:
        s.tabs(['全部','装备','道具','材料'],(220,215,950,75)); gx=250; gy=320; cell=125; gap=20; cols=6; n=24
        detail=(1230,310,510,555); tx=1405; ty=355
    icons=['icon_gourd','icon_sword','icon_talisman','icon_scroll','icon_boots','badge_lotus','badge_compass','badge_taiji']
    for i in range(n):
        x=gx+(i%cols)*(cell+gap); y=gy+(i//cols)*(cell+gap)
        s.card((x,y,cell,cell))
        if not empty:
            key=icons[i%len(icons)]; s.icon(key,(x+12,y+10,cell-24,cell-34))
            s.text(str([12,1,5,8,1,3,2,1][i%8]),(x+20,y+cell-42,cell-34,37),22,align='right')
        if i==0 and not empty:
            s.sprite('slot_selection',(x,y,cell,cell),border=[20,20,20,20])
    s.card(detail)
    if empty:
        s.icon('icon_scroll',((s.w-120)//2 if p else 1410,1130 if p else 410,120,120))
        s.text('行囊空空',(150 if p else 1260,1290 if p else 580,780 if p else 450,70),40,heading=True,align='center')
        s.text('游历所得将收纳于此。',(150 if p else 1260,1380 if p else 675,780 if p else 450,60),26,MUTED,align='center')
    else:
        s.icon('icon_gourd',(160 if p else 1280,1080 if p else 360,130,130))
        s.text('回元葫芦',(tx,ty,560 if p else 280,65),41,heading=True)
        s.text('道具  ·  持有 12',(tx,ty+75,560 if p else 280,55),26,MUTED)
        s.text('温润灵葫，蕴养元气。\n使用后恢复部分气血。',(165 if p else 1280,1280 if p else 550,740 if p else 410,145),29)
        s.text('游历途中，可于行囊中使用。',(165 if p else 1280,1480 if p else 735,740 if p else 410,60),23,MUTED)
    if p:
        s.text(('容量 0 / 80' if empty else '容量 24 / 80  ·  第 1 / 2 页  ·  左右滑动翻页'),(140,1615,800,50),26,MUTED)
        s.button('整理',(140,1700,350,100),'secondary'); s.button('使用',(560,1700,380,100),state='disabled' if empty else 'normal')
    else:
        s.text('容量 0 / 80' if empty else '容量 24 / 80',(245,935,600,50),26,MUTED)
        s.button('整理',(850,900,290,88),'secondary'); s.button('使用',(1315,900,330,88),state='disabled' if empty else 'normal')
    return s.save('empty' if empty else 'normal')

def battle(p,save=True,critical=False,hero_box=None):
    s=Screen('05-battle-critical' if critical else '05-battle','战斗 HUD',p,0)
    hp=.15 if critical else .78
    hp_label='气血  192 / 1,280' if critical else '气血  998 / 1,280'
    who='气血危急 · 及时回元' if critical else '无名道友  Lv.12'
    if p:
        s.card((50,70,980,200)); s.icon('badge_taiji',(77,97,125,125)); s.text(who,(225,85,660,50),30,RED if critical else GREEN,heading=True)
        s.bar((225,145,730,43),hp,'#b85645',hp_label); s.bar((225,205,730,34),.67,'#5d9bab','灵力  240 / 360')
        s.card((300,320,480,90)); s.text('山门试炼  ·  02:35',(320,336,440,55),30,heading=True,align='center')
        s.hero(hero_box or (315,690,450,560)); s.button('暂停',(740,450,270,88),'secondary')
        s.icon('portrait_ring',(70,1550,250,250)); s.icon('badge_compass',(125,1605,140,140))
        skillboxes=[(705,1510),(875,1400),(875,1610)]; sz=140
        s.text('拖动移动',(60,1820,290,50),25,CREAM,align='center')
    else:
        s.card((45,45,600,170)); s.icon('badge_taiji',(65,67,115,115)); s.text(who,(195,55,400,50),29,RED if critical else GREEN,heading=True)
        s.bar((195,110,400,40),hp,'#b85645',hp_label); s.bar((195,163,400,34),.67,'#5d9bab','灵力  240 / 360')
        s.card((720,45,490,90)); s.text('山门试炼  ·  02:35',(740,62,450,55),30,heading=True,align='center')
        s.button('暂停',(1590,55,270,88),'secondary'); s.hero(hero_box or (790,375,350,460))
        s.icon('portrait_ring',(90,760,230,230)); s.icon('badge_compass',(143,813,124,124))
        s.text('拖动移动',(55,995,310,45),23,CREAM,align='center'); skillboxes=[(1360,840),(1540,770),(1720,840)]; sz=140
    for i,((x,y),icon) in enumerate(zip(skillboxes,['icon_sword','icon_talisman','icon_gourd'])):
        s.card((x,y,sz,sz)); s.icon(icon,(x+10,y+10,sz-20,sz-30))
        s.text(['剑诀','符术','灵葫'][i],(x,y+sz+4,sz,46),27,CREAM,True,'center')
        if i==1:
            s.sprite('cooldown_mask',(x+8,y+8,sz-16,sz-16),border=[16,16,16,16])
            s.text('3',(x,y+25,sz,70),43,CREAM,align='center')
    return s.save('critical_hp' if critical else 'normal') if save else s

def pause(p):
    s=battle(p,False); s.name='06-pause'; s.title='暂停'; s.sprite('overlay_dim',(0,0,s.w,s.h),mode='stretch',opacity=135)
    box=(140,450,800,1020) if p else (460,205,1000,685); s.panel(box)
    x,y,w,h=box; s.text('暂歇片刻',(x+80,y+55,w-160,90),58,heading=True,align='center')
    s.text('山门试炼',(x+90,y+180,w-180,65),34,heading=True,align='center')
    s.text('游历时间  02:35  ·  道童等级 12',(x+75,y+270,w-150,65),27,MUTED,align='center')
    if p:
        for i,(lab,kind) in enumerate([('继续游历','primary'),('设置','secondary'),('返回主界面','secondary')]): s.button(lab,(x+100,y+400+i*160,w-200,105),kind)
    else:
        s.button('继续游历',(x+270,y+390,460,100))
        s.button('设置',(x+100,y+535,350,90),'secondary'); s.button('返回主界面',(x+550,y+535,350,90),'secondary')
    return s.save('paused')

def results(p):
    s=shell('07-results','游历完成',p,80)
    if p:
        s.hero((365,240,350,440)); s.text('山门试炼',(180,720,720,80),48,heading=True,align='center'); s.text('清风相伴，收获满囊。',(150,820,780,65),29,MUTED,align='center')
        stats_y=960; reward_y=1280; statx=160; statw=760
    else:
        s.hero((235,270,395,570)); s.text('山门试炼',(700,260,950,80),48,heading=True,align='center'); s.text('清风相伴，收获满囊。',(700,345,950,65),29,MUTED,align='center')
        stats_y=430; reward_y=670; statx=730; statw=890
    for i,(lab,val) in enumerate([('游历用时','02:35'),('完成进度','100%'),('获得修为','+ 280')]):
        w=(statw-30)/3; x=statx+i*(w+15); s.card((x,stats_y,w,155)); s.text(lab,(x+10,stats_y+24,w-20,42),25,MUTED,align='center'); s.text(val,(x+10,stats_y+80,w-20,55),35,heading=True,align='center')
    s.text('本次所得',(statx,reward_y-70,statw,60),34,heading=True)
    for i,(icon,label) in enumerate([('reward_coin_tile','铜钱 × 120'),('icon_gourd','灵葫 × 2'),('icon_scroll','残卷 × 1')]):
        w=(statw-40)/3; x=statx+i*(w+20); s.card((x,reward_y,w,175)); s.icon(icon,(x+(w-100)/2,reward_y+10,100,100)); s.text(label,(x+5,reward_y+120,w-10,45),24,align='center')
    if p:
        s.button('返回主界面',(130,1660,385,105),'secondary'); s.button('再次游历',(565,1660,385,105))
    else:
        s.button('返回主界面',(820,900,330,90),'secondary'); s.button('再次游历',(1230,900,330,90))
    return s.save('completed')

def states():
    im=Image.new('RGB',(1600,1120),'#e7e2d2'); d=ImageDraw.Draw(im); d.text((80,40),'控件状态 · 无字底图与动态文字分离',font=font(44,True),fill=GREEN)
    states=['normal','pressed','disabled']; labels=['普通','按下','禁用']; missing=[]
    for row,kind in enumerate(['primary','secondary']):
        d.text((80,160+row*300),'主要按钮' if row==0 else '次要按钮',font=font(33,True),fill=GREEN)
        for i,(st,lab) in enumerate(zip(states,labels)):
            key='button_'+kind+('_'+st if st!='normal' else '')
            if key not in ASSETS: missing.append(key); continue
            art=opened(key); art=ImageOps.contain(art,(400,120),Image.Resampling.LANCZOS); im.paste(art,(220+i*450,220+row*300),art)
            d.text((325+i*450,360+row*300),lab,font=font(29),fill=GREEN)
    d.text((80,830),'页签状态：普通 / 选中',font=font(33,True),fill=GREEN)
    for i,key in enumerate(['tab_vertical_normal','tab_vertical_selected']):
        if key in ASSETS:
            art=opened(key); im.paste(art,(570+i*250,840),art)
    d.text((80,1030),'状态切换画布、Pivot 与可见位置保持一致；Unity 导入待验证。',font=font(25),fill=MUTED)
    if missing: raise RuntimeError('Awaiting generated button states: '+', '.join(missing))
    im.save(PRE/'control-states.png')

def contact():
    # Readable overview; original full screens stay at their declared design canvas.
    for orientation in ['landscape','portrait']:
        files=[OUT/orientation/f'{i:02d}-{name}.png' for i,name in enumerate(['main','settings','character','inventory','battle','pause','results'],1)]
        tw,th=(640,360) if orientation=='landscape' else (270,480)
        cols=2 if orientation=='landscape' else 4; rows=math.ceil(len(files)/cols)
        gap=28; labelh=55; im=Image.new('RGB',(cols*tw+(cols+1)*gap,rows*(th+labelh)+gap),'#eae6d7'); d=ImageDraw.Draw(im)
        names=['主界面','设置','角色','背包','战斗 HUD','暂停','结算']
        for i,p in enumerate(files):
            x=gap+(i%cols)*(tw+gap); y=gap+(i//cols)*(th+labelh)
            thumb=Image.open(p).resize((tw,th),Image.Resampling.LANCZOS); im.paste(thumb,(x,y)); d.text((x,y+th+10),names[i],font=font(25,True),fill=GREEN)
        im.save(PRE/f'overview-{orientation}.jpg',quality=94)

def build():
    auxiliary_assets()
    load_assets()
    for p in [False,True]:
        for fn in [main,settings,character,inventory,battle,pause,results]: fn(p)
        inventory(p,True)
    states(); contact()
    (REC/'screen-layouts.json').write_text(json.dumps({'format':1,'screens':LAYOUTS,'allDataIsIllustrative':True,'unityVerified':False},ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'screens':len(LAYOUTS),'assets':len(ASSETS),'output':str(OUT)},ensure_ascii=False))

if __name__=='__main__': build()
