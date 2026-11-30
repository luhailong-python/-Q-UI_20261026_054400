"""Rebuild all static UI art, including the authorized quests and monsters.

This is an offline art-production script. It implements no game interactions.
"""
import json,math
from PIL import Image,ImageDraw
import compose_ui as base
import complete_ui
import ui_quests_extension as quests
import ui_bestiary_extension as bestiary

R=base.ROOT

def encounter(p,boss=False):
    catalog=quests.load_catalog()
    monsters={m['id']:m for m in catalog['monsterRoles']}
    snapshot=quests.resolve_snapshot(catalog,'quest_boss_active' if boss else 'quest_active')
    hero=(85,1000,360,450) if p else (735,460,350,460)
    s=base.battle(p,save=False,hero_box=hero)
    s.name='11-encounter-boss' if boss else '11-encounter-ordinary'
    s.title='首领交锋' if boss else '灵影交锋'
    if boss:
        m=monsters['boss01']
        art=(420,730,590,590) if p else (1070,300,460,460)
        bar=(100,590,880,102) if p else (670,175,750,100)
        x,y,w,h=bar;s.card(bar)
        s.text(m['name']+' · 首领',(x+25,y+8,w-50,40),29,heading=True)
        s.bar((x+25,y+60,w-50,28),.82,base.GREEN,f"气血 {int(m['hp']*.82):,} / {m['hp']:,}")
        s.sprite(m['illustrationAssetId'],art)
        ids=['boss01']
    else:
        ids=['mob01','mob02','mob03','mob04']
        boxes=[(160,600,280,280),(560,600,280,280),(620,890,330,330),(560,1200,280,280)] if p else [(375,300,280,280),(1200,325,280,280),(430,640,270,270),(1080,580,250,250)]
        for mid,box in zip(ids,boxes):
            m=monsters[mid];s.sprite(m['illustrationAssetId'],box)
            x,y,w,h=box;s.text(m['name'],(x,y+h-8,w,45),26,base.CREAM,True,'center')
    q=snapshot['quests'][snapshot['trackedQuestId']]
    x,y,w,h=(65,420,610,145) if p else (65,245,565,145)
    s.card((x,y,w,h));s.text(q['title'],(x+25,y+14,w-50,50),31,heading=True)
    s.text(quests.objective(catalog,q),(x+25,y+78,w-50,48),28)
    s.save('boss_encounter' if boss else 'ordinary_encounter')
    record=base.LAYOUTS[-1]
    record['metadata']={'module':'encounter','monsterIds':ids,'snapshot':snapshot['id'],'trackedQuestId':snapshot['trackedQuestId'],'objective':quests.objective(catalog,q),'artIsStatic':True,'playableCombatImplemented':False,'characterPoses':'Existing single static illustrations; not an animation demonstration.'}
    (R/record['file']).with_suffix('.layout.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
    return s

def contact(names,title,target,p):
    tw,th=(216,384) if p else (480,270);cols=4 if p else 3;gap=22;lh=48
    rows=math.ceil(len(names)/cols);im=Image.new('RGB',(cols*(tw+gap)+gap,70+rows*(th+lh)+gap),'#eae6d7')
    d=ImageDraw.Draw(im);d.text((22,16),title,font=base.font(30,True),fill=base.GREEN)
    labels={s['screen']:s['title'] for s in base.LAYOUTS}
    for i,name in enumerate(names):
        x=gap+(i%cols)*(tw+gap);y=70+gap+(i//cols)*(th+lh)
        art=Image.open(R/'designs'/('portrait' if p else 'landscape')/(name+'.png')).resize((tw,th),Image.Resampling.LANCZOS)
        im.paste(art,(x,y));d=ImageDraw.Draw(im)
        label=labels.get(name,name);d.text((x,y+th+7),label[:10],font=base.font(20 if p else 23,True),fill=base.GREEN)
    im.save(R/'previews'/target,quality=95)

def update_contract():
    path=R/'records/completion-contract.json';contract=json.loads(path.read_text(encoding='utf-8'))
    catalog=quests.load_catalog()
    quest_names=['quest_detail_'+q['id'] for q in catalog['quests']]+['quest_state_'+x for x in ['available','ready','claimed','locked','empty']]+['quest_tracker_expanded','quest_tracker_collapsed','quest_reward_success','quest_reward_failure']
    best_names=['10-bestiary-overview']+['10-bestiary-'+x for x in ['ordinary','elite','boss']]+['10-bestiary-detail-'+m['id'] for m in catalog['monsterRoles']]
    encounter_names=['11-encounter-ordinary','11-encounter-boss']
    new_names=quest_names+best_names+encounter_names
    for orientation,names in contract['requiredScreens'].items():
        original=[n for n in names if not(n.startswith('quest_') or n.startswith('10-bestiary') or n.startswith('11-encounter'))]
        contract['requiredScreens'][orientation]=original+new_names
    pages=[n for n in new_names if n.startswith('quest_detail_') or n.startswith('10-bestiary') or n.startswith('11-encounter')]
    contract['pageIds']=list(dict.fromkeys(contract['pageIds']+pages))
    contract['stateIds']=list(dict.fromkeys(contract['stateIds']+[n for n in new_names if n not in pages]))
    counts={o:len(n) for o,n in contract['requiredScreens'].items()}
    contract.update(schemaVersion=2,scope='Authorized demo art: the seven initial UI modules, ten quests, six trial monsters, quest lifecycle and bestiary with ordinary/elite/boss encounter compositions',expectedScreens=sum(counts.values()),expectedCounts={**counts,'pages':sum(n in contract['pageIds'] for names in contract['requiredScreens'].values() for n in names),'states':sum(n in contract['stateIds'] for names in contract['requiredScreens'].values() for n in names)},runtimeAssetsExpected=491)
    contract['questsMonstersContract']={'catalog':'records/quests-monsters-content.json','quests':10,'monsters':6,'questScreens':38,'bestiaryScreens':20,'encounterScreens':4,'monsterPNGs':432,'combatFrames':408,'motionCoverage':['hit E/W','attack E/W','cast E/W'],'staticPoses':['E','W'],'walkRunDeathAnimationsIncluded':False,'continuousPlaybackVerifiedThisExport':False}
    contract['limits']=[s for s in contract['limits'] if 'seven agreed UI modules' not in s]+['No login, shop, social or extra map production is inferred. The completed scope is the finite list in requiredScreens.','Monster art reuses original pet identities as demo trial spirits, with complete source attribution. Static idle files are single poses; no walk/run/death animation is claimed.']
    path.write_text(json.dumps(contract,ensure_ascii=False,indent=2),encoding='utf-8')

def build():
    complete_ui.build()
    for p in [False,True]:
        quests.render(base,p);bestiary.render(base,p);encounter(p);encounter(p,True)
        ori='portrait' if p else 'landscape'
        contact(['01-main','quest_detail_main02','quest_state_ready','quest_reward_success','10-bestiary-overview','10-bestiary-detail-boss01','11-encounter-ordinary','11-encounter-boss'],'任务与怪物 · 横竖版补齐','quests-monsters-'+ori+'.jpg',p)
    update_contract()
    ids=[(s['orientation'],s['screen']) for s in base.LAYOUTS]
    if len(set(ids))!=len(ids):raise ValueError('Duplicate screen IDs')
    (R/'records/screen-layouts.json').write_text(json.dumps({'schemaVersion':3,'screens':base.LAYOUTS,'allDataIsIllustrative':True,'unityVerified':False},ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'totalScreens':len(ids),'landscape':sum(o=='landscape' for o,n in ids),'portrait':sum(o=='portrait' for o,n in ids),'runtimePNGs':len(base.ASSETS)},ensure_ascii=False))

if __name__=='__main__':build()
