"""Complete inventory art states using the package's existing hand-painted PNGs.

No new image generation, Unity code, website or raster-art replacement is used.
The data catalog is saved alongside the layouts for later Unity binding.
"""
from pathlib import Path
from datetime import datetime, timezone
import copy
import json
import math

ROOT=Path(__file__).resolve().parents[1]
CATEGORIES={'all':'全部','equipment':'装备','consumables':'道具','materials':'材料'}
TAB_KEYS=list(CATEGORIES)
CAPACITY=80

def _item(id,name,count,category,icon,description,note):
    return {'id':id,'name':name,'count':count,'category':category,'icon':icon,
            'description':description,'note':note}

CATALOG=[
    _item('c01','回元葫芦',12,'consumables','icon_gourd','温润灵葫，蕴养元气。\n使用后恢复部分气血。','游历途中，可于行囊中使用。'),
    _item('e01','凝气青玉剑',1,'equipment','icon_sword','青玉为锋，凝气如虹。\n基础攻击  +30','装备需求：道童等级 10'),
    _item('c02','镇邪符',5,'consumables','icon_talisman','符中藏灵，镇邪护身。\n使用后获得短时守护。','一次使用消耗 1 张。'),
    _item('e06','道法卷轴',1,'equipment','icon_scroll','旧卷承道，凝神静心。\n基础灵力  +18','装备位置：法卷'),
    _item('e02','逐云靴',1,'equipment','icon_boots','轻踏青云，步履从容。\n基础身法  +12','装备位置：足部'),
    _item('m01','莲华灵印',3,'materials','badge_lotus','清莲灵印，温润澄明。\n可用于道法修习。','用途：技能修习与灵印合成。'),
    _item('e05','太极护符',1,'equipment','badge_taiji','阴阳相济，守心定神。\n基础防御  +10','装备位置：护符'),
    _item('m02','卦纹玉佩',2,'materials','badge_compass','玉上卦纹，蕴藏灵息。\n可用于法器养成。','用途：法器进阶所需材料。'),
    _item('c03','灵气葫芦',4,'consumables','icon_gourd','灵气凝露，清润回甘。\n使用后恢复部分灵力。','一次使用消耗 1 份。'),
    _item('e03','护身符',1,'equipment','icon_talisman','一纸灵符，护持周身。\n基础气血  +80','装备位置：灵符'),
    _item('c04','清心卷',8,'consumables','icon_scroll','展开清心道卷。\n使用后获得修习助益。','一次使用消耗 1 卷。'),
    _item('e04','聚灵葫芦',1,'equipment','icon_gourd','聚气成露，养灵归元。\n基础灵力  +20','装备位置：灵葫'),
    _item('m03','细灵晶',20,'materials','reward_crystal_tile','晶光清澈，灵气初凝。\n可用于装备强化。','用途：初阶装备强化材料。'),
    _item('m04','净灵晶',7,'materials','reward_crystal_tile','净透灵晶，温润如水。\n可用于法器养成。','用途：法器进阶所需材料。'),
    _item('m05','护符纹样',9,'materials','icon_talisman','护符之纹，收存道意。\n可用于灵符修习。','用途：灵符升级所需材料。'),
    _item('c05','桂花月饼',2,'consumables','reward_mooncake_tile','桂香入饼，暖意相随。\n使用后恢复部分气血。','一次使用消耗 1 枚。'),
    _item('m06','道法残卷',6,'materials','icon_scroll','道法残卷，尚待参悟。\n可用于技能修习。','用途：技能升级所需材料。'),
    _item('c06','回元灵饮',3,'consumables','icon_gourd','灵饮清润，行路相伴。\n使用后缓缓恢复气血。','一次使用消耗 1 份。'),
    _item('c07','守心符',4,'consumables','icon_talisman','守心定神，气息平和。\n使用后获得短时守护。','一次使用消耗 1 张。'),
    _item('m07','太极玉片',5,'materials','badge_taiji','阴阳玉纹，道意凝成。\n可用于护符养成。','用途：护符升阶所需材料。'),
    _item('c08','桂香月饼',3,'consumables','reward_mooncake_tile','软糯月饼，桂香清甜。\n使用后恢复部分灵力。','一次使用消耗 1 枚。'),
    _item('m08','青玉罗盘',2,'materials','badge_compass','青玉成盘，指引灵脉。\n可用于法器修习。','用途：法器升级所需材料。'),
    _item('m09','清莲灵印',4,'materials','badge_lotus','清莲之印，静候灵光。\n可用于道法修习。','用途：技能修习所需材料。'),
    _item('m10','通用灵晶',16,'materials','reward_crystal_tile','纯净灵晶，储存灵息。\n可用于装备与法器养成。','用途：多类养成所需材料。'),
]

def write_catalog():
    record={'schemaVersion':1,'updatedAt':datetime.now(timezone.utc).isoformat(),
            'purpose':'Illustrative static UI content, not confirmed game rules',
            'capacity':CAPACITY,'occupiedSlots':len(CATALOG),
            'pageSize':{'landscape':24,'portrait':12},
            'categoryCounts':{key:len(CATALOG) if key=='all' else sum(i['category']==key for i in CATALOG) for key in TAB_KEYS},
            'items':CATALOG,
            'useSuccessState':{'itemId':'c01','before':12,'after':11,'occupiedSlotsBefore':24,'occupiedSlotsAfter':24},
            'pagination':{'allPortraitPage1':[i['id'] for i in CATALOG[:12]],'allPortraitPage2':[i['id'] for i in CATALOG[12:]]},
            'materialAction':'Uses are already expanded in the detail card; action disabled, no unseen destination implied.'}
    (ROOT/'records'/'inventory-content.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')

def inventory(base,p,category='all',page=1,empty=False,used=False,save=True):
    """Return an inventory Screen; root may overlay feedback when save=False."""
    if category not in CATEGORIES: raise ValueError('Unknown inventory category: '+category)
    data=copy.deepcopy(CATALOG)
    if used: data[0]['count']=11
    filtered=[] if empty else [item for item in data if category=='all' or item['category']==category]
    page_size=12 if p else 24
    pages=max(1,math.ceil(len(filtered)/page_size))
    if page<1 or page>pages: raise ValueError(f'Invalid inventory page {page}/{pages}')
    visible=filtered[(page-1)*page_size:page*page_size]
    if empty: name='04-inventory-empty'
    elif category=='all': name='04-inventory-page2' if page==2 else '04-inventory'
    else: name='04-inventory-'+category
    if used: name+='-used'
    s=base.shell(name,'背包',p)
    if p:
        s.tabs(list(CATEGORIES.values()),(115,205,850,75),TAB_KEYS.index(category))
        gx,gy,cell,gap,cols=142,330,180,25,4
        detail=(115,975,850,535); icon_box=(165,1020,130,130)
        tx,ty,tw=320,1015,570
        desc_box=(165,1215,750,150); note_box=(165,1400,750,65)
    else:
        s.tabs(list(CATEGORIES.values()),(220,215,950,75),TAB_KEYS.index(category))
        gx,gy,cell,gap,cols=250,320,125,20,6
        detail=(1230,310,510,555); icon_box=(1280,355,130,130)
        tx,ty,tw=1420,345,275
        desc_box=(1280,540,410,150); note_box=(1280,730,410,75)
    # Empty cells are visible but never filled with invented items.
    for n in range(page_size):
        x=gx+(n%cols)*(cell+gap); y=gy+(n//cols)*(cell+gap)
        s.sprite('item_slot_tile',(x,y,cell,cell),border=[12,12,12,12])
        if n<len(visible):
            item=visible[n]
            s.icon(item['icon'],(x+12,y+10,cell-24,cell-34))
            s.text(str(item['count']),(x+20,y+cell-42,cell-34,37),22,align='right')
            if n==0: s.sprite('slot_selection',(x,y,cell,cell),border=[20,20,20,20])
    s.card(detail)
    selected=visible[0] if visible else None
    if selected is None:
        s.icon('icon_scroll',(480 if p else 1420,1070 if p else 405,120,120))
        s.text('行囊空空',(160 if p else 1260,1250 if p else 580,760 if p else 450,80),44,heading=True,align='center')
        s.text('游历所得将收纳于此。',(160 if p else 1260,1360 if p else 675,760 if p else 450,65),27,base.MUTED,align='center')
        action='使用'; action_kind='primary'; action_state='disabled'
    else:
        s.icon(selected['icon'],icon_box)
        s.text(selected['name'],(tx,ty,tw,70),40,heading=True)
        subtitle=CATEGORIES[selected['category']]+'  ·  持有 '+str(selected['count'])
        s.text(subtitle,(tx,ty+90,tw,55),26,base.MUTED)
        s.text(selected['description'],desc_box,29)
        # Narrow landscape detail wraps its short note into two lines where needed.
        note=selected['note']
        if not p and len(note)>14:
            pivot=note.find('：')+1
            if pivot<=0: pivot=12
            note=note[:pivot]+'\n'+note[pivot:]
        if not used: s.text(note,note_box,23,base.MUTED)
        if selected['category']=='equipment': action='装备'; action_kind='primary'; action_state='normal'
        elif selected['category']=='materials': action='用途已展开'; action_kind='secondary'; action_state='disabled'
        else: action='使用'; action_kind='primary'; action_state='normal'
    occupied=0 if empty else len(data)
    summary=f'容量 {occupied} / {CAPACITY}  ·  '+('暂无物品' if empty else f'显示 {len(filtered)} 件')
    if p:
        s.text(summary,(140,1535,800,50),27,base.MUTED)
        s.button('上一页',(135,1605,235,78),'secondary','disabled' if page==1 else 'normal')
        s.text(f'第 {page} / {pages} 页',(400,1615,280,50),29,heading=True,align='center')
        s.button('下一页',(710,1605,235,78),'secondary','disabled' if page>=pages else 'normal')
        s.button('整理',(140,1720,350,100),'secondary','disabled' if empty else 'normal')
        s.button(action,(560,1720,380,100),action_kind,action_state)
    else:
        s.text(summary+f'  ·  {page}/{pages} 页',(245,930,600,55),25,base.MUTED)
        s.button('整理',(850,900,290,88),'secondary','disabled' if empty else 'normal')
        s.button(action,(1315,900,330,88),action_kind,action_state)
    state='empty' if empty else 'used' if used else 'page_2' if page==2 else 'all' if category=='all' else 'filter_'+category
    # Catalog identity is retained as nonvisual layout metadata for later resource binding.
    s.inventoryMetadata={'catalog':'records/inventory-content.json','category':category,'page':page,'pages':pages,
                         'occupiedSlots':occupied,'visibleItemIds':[i['id'] for i in visible],
                         'selectedItemId':selected['id'] if selected else None,'used':used}
    if save:
        s.save(state)
        base.LAYOUTS[-1]['inventory']=s.inventoryMetadata
        direction='portrait' if p else 'landscape'
        record_path=ROOT/'designs'/direction/(s.name+'.layout.json')
        record_path.write_text(json.dumps(base.LAYOUTS[-1],ensure_ascii=False,indent=2),encoding='utf-8')
    return s

def render(base,p):
    write_catalog()
    screens=[inventory(base,p),inventory(base,p,empty=True)]
    for category in ['equipment','consumables','materials']:
        screens.append(inventory(base,p,category=category))
    if p: screens.append(inventory(base,p,page=2))
    notes={'scope':'Complete inventory tabs, true catalog pagination, empty state and root overlay API',
           'script':'source/ui_inventory_extension.py','newImageGeneration':False,
           'catalog':'records/inventory-content.json','formalRuntimeAssetsAdded':0,
           'landscapeScreens':['04-inventory','04-inventory-empty','04-inventory-equipment','04-inventory-consumables','04-inventory-materials'],
           'portraitScreens':['04-inventory','04-inventory-empty','04-inventory-equipment','04-inventory-consumables','04-inventory-materials','04-inventory-page2'],
           'dataChecks':{'slots':24,'equipment':6,'consumables':8,'materials':10,'portraitPagesDisjoint':True,'useSuccessQuantity':11},
           'rootAPI':'inventory(base,p,category="all",page=1,empty=False,used=False,save=True)',
           'visualReview':'Final integrated review: records/resource-validation.json and docs/ACCEPTANCE.md; reused pixels unchanged.'}
    (ROOT/'records'/'inventory-completion-notes.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2),encoding='utf-8')
    return screens
