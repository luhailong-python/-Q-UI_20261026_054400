"""Static quest art: data-driven snapshots, independent text and approved skins.

No Unity or business implementation. render(base, portrait) exports 19 screens.
"""
from pathlib import Path
import copy
import json
import textwrap

ROOT = Path(__file__).resolve().parents[1]


def load_catalog():
    return json.loads((ROOT / 'records/quests-monsters-content.json').read_text(encoding='utf-8-sig'))


def resolve_snapshot(catalog, snapshot_id='baseline'):
    """Resolve alternative art states without mixing them or mutating the catalog."""
    definitions = {s['id']: s for s in catalog.get('snapshots', [])}

    def resolve(key, stack=()):
        if key in stack:
            raise ValueError('Cyclic quest snapshot: ' + ' -> '.join(stack + (key,)))
        if key == 'baseline':
            result = copy.deepcopy(catalog['baselineSnapshot'])
            result['quests'] = {q['id']: copy.deepcopy(q) for q in catalog['quests']}
            return result
        spec = definitions[key]
        result = resolve(spec.get('base', 'baseline'), stack + (key,))
        result.update({k: copy.deepcopy(v) for k, v in spec.items() if k not in ('base', 'overrides')})
        for qid, fields in spec.get('overrides', {}).items():
            result['quests'][qid].update(copy.deepcopy(fields))
        return result

    result = resolve(snapshot_id)
    result['id'] = snapshot_id
    tracked = result.get('trackedQuestId')
    for q in result['quests'].values():
        q['tracked'] = q['id'] == tracked
        state = q['state']
        if state == 'active':
            q['actionLabel'] = '取消追踪' if q['tracked'] else '追踪任务'
            q['actionEnabled'] = True
        elif state == 'available':
            q['actionLabel'], q['actionEnabled'] = '接取任务', True
        elif state == 'claimable':
            q['actionLabel'], q['actionEnabled'] = '领取奖励', True
        else:
            q['actionLabel'] = catalog['stateNames'].get(state, state)
            q['actionEnabled'] = False
        q['displayProgress'] = min(q['targetCount'], max(0, q['progress']))
    if tracked and result['quests'][tracked]['state'] not in ('active', 'claimable'):
        raise ValueError('Only an active/claimable quest can be tracked')
    result['claimableQuestIds'] = [q['id'] for q in result['quests'].values() if q['state'] == 'claimable']
    result['claimableCount'] = len(result['claimableQuestIds'])
    result['claimedQuestIds'] = [q['id'] for q in result['quests'].values() if q['state'] == 'claimed']
    result['lockedQuestIds'] = [q['id'] for q in result['quests'].values() if q['state'] == 'locked']
    result['dailyCompletedQuestIds'] = [q['id'] for q in result['quests'].values() if q['state'] == 'daily_completed']
    if 'visibleQuestIds' not in result:
        result['visibleQuestIds'] = [q['id'] for q in result['quests'].values() if q['category'] == result['category']]
    return result


def objective(catalog, quest):
    monsters = {m['id']: m for m in catalog['monsterRoles']}
    inventory = json.loads((ROOT/'records/inventory-content.json').read_text(encoding='utf-8-sig'))
    items = {i['id']: i for i in inventory['items']}
    monster = monsters.get(quest.get('targetMonsterId'), {})
    item = items.get(quest.get('targetItemId'), {})
    return quest['objectiveTemplate'].format(
        targetLabel=quest.get('targetLabel') or '', monsterName=monster.get('name', ''),
        itemName=item.get('name', ''), progress=quest.get('displayProgress', quest['progress']),
        targetCount=quest['targetCount'])


def _wrapped(s, text, box, size=27, color=None):
    # Chinese copy uses conservative cell wrapping; resulting lines remain dynamic.
    x,y,w,h=box
    chars=max(1,int(w/size)-1)
    lines=[]
    for para in text.split('\n'):
        lines.extend(textwrap.wrap(para,chars,break_long_words=True,break_on_hyphens=False) or [''])
    s.text('\n'.join(lines),box,size,color or '#153e34')


def _save(s, base, snapshot, state, extra=None):
    metadata = {k: copy.deepcopy(snapshot.get(k)) for k in
                ('id','selectedQuestId','category','trackedQuestId','visibleQuestIds','claimableCount','claimableQuestIds')}
    metadata['quests'] = [{k:copy.deepcopy(q.get(k)) for k in
                          ('id','category','state','progress','displayProgress','targetCount','targetMonsterId','targetItemId','tracked','actionLabel','actionEnabled','rewards')}
                         for q in snapshot['quests'].values()]
    if extra:
        metadata.update(extra)
    s.questMetadata=metadata
    s.save(state)
    record=base.LAYOUTS[-1]
    record['quest']=metadata
    path=base.ROOT / record['file']
    path.with_suffix('.layout.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
    return s


def _snapshot_for_detail(catalog, qid):
    snapshot=resolve_snapshot(catalog)
    snapshot['selectedQuestId']=qid
    snapshot['category']=snapshot['quests'][qid]['category']
    snapshot['visibleQuestIds']=[q['id'] for q in snapshot['quests'].values() if q['category']==snapshot['category']]
    return snapshot


def _reward_row(s, catalog, rewards, box, size=25):
    x,y,w,h=box; gap=15; cw=(w-gap*(len(rewards)-1))/len(rewards)
    lookup={r['id']:r for r in catalog['rewardCatalog']}
    for i,entry in enumerate(rewards):
        reward=lookup[entry['rewardId']]; xx=x+i*(cw+gap)
        s.card((xx,y,cw,h))
        icon=min(100,h-72)
        s.icon(reward['iconAssetId'],(xx+(cw-icon)/2,y+10,icon,icon))
        s.text(f"{reward['name']} ×{entry['count']}",(xx+5,y+h-55,cw-10,45),size,align='center')


def detail(base,p,snapshot,name,save=True):
    catalog=load_catalog(); s=base.shell(name,'任务',p,70)
    selected=snapshot.get('selectedQuestId'); q=snapshot['quests'].get(selected)
    categories=['main','side','daily']; selected_category=categories.index(snapshot['category'])
    tabs=(125,205,830,75) if p else (210,205,690,75)
    s.tabs(['主线','支线','日常'],tabs,selected_category)
    if p:
        s.text('山门试炼',(140,295,430,48),31,heading=True)
        s.text(f"可领取 {snapshot['claimableCount']}",(600,295,340,48),26,base.RED,align='right')
        listx,listy,listw,rowh,step=125,365,830,91,108
        detailbox=(120,850,840,740)
    else:
        s.text('山门试炼',(220,295,360,48),31,heading=True)
        s.text(f"可领取 {snapshot['claimableCount']}",(620,295,265,48),26,base.RED,align='right')
        listx,listy,listw,rowh,step=210,365,690,112,132
        detailbox=(950,205,760,690)
    visible=snapshot['visibleQuestIds']
    for i,qid in enumerate(visible):
        item=snapshot['quests'][qid]; yy=listy+i*step; chosen=qid==selected
        s.sprite('card_selected' if chosen else 'card_normal',(listx,yy,listw,rowh),border=[21,21,21,21])
        color=base.CREAM if chosen else base.GREEN
        x=listx+30
        s.text(item['title'],(x,yy+10,listw-255,48),31,color,True)
        state=catalog['stateNames'][item['state']]
        s.text(state,(listx+listw-218,yy+10,188,45),25,color,align='right')
        small='正在追踪' if item['tracked'] else f"目标 {item['displayProgress']}/{item['targetCount']}"
        s.text(small,(x,yy+rowh-43,listw-60,35),22,color)
    if not visible:
        s.icon('icon_scroll',(listx+(listw-120)/2,listy+35,120,120))
        s.text('暂无符合条件的任务',(listx+20,listy+175,listw-40,60),31,heading=True,align='center')
        s.text('调整分类或返回任务列表。',(listx+20,listy+250,listw-40,50),25,base.MUTED,align='center')
    dx,dy,dw,dh=detailbox; s.card(detailbox)
    if not q:
        s.icon('badge_compass',(dx+(dw-135)/2,dy+100,135,135))
        s.text('从列表选择一项任务',(dx+40,dy+280,dw-80,70),35,heading=True,align='center')
        s.text('目标与奖励将在这里展示。',(dx+40,dy+380,dw-80,60),27,base.MUTED,align='center')
    else:
        x=dx+40; w=dw-80
        s.text(q['title'],(x,dy+25,w-175,65),42,heading=True)
        s.text(catalog['stateNames'][q['state']],(dx+dw-215,dy+35,170,50),25,base.RED if q['state']=='claimable' else base.MUTED,align='right')
        _wrapped(s,q['description'],(x,dy+110,w,105),27,base.MUTED)
        s.line((x,dy+227,dx+dw-40,dy+227),width=1)
        s.text('任务目标',(x,dy+245,w,48),30,heading=True)
        monsterid=q.get('targetMonsterId')
        if monsterid:
            monster={m['id']:m for m in catalog['monsterRoles']}[monsterid]
            s.icon(monster['targetAssetId'],(x,dy+310,90,90))
        else:
            s.icon('checkbox_on' if q['displayProgress']>=q['targetCount'] else 'checkbox_off',(x+8,dy+325,60,60))
        _wrapped(s,objective(catalog,q),(x+110,dy+312,w-110,95),30)
        note=q.get('lockReason') if q['state']=='locked' else ('仅统计接取后新获得的灵晶' if q['id']=='side02' else '交付事件已完成' if q['id']=='side03' else '领取后解锁下一项主线' if q['id'].startswith('main') and q['id']!='main04' else '山门试炼 · 演示任务')
        s.text(note,(x,dy+420,w,50),23,base.RED if q['state']=='locked' else base.MUTED)
        s.text('任务奖励',(x,dy+475,w,48),30,heading=True)
        _reward_row(s,catalog,q['rewards'],(x,dy+535,w,150),23 if p else 22)
    y=1670 if p else 900
    left=(135,y,380,100) if p else (990,y,300,88)
    right=(565,y,380,100) if p else (1360,y,330,88)
    s.button('返回游历',left,'secondary')
    s.button(q['actionLabel'] if q else '选择任务',right,state='normal' if q and q['actionEnabled'] else 'disabled')
    if p:
        s.text('主线 4 · 支线 3 · 日常 3',(145,1790,790,45),24,base.MUTED,align='center')
    else:
        s.text('主线 4 · 支线 3 · 日常 3',(230,930,650,45),24,base.MUTED)
    return _save(s,base,snapshot,name) if save else s


def tracker(base,p,collapsed=False):
    catalog=load_catalog(); snapshot=resolve_snapshot(catalog,'quest_active')
    q=snapshot['quests'][snapshot['trackedQuestId']]
    s=base.battle(p,save=False); s.name='quest_tracker_collapsed' if collapsed else 'quest_tracker_expanded'; s.title='任务追踪'
    if p:
        box=(65,450,610,100 if collapsed else 230)
    else:
        box=(1280,205,560,100 if collapsed else 260)
    x,y,w,h=box; s.card(box)
    s.icon('badge_compass',(x+16,y+18,62,62))
    s.text('任务追踪',(x+95,y+20,w-220,55),32,heading=True)
    s.text('展开' if collapsed else '收起',(x+w-120,y+20,90,55),25,base.MUTED,align='right')
    if not collapsed:
        s.text(q['title'],(x+30,y+85,w-60,55),31,heading=True)
        s.text(objective(catalog,q),(x+30,y+145,w-60,50),28)
        if not p:
            s.text('点击查看任务详情',(x+30,y+205,w-60,40),23,base.MUTED)
    return _save(s,base,snapshot,'tracker_collapsed' if collapsed else 'tracker_expanded',{'trackerCollapsed':collapsed,'collapseChangesQuestState':False})


def reward_feedback(base,p,success):
    catalog=load_catalog(); snapshot=resolve_snapshot(catalog,'quest_claimed' if success else 'quest_claim_failure')
    name='quest_reward_success' if success else 'quest_reward_failure'
    s=detail(base,p,snapshot,name,False)
    s.sprite('overlay_dim',(0,0,s.w,s.h),mode='stretch',opacity=150)
    box=(140,520,800,880) if p else (500,180,920,780)
    x,y,w,h=box; s.panel(box)
    s.text('奖励已领取' if success else '领取未成功',(x+65,y+60,w-130,80),49,heading=True,align='center')
    s.text('扫清石阶',(x+65,y+170,w-130,60),35,heading=True,align='center')
    if success:
        _reward_row(s,catalog,snapshot['quests']['main02']['rewards'],(x+60,y+270,w-120,170),22)
        s.text('已解锁「破除阻碍」',(x+55,y+(510 if p else 450),w-110,60),29,align='center')
        s.button('继续游历',(x+100,y+h-150,w-200,100))
    else:
        s.icon('notice_icon',(x+(w-95)/2,y+270,95,95))
        s.text('网络未响应，请重试。',(x+60,y+(430 if p else 390),w-120,60),30,base.RED,align='center')
        s.text('目标 8/8 · 奖励仍可领取',(x+60,y+(530 if p else 460),w-120,55),26,base.MUTED,align='center')
        s.button('稍后再试',(x+70,y+h-145,(w-180)/2,95),'secondary')
        s.button('重试领取',(x+w/2+20,y+h-145,(w-180)/2,95))
    return _save(s,base,snapshot,'claim_success' if success else 'claim_failure',{'feedbackSuccess':success,'questId':'main02','inventoryBaselineModified':False})


def render(base,p):
    catalog=load_catalog(); screens=[]
    for quest in catalog['quests']:
        snapshot=_snapshot_for_detail(catalog,quest['id'])
        screens.append(detail(base,p,snapshot,'quest_detail_'+quest['id']))
    for suffix,snapshotid in [('available','quest_available'),('ready','quest_ready'),('claimed','quest_claimed'),('locked','quest_locked'),('empty','quest_empty')]:
        screens.append(detail(base,p,resolve_snapshot(catalog,snapshotid),'quest_state_'+suffix))
    screens.extend([tracker(base,p,False),tracker(base,p,True),reward_feedback(base,p,True),reward_feedback(base,p,False)])
    return screens
