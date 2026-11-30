"""Additional function-faithful static layouts; never overwrite earlier project UI."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageOps
import json,math
from compose_levelup import Screen,font,GREEN,MUTED,GOLD,R

HEROES=[{'id':'hero_daotong','name':'青云道童','hp':1280,'armor':4,'speed':105,'luck':10,'ability':'剑诀','owned':True}, {'id':'hero_lingyi','name':'清荷灵医','hp':1080,'armor':3,'speed':100,'luck':15,'ability':'灵葫回元','owned':True}, {'id':'hero_leixiu','name':'玄霆道人','hp':1160,'armor':2,'speed':95,'luck':20,'ability':'天雷符','owned':False,'price':800}]
def paper(s,box):s.sprite('panel_small' if min(box[2:])<360 else 'panel_surface',box)
def button(s,label,box,secondary=False,disabled=False):
    s.sprite('button_secondary' if secondary or disabled else 'button_primary',box);x,y,w,h=box
    s.nodes[-1]['interactableSuggested']=not disabled
    s.text(label,(x+20,y+5,w-40,h-10),30,MUTED if disabled else GREEN if secondary else '#fff0d0',True)
def title(s,label):
    s.sprite('panel_main',(44,80,992,1760) if s.p else (80,80,1760,920));s.sprite('title_plate',((s.w-720)//2,48,720,150));s.text(label,((s.w-580)//2,65,580,90),58,'#fff0d0',True)
def background(s):
    key='bg_courtyard_portrait' if s.p else 'bg_courtyard_landscape';p=R/'assets/context'/(key+'.png');im=Image.open(p).convert('RGBA');s.im=ImageOps.fit(im,(s.w,s.h),Image.Resampling.LANCZOS);s.nodes=[{'asset':p.relative_to(R).as_posix(),'rectTopLeft':[0,0,s.w,s.h],'renderMode':'cover','sourceNativeSize':list(im.size),'resampling':'Display adaptation only, not newly generated native detail'}];s.primitives=[]
def primitive(s,kind,box,fill,outline=None,width=2,radius=12):
    target=Image.new('RGBA',s.im.size) if isinstance(fill,tuple) and len(fill)==4 and fill[3]<255 else s.im
    d=ImageDraw.Draw(target);x,y,w,h=map(round,box)
    if kind=='ellipse':d.ellipse((x,y,x+w,y+h),fill=fill,outline=outline,width=width)
    else:d.rounded_rectangle((x,y,x+w,y+h),radius=radius,fill=fill,outline=outline,width=width)
    if target is not s.im:s.im.alpha_composite(target)
    if not hasattr(s,'primitives'):s.primitives=[]
    s.primitives.append({'type':kind,'rectTopLeft':[x,y,w,h],'fill':fill,'outline':outline,'strokePixels':width,'cornerRadius':radius,'operation':'Elementary UI geometry, not AI or hand-painted art'})
def bar(s,box,value,color):
    x,y,w,h=box;primitive(s,'rounded-rect',box,'#264e43','#bd9e60',2,round(h/2));primitive(s,'rounded-rect',(x+4,y+4,max(8,(w-8)*value),h-8),color,None,0,round((h-8)/2))
def hud(p,empty=False):
    s=Screen(p,'survival_hud_empty' if empty else 'survival_hud_normal');background(s)
    if p:
        paper(s,(45,40,990,220));s.text('青云道童 · Lv.12',(95,65,780,55),32,head=True,align='left');s.text('气血 998 / 1,280',(95,125,850,45),25,align='left');bar(s,(95,180,860,35),.78,'#a34d42')
        paper(s,(95,280,890,125));s.text('经验 246 / 400',(135,290,810,42),25,align='left');bar(s,(135,345,810,28),.615,'#5b96a0');paper(s,(95,410,890,100));s.text('02:35  ·  击杀 36  ·  铜钱 128',(135,430,810,55),29,head=True)
        s.sprite('hero_daotong',(315,795,450,580));boxes=[(150,570,245,245),(660,700,245,245),(100,1100,240,240),(700,1100,250,250)];button(s,'暂停',(760,510,240,85),True)
        primitive(s,'ellipse',(70,1580,250,250),'#cbd7c4','#d2b36a',6);primitive(s,'ellipse',(145,1655,100,100),'#729e89','#b7c9b2',3)
        slots=[(715,1430),(885,1430),(715,1610),(885,1610)];s.text('拖动移动',(70,1830,250,45),25,'#fff0d0')
    else:
        paper(s,(35,35,620,220));s.text('青云道童 · Lv.12',(85,55,500,50),30,head=True,align='left');s.text('气血 998 / 1,280',(85,110,500,40),24,align='left');bar(s,(85,160,500,32),.78,'#a34d42');s.text('经验 246 / 400',(85,199,500,36),22,align='left');bar(s,(85,235,500,16),.615,'#5b96a0')
        paper(s,(715,40,675,100));s.text('02:35  ·  击杀 36  ·  铜钱 128',(755,56,595,60),29,head=True);button(s,'暂停',(1580,60,270,85),True)
        s.sprite('hero_daotong',(800,410,340,470));boxes=[(360,335,240,240),(1290,355,260,260),(450,650,230,230),(1180,625,235,235)]
        primitive(s,'ellipse',(80,790,220,220),'#cbd7c4','#d2b36a',6);primitive(s,'ellipse',(145,855,90,90),'#729e89','#b7c9b2',3);s.text('WASD / 摇杆移动',(55,1025,350,40),24,'#fff0d0');slots=[(1190+i*170,855) for i in range(4)]
    for key,box in zip(['orig_mob01_runtime_E','orig_mob02_runtime_E','orig_mob03_runtime_E','orig_mob04_runtime_E'],boxes):s.sprite(key,box)
    items=[('item_bomb','震雷珠',2),('item_magnet','聚灵铃',1),('item_heal','回春果',2),('item_regen','温元丹',2)]
    for i,((key,label,count),(x,y)) in enumerate(zip(items,slots)):
        paper(s,(x,y,140,140));s.sprite(key,(x+20,y+15,100,100))
        if empty:
            primitive(s,'rounded-rect',(x+15,y+10,110,115),(224,228,212,170),None,0,12)
        else:
            primitive(s,'rounded-rect',(x+94,y+98,36,31),'#1d4b3c','#c8ad73',1,7);s.text(str(count),(x+94,y+97,36,31),22,'#fff0d0',True)
        s.text(label,(x-10,y+143,160,38),24,'#fff0d0',True)
    if not p:s.text('Z  /  X  /  C  /  V',(1200,1035,640,35),23,'#fff0d0')
    return s.save('slots_empty' if empty else 'normal',[],title='生存游历',content={'health':[998,1280],'experience':[246,400],'level':12,'kills':36,'coins':128,'elapsed':'02:35','itemIds':[x[0] for x in items],'itemCounts':[0,0,0,0] if empty else [2,1,2,2],'emptySlotCountHidden':empty,'autoAttack':True,'activeSkillButtons':False,'artIsStatic':True,'allValuesIllustrative':True})
def character(p,state):
    s=Screen(p,'character_select_'+state);title(s,'道友出战');selected=0 if state=='owned' else 2;coins=1200 if state=='buyable' else 320
    s.text('铜钱 '+format(coins,','),(140,220,800,55) if p else (1370,210,350,55),30,GOLD,align='right')
    boxes=[(100+i*300,330,280,415) for i in range(3)] if p else [(280+i*480,240,400,593) for i in range(3)]
    for i,(hero,box) in enumerate(zip(HEROES,boxes)):
        x,y,w,h=box;s.sprite('card_selected' if i==selected else 'card_normal',box)
        if p:
            s.sprite(hero['id'],(x+30,y+68,w-60,215));s.text(hero['name'],(x+20,y+260,w-40,50),31,head=True);s.text('已拥有' if hero['owned'] else '待解锁',(x+20,y+313,w-40,40),25,GOLD)
        else:
            s.sprite(hero['id'],(x+45,y+88,w-90,285));s.text(hero['name'],(x+25,y+327,w-50,55),39,head=True);s.text(f"气血 {hero['hp']}  ·  护甲 {hero['armor']}\n身法 {hero['speed']}  ·  福缘 {hero['luck']}",(x+30,y+390,w-60,78),24);s.text('初始：'+hero['ability'],(x+30,y+462,w-60,45),26,GOLD)
    chosen=HEROES[selected]
    if p:
        paper(s,(125,835,830,665));s.text(chosen['name'],(185,870,710,65),43,head=True);s.sprite(chosen['id'],(160,975,300,360))
        for j,(k,v) in enumerate([('气血',chosen['hp']),('护甲',chosen['armor']),('身法',chosen['speed']),('福缘',chosen['luck'])]):s.text(f'{k}  {v}',(500,975+j*82,375,55),31,align='left')
        s.text('初始道法：'+chosen['ability'],(180,1370,720,60),30,GOLD)
        footer=(135,1645,350,100);action=(545,1645,400,100)
    else:footer=(470,870,350,85);action=(1030,870,420,85)
    button(s,'返回游历',footer,True)
    label='出发游历' if state=='owned' else '解锁 · 铜钱 800' if state=='buyable' else '铜钱不足'
    button(s,label,action,disabled=state=='insufficient')
    return s.save(state,[],title='道友出战',content={'selectedHeroId':chosen['id'],'walletCoins':coins,'unlockPrice':chosen.get('price'),'state':state,'heroes':HEROES,'unlockAllowed':state=='buyable','dataIllustrative':True,'sourceBehavior':'Choose owned character or buy unowned character when currency is sufficient'})
def results(p,win):
    s=Screen(p,'survival_results_win' if win else 'survival_results_loss');label='试炼告捷' if win else '暂歇再战';title(s,label)
    stats=[('本局铜钱','320' if win else '80'),('击败灵影','268' if win else '96'),('造成伤害','12,840' if win else '4,860'),('受到伤害','782' if win else '1,280')]
    if p:
        s.sprite('hero_daotong',(345,240,390,510));s.text('山门试炼',(180,755,720,65),43,head=True)
        for i,(key,value) in enumerate(stats):
            x=130+(i%2)*430;y=890+(i//2)*245;paper(s,(x,y,390,200));s.text(key,(x+25,y+30,340,55),29,MUTED);s.text(value,(x+25,y+100,340,65),43,head=True)
        button(s,'返回游历',(145,1530,790,100),True);button(s,'再次试炼',(145,1680,790,100))
    else:
        s.sprite('hero_daotong',(220,230,510,660));s.text('山门试炼',(850,225,900,65),43,head=True)
        for i,(key,value) in enumerate(stats):
            x=850+(i%2)*440;y=335+(i//2)*230;paper(s,(x,y,410,190));s.text(key,(x+25,y+25,360,55),29,MUTED);s.text(value,(x+25,y+95,360,65),43,head=True)
        button(s,'返回游历',(850,865,350,90),True);button(s,'再次试炼',(1310,865,350,90))
    return s.save('win' if win else 'loss',[],title=label,content={'outcome':'win' if win else 'loss','statistics':dict(stats),'sourceStatistics':['coins','kills','damageDealt','damageTaken'],'allValuesIllustrative':True})
def locale(p):
    s=Screen(p,'locale_dropdown_open');title(s,'语言设置');x,y,w=(150,420,780) if p else (535,290,850)
    s.text('当前语言',(x,y-100,w,65),35,head=True);button(s,'简体中文',(x,y,w,100),True)
    for i,label in enumerate(['English','简体中文','繁體中文']):
        yy=y+(140 if p else 125)+i*(135 if p else 115);paper(s,(x,yy,w,110));primitive(s,'ellipse',(x+30,yy+34,40,40),'#2c6b51' if i==1 else '#f9f0d5','#ae8b50',2);s.text(label,(x+100,yy+18,w-140,75),34,head=True,align='left')
    s.text('选择语言后立即切换',(x,y+(580 if p else 500),w,65),29,MUTED);button(s,'返回设置',(x,y+(725 if p else 590),w,100 if p else 90),True)
    return s.save('dropdown_open',[],title='语言设置',content={'options':['English','简体中文','繁體中文'],'selected':'简体中文','applyImmediately':True,'saveButtonInvented':False})
def contacts():
    groups={'hud':['survival_hud_normal','survival_hud_empty'],'characters':['character_select_owned','character_select_buyable','character_select_insufficient'],'results':['survival_results_win','survival_results_loss'],'language':['locale_dropdown_open']}
    for p in [False,True]:
        ori='portrait' if p else 'landscape';tw,th=(270,480) if p else (640,360)
        for group,names in groups.items():
            im=Image.new('RGB',(len(names)*(tw+20)+20,th+95),'#e7e7d8');d=ImageDraw.Draw(im)
            for i,name in enumerate(names):
                art=Image.open(R/'designs'/ori/(name+'.png')).resize((tw,th),Image.Resampling.LANCZOS);im.paste(art,(20+i*(tw+20),20));d=ImageDraw.Draw(im);d.text((20+i*(tw+20),th+43),name.removeprefix('survival_').removeprefix('character_select_'),font=font(23),fill=GREEN)
            im.save(R/'previews'/f'{group}-{ori}.jpg',quality=95)
def main():
    all_screens=[]
    for p in [False,True]:
        all_screens +=[hud(p),hud(p,True)]+[character(p,state) for state in ['owned','buyable','insufficient']]+[results(p,True),results(p,False),locale(p)]
    contacts();(R/'records/functional-ui-validation.json').write_text(json.dumps({'screens':len(all_screens),'allTextFitGuardPassed':True,'sourceScope':'Actual GitHub source features adapted into Daoist static UI','oldUIOverwritten':False,'unityVerified':False},ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({'newFunctionScreens':len(all_screens)},ensure_ascii=False))
if __name__=='__main__':main()
