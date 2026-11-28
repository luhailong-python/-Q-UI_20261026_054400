# 历史纯文生图逐组追溯复核

核对基线：`6d77421785971578da8718910bb17163be627ed8`。22张历史源母图均有正式采用链；105个正式PNG文件/ID对应101个独立像素SHA（4张基础能力图按原字节复用）。源图与派生图SHA核对通过，错误为0。两张庭院旧背景不属于这22组。 105按母图→确定性裁切/导出→正式拷贝/别名链统计，不把后续重新附图生成的动作帧计作同一次原画导出，也不等同于整库242文件数。

每组历史实际图像输入均为 **无**：源记录的 `references` / `referenceImages` 为空，且 `externalReferenceImagesUsed` / `externalImageInputUsed` 为 false；部分源还记录输入参数 omitted。文字提示内的视觉描述不算附图。本次不改这些历史记录，不把后来的参考追溯成旧输入。

本次实际打开六张QA联系表，覆盖全部22组源图；是静态缩览审查，不冒称原图逐像素、重新连播或Unity运行验证。联系表属于审计预览，不是新增正式原画。

既有验收：正式清单中的采用状态与 `records/final-acceptance.json` 保留；combat组另有静态视觉复核，爆裂/流火另有实际播放记录，能力组另有21图两底静态审查。当前逐组发现除匕首实体/图标一致性之外，没有足够证据新增风格阻断项。

具体候选：`combat__weapon_dagger` 的直玉绿柄/暖金护手与 `abilities__ability_dagger` 的象牙缠柄/玉绿云护手不一致。主代理已分别打开正式实体、图标与道童图，计划用这三张实际附图制作受控新候选。候选保持待用户目验，不替换原正式242清单。

## 01 · ability_pack_a

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\abilities\assets\native\ability_pack_a.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\abilities\assets\native\ability_pack_a.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：6个文件/ID；`abilities__ability_lifesteal`、`abilities__ability_bat`、`abilities__ability_dagger`、`abilities__ability_shuriken`、`abilities__ability_grenade`、`abilities__ability_molotov`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\ability-expansion-v1\records\root-visual-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-01.jpg`。
- 视觉结果：六图保持暖金细饰、象牙白与玉绿主体；物件圆润手绘。匕首图标采用象牙缠柄与玉绿云形护手，与weapons母图中的对应实体设计不一致，列为受控新候选比较项。

## 02 · ability_pack_b

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\abilities\assets\native\ability_pack_b.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\abilities\assets\native\ability_pack_b.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：6个文件/ID；`abilities__ability_machine_gun`、`abilities__ability_book`、`abilities__ability_aoe_upgrade`、`abilities__ability_cooldown_upgrade`、`abilities__ability_damage_upgrade`、`abilities__ability_ice_skate`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\ability-expansion-v1\records\root-visual-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-01.jpg`。
- 视觉结果：卷轴、玉轮、葫芦、印和靴的金边、青绿玉质及短圆形体连贯；未见需新增原画的明确风格阻断。

## 03 · ability_pack_c

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\abilities\assets\native\ability_pack_c.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\abilities\assets\native\ability_pack_c.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：5个文件/ID；`abilities__ability_lightsaber`、`abilities__ability_machete`、`abilities__ability_knockback_upgrade`、`abilities__ability_projectile_count_upgrade`、`abilities__ability_projectile_speed_upgrade`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\ability-expansion-v1\records\root-visual-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-01.jpg`。
- 视觉结果：铃、符签、飞羽、玉环和弯刃均为同类青绿/象牙/暖金手绘；轮廓可区分，未见明确风格阻断。

## 04 · fx_explosion

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\fx_explosion.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\fx_explosion.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：6个文件/ID；`combat__fx_explosion_00`、`combat__fx_explosion_01`、`combat__fx_explosion_02`、`combat__fx_explosion_03`、`combat__fx_explosion_04`、`combat__fx_explosion_05`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\combat-visual-review.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\fx-playback-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-01.jpg`。
- 视觉结果：六阶段由小火芯至云团/玉碎片扩张再消散；象牙云与朱橙强调符合既有特效，首帧小并非漏图。静态联系表不替代实际播放验收。

## 05 · fx_firefield

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\fx_firefield.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\fx_firefield.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：6个文件/ID；`combat__fx_firefield_00`、`combat__fx_firefield_01`、`combat__fx_firefield_02`、`combat__fx_firefield_03`、`combat__fx_firefield_04`、`combat__fx_firefield_05`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\combat-visual-review.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\fx-playback-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-02.jpg`。
- 视觉结果：六阶段地面云盘和火焰有真实形状变化，玉绿/象牙云盘与暖橙火焰协调；静态联系表不替代接地/播放验收。

## 06 · particles

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\particles.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\particles.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：6个文件/ID；`combat__particle_ivory_cloud`、`combat__particle_gold_spark`、`combat__particle_jade_leaf`、`combat__particle_cinnabar_flame`、`combat__particle_jade_glow`、`combat__charge_warning_brush`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\combat-visual-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-02.jpg`。
- 视觉结果：象牙云、金星、玉叶、火焰、软光与细长风迹为功能各异的辅助粒子，软光模糊属用途；未见明确风格阻断。

## 07 · pickups

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\pickups.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\pickups.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：9个文件/ID；`combat__xp_white_1`、`combat__xp_blue_2`、`combat__xp_green_10`、`combat__xp_red_50`、`combat__money_bronze_1`、`combat__money_silver_2`、`combat__money_gold_5`、`combat__money_pouch_30`、`combat__money_bag_50`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\combat-visual-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-02.jpg`。
- 视觉结果：四色经验晶体、三色钱币和两种钱袋区分清楚；轮廓简练并延续暖金/青绿物件语汇，未见明确风格阻断。

## 08 · projectiles_a

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\projectiles_a.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\projectiles_a.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：6个文件/ID；`combat__proj_wind_blade`、`combat__proj_jade_bolt`、`combat__proj_thunder_dart`、`combat__throw_grenade`、`combat__proj_jade_fragment`、`combat__throw_fire_flask`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\combat-visual-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-02.jpg`。
- 视觉结果：飞刃、玉矢、符弹、火瓶等保留玉/金/象牙物件手绘；无邻格串入，未见明确风格阻断。

## 09 · projectiles_b

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\projectiles_b.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\projectiles_b.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：6个文件/ID；`combat__boom_jade_ring`、`combat__boom_flying_knife`、`combat__orbit_dao_book`、`combat__enemy_paper_dart`、`combat__enemy_return_disc`、`combat__enemy_lob_orb_pending`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\combat-visual-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-03.jpg`。
- 视觉结果：玉环、飞刀、道书与朱砂敌弹有同类笔触/金边；敌弹红棕配色与玩家玉绿区分属功能用途，未自动判为风格偏离。

## 10 · weapons

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\weapons.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\combat\assets\native\weapons.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：5个文件/ID；`combat__weapon_sword`、`combat__weapon_mace`、`combat__weapon_dagger`、`combat__emitter_talisman_case`、`combat__emitter_thunder_launcher`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\combat-visual-review.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-03.jpg`。
- 视觉结果：五实体武器/发射器整体材质连贯。但对应匕首是直玉绿柄与纯暖金护手；ability_dagger图标为象牙缠柄与玉绿云护手。建议只制作该身份统一的新候选并维持待用户目验，不直接替换正式图。

## 11 · orig_boss01_master_E

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_boss01\orig_boss01_master_E.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_boss01\orig_boss01_master_E.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：3个文件/ID；`original-base__orig_boss01_runtime_E`、`original-base__orig_boss01_portrait`、`original-base__orig_boss01_target`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-03.jpg`。
- 视觉结果：石尊为紧凑短体、圆拳脚、玉云肩甲/太极/暖金装饰的Q版石兽；未见明显脱离同批手绘风格。

## 12 · orig_boss_minor_master_E

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_boss_minor\orig_boss_minor_master_E.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_boss_minor\orig_boss_minor_master_E.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：3个文件/ID；`original-base__orig_boss_minor_runtime_E`、`original-base__orig_boss_minor_portrait`、`original-base__orig_boss_minor_target`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-03.jpg`。
- 视觉结果：铜铃卫以大铃形躯体、短肢、大眼与玉绿甲片构成Q版身份；暖金金属与玉纹同系，未见明确风格阻断。

## 13 · orig_mob01_master_E

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_mob01\orig_mob01_master_E.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_mob01\orig_mob01_master_E.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：3个文件/ID；`original-base__orig_mob01_runtime_E`、`original-base__orig_mob01_portrait`、`original-base__orig_mob01_target`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-04.jpg`。
- 视觉结果：大头短体、符纸衣层和青绿帽形清楚；朱砂纹样为装饰而非输入文字，不见明确风格阻断。

## 14 · orig_mob02_master_E

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_mob02\orig_mob02_master_E.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_mob02\orig_mob02_master_E.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：3个文件/ID；`original-base__orig_mob02_runtime_E`、`original-base__orig_mob02_portrait`、`original-base__orig_mob02_target`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-04.jpg`。
- 视觉结果：大头短身的苔石小魁，圆块石纹、玉云眉和嫩叶保持Q版比例与同系色材，未见明确风格阻断。

## 15 · orig_mob03_master_E

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_mob03\orig_mob03_master_E.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_mob03\orig_mob03_master_E.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：3个文件/ID；`original-base__orig_mob03_runtime_E`、`original-base__orig_mob03_portrait`、`original-base__orig_mob03_target`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-04.jpg`。
- 视觉结果：灯芯小魅为圆灯体、大眼、玉绿檐盖与三穗；轮廓独特且与同批比例语言一致，未见明确风格阻断。

## 16 · orig_mob04_master_E

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_mob04\orig_mob04_master_E.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\orig_mob04\orig_mob04_master_E.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：3个文件/ID；`original-base__orig_mob04_runtime_E`、`original-base__orig_mob04_portrait`、`original-base__orig_mob04_target`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-04.jpg`。
- 视觉结果：竹甲小妖大头短肢、竹叶冠、藤盾与玉绿衣饰协调；没有明显脱离手绘Q版身份。

## 17 · ability_icons_atlas

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\ability_icons_atlas.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\ability_icons_atlas.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：8个文件/ID；`original-base__icon_sword`、`original-base__icon_protection`、`original-base__icon_gourd`、`original-base__icon_thunder`、`abilities__icon_gourd`、`abilities__icon_sword`、`abilities__icon_thunder`、`abilities__icon_protection`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-05.jpg`。
- 视觉结果：四基础图标的玉剑、护盾、葫芦与雷符采用同系青绿/象牙/金边；四图另按字节复用到abilities，属于4个额外文件ID而非新原画。

## 18 · chest_states_atlas

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\chest_states_atlas.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\chest_states_atlas.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：3个文件/ID；`original-base__chest_closed`、`original-base__chest_opening`、`original-base__chest_open`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-05.jpg`。
- 视觉结果：共用宝箱三态的青绿面、暖金边与开盖层次一致；未见需补画的状态或明确风格阻断。

## 19 · clean_panel_native

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\clean_panel_native.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\clean_panel_native.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：2个文件/ID；`original-base__panel_surface`、`original-base__panel_small`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-05.jpg`。
- 视觉结果：象牙暖纸面板、窄金边与玉绿卷云角饰连贯；保持既有UI面板来源，不因纯文历史强行重画。

## 20 · consumable_icons_atlas

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\consumable_icons_atlas.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\consumable_icons_atlas.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：4个文件/ID；`original-base__item_bomb`、`original-base__item_magnet`、`original-base__item_heal`、`original-base__item_regen`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-05.jpg`。
- 视觉结果：球形炸弹、金铃、桃和药瓶有同系短圆形体与手绘金饰，功能轮廓可区分；未见明确风格阻断。

## 21 · hero_roster_atlas

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\hero_roster_atlas.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\hero_roster_atlas.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：3个文件/ID；`original-base__hero_daotong`、`original-base__hero_lingyi`、`original-base__hero_leixiu`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-06.jpg`。
- 视觉结果：道童、灵医和雷修均大头短身、玉绿/象牙道服与暖金细节；三名身份清楚。同批原画窄分栏留白问题已有技术导出记录，不在此补造新输入。

## 22 · ui_kit_atlas

- 源母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\ui_kit_atlas.png`
- 真实生成记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\sources\original-base\assets\ui-kit\ui_kit_atlas.png.generation.json`
- 历史实际参考图：无；当前缺少实际附图记录，保持原事实。
- 正式派生：6个文件/ID；`original-base__panel_main`、`original-base__card_normal`、`original-base__card_selected`、`original-base__title_plate`、`original-base__button_primary`、`original-base__button_secondary`。
- 既有验收：existing formal manifest art-reviewed; final-acceptance true; native source visual statement recorded separately。
- 证据：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\final-acceptance.json`；`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\complete-art-manifest.json`。
- 本次实际查看：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\previews\history-reference-review\sources-06.jpg`。
- 视觉结果：六面板/控件的象牙纸面、玉绿填充和金边同系；无明确风格阻断。九宫格和运行伸缩仍以接入验证为准。
