"""Finish the existing art-only UI scope. No Unity, browser or game code."""
from pathlib import Path
import json,copy,math
from PIL import Image,ImageDraw
import compose_ui as base

ROOT=base.ROOT

def setting_page(p,kind):
    s=base.shell('02-settings-'+kind,'设置',p,100)
    s.tabs(['声音','画面','操作'],(125,205,830,80) if p else (250,215,1420,75),1 if kind=='display' else 2)
    x,w=(150,780) if p else (310,1300)
    rows=[365,605,845,1085] if p else [335,465,595,725]
    if kind=='display':
        items=[('画质档位',['流畅','标准','高清'],2),('目标帧率',['30 帧','60 帧'],1)]
        for (label,labels,active),y in zip(items,rows):
            s.text(label,(x,y,w,55),34,heading=True)
            bx,by,bw=(x,y+75,w) if p else (x+420,y-5,w-420)
            s.tabs(labels,(bx,by,bw,72),active)
        for (label,on),y in zip([('战斗飘字',True),('环境动效',True)],rows[2:]):
            s.text(label,(x,y,w-130,70),34,heading=True)
            s.sprite('checkbox_on' if on else 'checkbox_off',(x+w-95,y-5,80,80))
        hint='画面以清晰、舒适为先。'
    else:
        for (label,on),y in zip([('固定摇杆',False),('技能范围提示',True),('自动面向目标',True)],rows[:3]):
            s.text(label,(x,y,w-125,70),34,heading=True)
            s.sprite('checkbox_on' if on else 'checkbox_off',(x+w-95,y-5,80,80))
        y=rows[3]; s.text('摇杆透明度',(x,y,w,55),34,heading=True)
        bx,by,bw=(x,y+85,w-90) if p else (x+420,y+10,w-480)
        s.sprite('slider_track',(bx,by,bw,30),border=[7,7,7,7]); s.sprite('slider_fill',(bx,by,bw*.75,30),border=[7,7,7,7])
        s.sprite('slider_thumb',(bx+bw*.75-25,by-12,53,53)); s.text('75%',(x+w-85,y+65 if p else y-6,90,60),27,align='right')
        hint='拖动摇杆移动，轻触技能释放。'
    s.text(hint,(x,1325 if p else 830,w,65),26,base.MUTED,align='center')
    if p:
        s.button('恢复默认',(170,1430,740,100),'secondary'); s.button('保存设置',(170,1580,740,110))
    else:
        s.button('恢复默认',(650,900,300,87),'secondary'); s.button('保存设置',(1000,900,300,87))
    return s.save(kind+'_tab')

def clone_screen(name,p,newname,title):
    direction='portrait' if p else 'landscape'; folder=ROOT/'designs'/direction
    layout=json.loads((folder/(name+'.layout.json')).read_text(encoding='utf-8'))
    s=base.Screen(newname,title,p)
    s.im=Image.open(folder/(name+'.png')).convert('RGBA')
    s.nodes=copy.deepcopy(layout['assets']); s.text_boxes=copy.deepcopy(layout['texts'])
    return s

def modal(p,name,underlay,title,body,cancel,confirm):
    s=clone_screen(underlay,p,'08-dialog-'+name,title)
    s.sprite('overlay_dim',(0,0,s.w,s.h),mode='stretch',opacity=145)
    x,y,w,h=(120,560,840,720) if p else (450,260,1020,565)
    s.panel((x,y,w,h)); s.icon('notice_icon',(x+(w-70)//2,y+70,70,70))
    s.text(title,(x+70,y+170,w-140,90),48,heading=True,align='center')
    s.text(body,(x+75,y+300,w-150,140),28,align='center')
    bw=(w-190)/2; by=y+h-155
    s.button(cancel,(x+80,by,bw,100),'secondary'); s.button(confirm,(x+110+bw,by,bw,100))
    return s.save('confirmation_'+name)

def toast(s,text,name):
    s.name=name
    x,y,w,h=(150,1725,780,100) if s.portrait else (560,790,800,95)
    if 'item-used' in name: x,y,w,h=(150,1385,780,95) if s.portrait else (1265,730,440,95)
    s.sprite('section_plate',(x,y,w,h),border=[76,16,72,21])
    s.text(text,(x+60,y+12,w-120,h-12),30,base.CREAM,True,'center')
    saved=s.save('feedback')
    if hasattr(s,'inventoryMetadata'):
        base.LAYOUTS[-1]['inventory']=copy.deepcopy(s.inventoryMetadata)
        direction='portrait' if s.portrait else 'landscape'
        (ROOT/'designs'/direction/(s.name+'.layout.json')).write_text(json.dumps(base.LAYOUTS[-1],ensure_ascii=False,indent=2),encoding='utf-8')
    return saved

def failed(p):
    s=base.shell('07-results-failed','游历暂止',p,100)
    if p:
        s.hero((375,245,330,435)); s.text('山门试炼',(180,720,720,80),48,heading=True,align='center')
        s.text('整顿行装，来日再赴仙途。',(120,825,840,65),29,base.MUTED,align='center')
        sx,sy,sw,ry=160,960,760,1280
    else:
        s.hero((245,270,375,570)); s.text('山门试炼',(700,260,950,80),48,heading=True,align='center')
        s.text('整顿行装，来日再赴仙途。',(700,345,950,65),29,base.MUTED,align='center')
        sx,sy,sw,ry=730,430,890,670
    for i,(label,val) in enumerate([('游历用时','02:35'),('完成进度','67%'),('获得修为','+ 120')]):
        w=(sw-30)/3; x=sx+i*(w+15); s.card((x,sy,w,155)); s.text(label,(x+10,sy+24,w-20,42),25,base.MUTED,align='center'); s.text(val,(x+10,sy+80,w-20,55),35,base.RED if i==1 else base.GREEN,True,'center')
    s.text('途中所得',(sx,ry-70,sw,60),34,heading=True)
    for i,(icon,label) in enumerate([('reward_coin_tile','铜钱 × 80'),('icon_scroll','残卷 × 1')]):
        w=(sw-25)/2; x=sx+i*(w+25); s.card((x,ry,w,175)); s.icon(icon,(x+(w-100)/2,ry+10,100,100)); s.text(label,(x+5,ry+120,w-10,45),24,align='center')
    s.text('已获得的收获仍会保留。',(sx,ry+190 if p else 845,sw,55 if p else 45),25 if p else 23,base.MUTED,align='center')
    if p:
        s.button('返回主界面',(130,1660,385,105),'secondary'); s.button('再次游历',(565,1660,385,105))
    else:
        s.button('返回主界面',(820,900,330,90),'secondary'); s.button('再次游历',(1230,900,330,90))
    return s.save('failed')

def contacts():
    groups={
      'settings':['02-settings','02-settings-display','02-settings-controls','08-feedback-settings-saved','08-dialog-restore','08-dialog-discard'],
      'character':['03-character','03-character-equipment','03-character-skills','03-character-appearance'],
      'inventory':['04-inventory','04-inventory-equipment','04-inventory-consumables','04-inventory-materials','04-inventory-empty','08-feedback-item-used'],
      'battle':['05-battle','05-battle-critical','06-pause','08-dialog-exit','07-results','07-results-failed']}
    labels={s['screen']:s['title'] for s in base.LAYOUTS}
    labels.update({'02-settings':'声音设置','02-settings-display':'画面设置','02-settings-controls':'操作设置','08-feedback-settings-saved':'设置已保存','08-dialog-restore':'恢复默认确认','08-dialog-discard':'放弃调整确认','03-character':'角色属性','03-character-equipment':'装备详情','03-character-skills':'技能详情','03-character-appearance':'角色外观','04-inventory':'全部物品','04-inventory-equipment':'装备分类','04-inventory-consumables':'道具分类','04-inventory-materials':'材料分类','04-inventory-empty':'背包空态','04-inventory-page2':'全部物品 · 第2页','08-feedback-item-used':'道具使用成功','05-battle':'战斗 HUD','05-battle-critical':'气血危急','06-pause':'暂停','08-dialog-exit':'退出确认','07-results':'完成结算','07-results-failed':'失败结算'})
    for p in [False,True]:
        ori='portrait' if p else 'landscape'; tw,th=(216,384) if p else (480,270); cols=3 if not p else 4; gap=22; lh=48
        for group,names in groups.items():
            names=list(names)
            if p and group=='inventory': names.insert(1,'04-inventory-page2')
            rows=math.ceil(len(names)/cols); im=Image.new('RGB',(cols*(tw+gap)+gap,rows*(th+lh)+gap),'#eae6d7'); d=ImageDraw.Draw(im)
            for i,name in enumerate(names):
                x=gap+(i%cols)*(tw+gap); y=gap+(i//cols)*(th+lh)
                art=Image.open(ROOT/'designs'/ori/(name+'.png')).resize((tw,th),Image.Resampling.LANCZOS); im.paste(art,(x,y))
                label=labels.get(name,name); f=base.font(22 if not p else 18,True)
                if d.textlength(label,font=f)>tw: label=label[:10]
                d.text((x,y+th+8),label,font=f,fill=base.GREEN)
            im.save(ROOT/'previews'/f'complete-{group}-{ori}.jpg',quality=95)
    base.contact()

def build():
    import ui_character_extension as char
    import ui_inventory_extension as inv
    base.LAYOUTS.clear(); base.auxiliary_assets(); base.load_assets()
    for p in [False,True]:
        base.main(p); base.settings(p); setting_page(p,'display'); setting_page(p,'controls')
        base.character(p); char.render(base,p); inv.render(base,p)
        base.battle(p); base.battle(p,critical=True); base.pause(p); base.results(p); failed(p)
        modal(p,'exit','06-pause','结束本次游历？','返回主界面后，本次游历将结束。\n已获得的收获仍会保留。','继续游历','确认返回')
        modal(p,'discard','02-settings','放弃未保存的调整？','当前调整尚未保存。\n返回后将保留上次设置。','继续调整','放弃调整')
        modal(p,'restore','02-settings','恢复默认设置？','声音、画面和操作将恢复默认。\n确认后仍可重新调整。','取消','恢复默认')
        toast(clone_screen('02-settings',p,'08-feedback-settings-saved','设置已保存'),'设置已保存','08-feedback-settings-saved')
        used=inv.inventory(base,p,used=True,save=False); used.title='道具使用成功'; toast(used,'已使用 回元葫芦 × 1','08-feedback-item-used')
    base.states(); contacts()
    ids=[(s['orientation'],s['screen']) for s in base.LAYOUTS]
    if len(ids)!=len(set(ids)): raise RuntimeError('Duplicate screen IDs')
    (ROOT/'records'/'screen-layouts.json').write_text(json.dumps({'schemaVersion':2,'screens':base.LAYOUTS,'allDataIsIllustrative':True,'unityVerified':False},ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'screens':len(base.LAYOUTS),'landscape':sum(s['orientation']=='landscape' for s in base.LAYOUTS),'portrait':sum(s['orientation']=='portrait' for s in base.LAYOUTS),'assets':len(base.ASSETS)},ensure_ascii=False))

if __name__=='__main__': build()
