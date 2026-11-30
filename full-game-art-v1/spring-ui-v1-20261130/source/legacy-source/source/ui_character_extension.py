"""Additional static role pages composed from the approved hand-painted sprites.

render(base, portrait) is invoked by complete_ui.py. No game code or image generation.
"""


EQUIPMENT = [
    ('青玉剑', 'icon_sword', '兵器', True),
    ('逐云靴', 'icon_boots', '足具', False),
    ('护身符', 'icon_talisman', '灵符', False),
    ('聚灵葫芦', 'icon_gourd', '法器', False),
    ('太极护符', 'badge_taiji', '护符', False),
    ('道法卷轴', 'icon_scroll', '道书', False),
]

SKILLS = [
    ('御剑诀', 'icon_sword', 'Lv.3', '剑气凝锋，御剑而行。'),
    ('镇邪符', 'icon_talisman', 'Lv.2', '符光镇邪，定息护身。'),
    ('回元术', 'icon_gourd', 'Lv.1', '灵葫回元，调养气血。'),
]


def _header(s, p, selected):
    s.tabs(['属性', '装备', '技能'], (125, 205, 830, 75) if p else (260, 215, 1400, 75), selected)


def _equipment(base, p):
    s = base.shell('03-character-equipment', '角色·装备', p)
    _header(s, p, 1)
    if p:
        s.text('当前佩戴', (145, 295, 790, 60), 36, heading=True)
        gx, gy, cw, ch, dx, dy = 135, 380, 390, 150, 420, 180
    else:
        s.text('当前佩戴', (225, 305, 760, 60), 36, heading=True)
        gx, gy, cw, ch, dx, dy = 220, 390, 380, 145, 405, 167
    for i, (label, icon, category, chosen) in enumerate(EQUIPMENT):
        x, y = gx + (i % 2) * dx, gy + (i // 2) * dy
        s.sprite('card_selected' if chosen else 'card_normal', (x, y, cw, ch), border=[21, 21, 21, 21])
        s.icon(icon, (x + 14, y + 20, 108, 108))
        color = base.CREAM if chosen else base.GREEN
        s.text(label, (x + 140, y + 25, cw - 157, 52), 33, color, True)
        s.text(category + ' · 已装备', (x + 140, y + 89, cw - 157, 42), 23, color)
    if p:
        s.card((120, 980, 840, 590))
        s.icon('icon_sword', (165, 1020, 155, 155))
        s.text('青玉剑', (355, 1025, 550, 70), 45, heading=True)
        s.text('当前佩戴  ·  Lv.12', (355, 1110, 550, 50), 27, base.MUTED)
        s.text('待换：凝气青玉剑', (165, 1230, 735, 65), 35, heading=True)
        s.text('攻击  168  →  174', (165, 1320, 735, 60), 34)
        s.text('替换后攻击提高 6 点。', (165, 1410, 735, 55), 28, base.MUTED)
        s.button('返回属性', (135, 1660, 380, 100), 'secondary')
        s.button('替换青玉剑', (565, 1660, 380, 100))
    else:
        s.card((1090, 330, 650, 550))
        s.icon('icon_sword', (1135, 370, 145, 145))
        s.text('青玉剑', (1310, 370, 370, 70), 43, heading=True)
        s.text('当前佩戴  ·  Lv.12', (1310, 455, 370, 50), 27, base.MUTED)
        s.text('待换：凝气青玉剑', (1140, 555, 545, 65), 35, heading=True)
        s.text('攻击  168  →  174', (1140, 655, 545, 60), 34)
        s.text('替换后攻击提高 6 点。', (1140, 755, 545, 55), 28, base.MUTED)
        s.button('返回属性', (1130, 900, 260, 88), 'secondary')
        s.button('替换青玉剑', (1430, 900, 290, 88))
    return s.save('equipment_candidate_comparison')


def _skills(base, p):
    s = base.shell('03-character-skills', '角色·技能', p)
    _header(s, p, 2)
    if p:
        sx, sy, sw, sh, step = 130, 330, 820, 145, 175
    else:
        sx, sy, sw, sh, step = 225, 350, 610, 150, 180
    for i, (label, icon, level, short) in enumerate(SKILLS):
        y = sy + i * step
        s.sprite('card_selected' if i == 0 else 'card_normal', (sx, y, sw, sh), border=[21, 21, 21, 21])
        s.icon(icon, (sx + 18, y + 15, 115, 115))
        color = base.CREAM if i == 0 else base.GREEN
        s.text(label + '  ' + level, (sx + 155, y + 20, sw - 180, 55), 35, color, True)
        s.text(short, (sx + 155, y + 88, sw - 180, 45), 25, color)
    if p:
        s.card((120, 925, 840, 670))
        s.text('御剑诀', (165, 960, 740, 70), 44, heading=True)
        s.text('等级 3 / 10  ·  冷却 6 秒', (165, 1050, 740, 55), 29, base.MUTED)
        s.text('凝聚剑气，向前施展一道剑诀。', (165, 1150, 740, 60), 30)
        s.text('灵力消耗 20  ·  威力 120%', (165, 1230, 740, 60), 30)
        s.text('升级后威力 132%', (165, 1320, 740, 55), 31, heading=True)
        s.text('修为 280 / 100', (165, 1420, 360, 50), 27)
        s.text('道法残卷 6 / 8', (545, 1420, 350, 50), 26, base.RED)
        s.text('道法残卷不足', (165, 1510, 740, 50), 26, base.RED, align='center')
        s.button('返回属性', (135, 1660, 380, 100), 'secondary')
        s.button('升级技能', (565, 1660, 380, 100), state='disabled')
    else:
        s.card((925, 330, 810, 550))
        s.text('御剑诀', (980, 365, 700, 70), 44, heading=True)
        s.text('等级 3 / 10  ·  冷却 6 秒', (980, 445, 700, 55), 29, base.MUTED)
        s.text('凝聚剑气，向前施展一道剑诀。', (980, 535, 700, 55), 30)
        s.text('灵力消耗 20  ·  威力 120%', (980, 610, 700, 55), 30)
        s.text('升级后威力 132%', (980, 690, 700, 55), 31, heading=True)
        s.text('修为 280 / 100', (980, 770, 340, 50), 27)
        s.text('道法残卷 6 / 8', (1340, 770, 320, 50), 26, base.RED)
        s.text('道法残卷不足', (245, 930, 570, 50), 27, base.RED, align='center')
        s.button('返回属性', (1000, 900, 300, 88), 'secondary')
        s.button('升级技能', (1380, 900, 300, 88), state='disabled')
    return s.save('skills_selected_upgrade_material_shortage')


def _appearance(base, p):
    s = base.shell('03-character-appearance', '角色·外观', p)
    if p:
        s.text('当前外观', (170, 210, 740, 70), 40, heading=True, align='center')
        s.hero((250, 330, 580, 850))
        s.sprite('card_selected', (140, 1235, 800, 180), border=[21, 21, 21, 21])
        s.hero((180, 1260, 110, 130))
        s.text('默认道装', (330, 1255, 545, 65), 42, base.CREAM, True)
        s.text('已穿戴', (330, 1340, 545, 45), 27, base.CREAM)
        s.text('金发带 · 玉绿道袍', (150, 1480, 780, 60), 31, base.MUTED, align='center')
        s.button('返回角色', (135, 1660, 380, 100), 'secondary')
        s.button('当前已穿戴', (565, 1660, 380, 100), state='disabled')
    else:
        s.hero((290, 245, 510, 690))
        s.text('当前外观', (1070, 305, 650, 80), 44, heading=True)
        s.sprite('card_selected', (1050, 425, 670, 180), border=[21, 21, 21, 21])
        s.hero((1090, 448, 110, 135))
        s.text('默认道装', (1240, 445, 420, 65), 42, base.CREAM, True)
        s.text('已穿戴', (1240, 530, 420, 45), 27, base.CREAM)
        s.text('金发带 · 玉绿道袍', (1080, 655, 600, 60), 33, heading=True)
        s.text('山行清逸，守心如初。', (1080, 745, 600, 60), 28, base.MUTED)
        s.button('返回角色', (1065, 900, 290, 88), 'secondary')
        s.button('当前已穿戴', (1410, 900, 310, 88), state='disabled')
    return s.save('appearance_default_selected_and_equipped')


def render(base, p):
    """Save three additional role screens for a single orientation."""
    return [_equipment(base, p), _skills(base, p), _appearance(base, p)]
