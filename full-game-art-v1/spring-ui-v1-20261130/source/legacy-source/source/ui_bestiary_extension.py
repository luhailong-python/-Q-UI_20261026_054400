"""Static bestiary art previews; no Unity or game implementation.

The six identities reuse the reference repository's original pet art as trial spirits.
All names, stat values and copy remain independent text layers.
"""
from pathlib import Path
import json


def catalog(base):
    return json.loads((base.REC / 'quests-monsters-content.json').read_text(encoding='utf-8-sig'))


def _save(base, s, state, metadata):
    s.save(state)
    record = base.LAYOUTS[-1]
    record['metadata'] = {'module': 'bestiary', **metadata}
    path = base.ROOT / record['file']
    path.with_suffix('.layout.json').write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    return s


def _tier_color(base, monster):
    return base.RED if monster['tier'] == 'boss' else base.GOLD if monster['tier'] == 'elite' else base.MUTED


def overview(base, p, filtercategory="all"):
    d = catalog(base)
    categories = ['all', 'ordinary', 'elite', 'boss']
    category_names = {'all': '全部', 'ordinary': '普通', 'elite': '精英', 'boss': '首领'}
    visible = [m for m in d['monsterRoles'] if filtercategory == 'all' or m['tier'] == filtercategory]
    chosen = visible[0]
    name = '10-bestiary-overview' if filtercategory == 'all' else '10-bestiary-' + filtercategory
    s = base.shell(name, '灵影图鉴', p)
    s.tabs(['全部', '普通', '精英', '首领'], (125, 205, 830, 75) if p else (260, 215, 1400, 75), categories.index(filtercategory))
    s.text('山门试炼 · ' + category_names[filtercategory] + '灵影 ' + str(len(visible)) + '种', (140, 295, 800, 55) if p else (175, 295, 1100, 55), 31, heading=True)
    for i, m in enumerate(visible):
        if p:
            x, y, w, h = 125 + (i % 2) * 430, 375 + (i // 2) * 390, 400, 350
            art = (x + 50, y + 22, 300, 210)
            name = (x + 25, y + 237, w - 50, 60)
            tier = (x + 20, y + 295, w - 40, 42)
        else:
            x, y, w, h = 170 + (i % 3) * 540, 365 + (i // 3) * 270, 500, 250
            art = (x + 12, y + 20, 190, 205)
            name = (x + 215, y + 25, 265, 60)
            tier = (x + 215, y + 91, 265, 45)
        s.sprite('card_normal', (x, y, w, h), border=[21, 21, 21, 21])
        s.sprite(m['illustrationAssetId'], art)
        s.text(m['name'], name, 38, heading=True, align='center' if p else 'left')
        s.text(f"{m['tierLabel']} · Lv.{m['level']}", tier, 25, _tier_color(base, m), align='center' if p else 'left')
        if not p:
            q = next(q for q in d['quests'] if q['id'] == m['referencedByQuestIds'][0])
            s.text('相关任务', (x + 215, y + 151, 265, 36), 22, base.MUTED)
            s.text(q['title'], (x + 215, y + 191, 265, 40), 27)
    if p:
        s.text('点击灵影，查看形态与试炼线索。', (130, 1570, 820, 55), 28, base.MUTED, align='center')
        s.button('返回游历', (135, 1680, 380, 100), 'secondary')
        s.button('查看' + chosen['name'], (565, 1680, 380, 100))
    else:
        s.text('点击灵影，查看形态与试炼线索。', (185, 927, 1090, 50), 28, base.MUTED)
        s.button('返回游历', (1300, 915, 225, 85), 'secondary')
        s.button('查看' + chosen['name'], (1560, 915, 225, 85))
    return _save(base, s, 'catalog_filter_' + filtercategory, {
        'monsterIds': [m['id'] for m in visible],
        'visibleMonsterIds': [m['id'] for m in visible],
        'categoryCounts': {'ordinary': 4, 'elite': 1, 'boss': 1},
        'selectedCategory': filtercategory,
        'ctaMonsterId': chosen['id'],
        'ctaTarget': '10-bestiary-detail-' + chosen['id'],
        'filterScreenTargets': {'all': '10-bestiary-overview', 'ordinary': '10-bestiary-ordinary', 'elite': '10-bestiary-elite', 'boss': '10-bestiary-boss'},
        'navigationTargets': {m['id']: f"10-bestiary-detail-{m['id']}" for m in visible},
        'businessDataIsIllustrative': True,
    })


def detail(base, p, monster_id):
    d = catalog(base)
    m = next(m for m in d['monsterRoles'] if m['id'] == monster_id)
    rewards = {r['id']: r for r in d['rewardCatalog']}
    quest = next(q for q in d['quests'] if q['id'] == m['referencedByQuestIds'][0])
    s = base.shell('10-bestiary-detail-' + monster_id, '灵影图鉴', p)
    if p:
        s.text('山门试炼 · ' + m['chapterRole'], (140, 205, 800, 60), 29, base.MUTED, align='center')
        s.sprite(m['illustrationAssetId'], (235, 285, 610, 485))
        s.card((120, 800, 840, 820))
        tx, ty, tw = 165, 830, 750
        s.text(m['name'], (tx, ty, tw, 75), 50, heading=True)
        s.text(f"{m['tierLabel']} · Lv.{m['level']} · {m['actualSpecies']}", (tx, 915, tw, 55), 29, _tier_color(base, m))
        s.text(f"气血  {m['hp']:,}", (tx, 985, tw, 55), 31, heading=True)
        s.text(m['description'], (tx, 1065, tw, 115), 29)
        s.text('形态特征', (tx, 1200, tw, 50), 31, heading=True)
        s.text(' · '.join(m['traits']), (tx, 1260, tw, 50), 26, base.MUTED)
        s.text('掉落类型', (tx, 1330, tw, 50), 31, heading=True)
        for i, rid in enumerate(m['suggestedDropRewardIds']):
            r = rewards[rid]
            x = tx + i * 184
            s.sprite(r['iconAssetId'], (x + 32, 1388, 95, 95))
            s.text(r['name'], (x, 1490, 170, 43), 23, align='center')
        s.text('相关任务：' + quest['title'], (tx, 1550, tw, 47), 26)
        s.button('返回图鉴', (135, 1680, 380, 100), 'secondary')
        s.button('查看任务', (565, 1680, 380, 100))
    else:
        s.text('山门试炼 · ' + m['chapterRole'], (200, 210, 1500, 60), 30, base.MUTED)
        s.sprite(m['illustrationAssetId'], (190, 295, 640, 600))
        s.text(m['name'], (245, 900, 540, 70), 48, heading=True, align='center')
        s.card((895, 305, 835, 565))
        tx, tw = 940, 745
        s.text(f"{m['tierLabel']} · Lv.{m['level']} · {m['actualSpecies']}", (tx, 330, tw, 55), 31, _tier_color(base, m), True)
        s.text(f"气血  {m['hp']:,}", (tx, 395, tw, 50), 30)
        s.text(m['description'], (tx, 465, tw, 105), 28)
        s.text('形态特征', (tx, 585, tw, 45), 29, heading=True)
        s.text(' · '.join(m['traits']), (tx, 637, tw, 45), 26, base.MUTED)
        s.text('掉落类型', (tx, 700, 160, 45), 29, heading=True)
        for i, rid in enumerate(m['suggestedDropRewardIds']):
            r = rewards[rid]
            x = tx + 175 + i * 142
            s.sprite(r['iconAssetId'], (x + 28, 693, 78, 78))
            s.text(r['name'], (x, 775, 135, 40), 22, align='center')
        s.text('相关任务：' + quest['title'], (tx, 822, tw, 40), 25)
        s.button('返回图鉴', (970, 915, 320, 85), 'secondary')
        s.button('查看任务', (1365, 915, 320, 85))
    return _save(base, s, 'monster_detail_' + m['tier'], {
        'monsterId': monster_id, 'name': m['name'], 'tier': m['tier'],
        'level': m['level'], 'hp': m['hp'],
        'portraitAssetId': m['portraitAssetId'],
        'illustrationAssetId': m['illustrationAssetId'],
        'relatedQuestIds': m['referencedByQuestIds'],
        'dropRewardIds': m['suggestedDropRewardIds'],
        'dropRatesSpecified': False,
        'sourceRole': m['sourceRole'],
        'businessDataIsIllustrative': True,
        'ctaTarget': 'quest_detail_' + quest['id'],
    })


def render(base, p):
    d = catalog(base)
    return [overview(base, p, category) for category in ('all', 'ordinary', 'elite', 'boss')] + [detail(base, p, m['id']) for m in d['monsterRoles']]
