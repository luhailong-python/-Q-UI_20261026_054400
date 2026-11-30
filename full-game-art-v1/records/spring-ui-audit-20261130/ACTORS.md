# 原11身份与30名新人物的适用美术核对

本次只读审计，仅新增本JSON和本文，没有生成/编辑/导出图片、运行新游戏验收或操作Git。人物画法仍是道家Q版。`spring`按春节解释，不是春季；新增春节UI整体验收当前未完成，不能用人物图齐全替代春节UI验收。

## 当前分层

- 原配置11身份：27张静态/头像/目标图及44帧已生成，本次71文件解码/SHA与Unity拷贝匹配；11个Prefab、11个Controller、11个walk及11个idle Clip存在。既有真实Unity专项的11演员/44帧及27静态通过，实际战斗和新春节UI目验未由这些报告证明。
- 21张共用粒子/FX/预警/影子/白闪贴图已核对；Unity专项确实播放两组六帧FX。未把素材存在写成逐角色攻击、受击、死亡触发已验。
- 新30名：每部10名、18新增+12原样复用的透明静态候选，当前不在原11角色catalog/配置。只有单张静态图，不能称30套正式玩法角色美术完成。

## 原11逐身份

| 身份 | 实际静态/头像/目标 | 身体与动作 | 当前缺项/待验 |
|---|---|---|---|
| 青云道童 `hero_daotong` | 立绘1；无独立头像，原选角卡复用walk首帧 | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 清荷灵医 `hero_lingyi` | 立绘1；无独立头像，原选角卡复用walk首帧 | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 玄霆道人 `hero_leixiu` | 立绘1；无独立头像，原选角卡复用walk首帧 | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 青符灵 `orig_mob01` | 立绘1＋头像512²＋目标256² | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 苔玉小魁 `orig_mob02` | 立绘1＋头像512²＋目标256² | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 灯芯小魅 `orig_mob03` | 立绘1＋头像512²＋目标256² | 4帧浮游；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 竹甲小妖 `orig_mob04` | 立绘1＋头像512²＋目标256² | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 桃木小傀 `orig_mob05` | 立绘1＋头像512²＋目标256² | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 玄甲山魈 `orig_mob06` | 立绘1＋头像512²＋目标256² | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 铜铃卫 `orig_boss_minor` | 立绘1＋头像512²＋目标256² | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |
| 玄坛石尊 `orig_boss01` | 立绘1＋头像512²＋目标256² | 4帧行走；停走首帧；左右flipX；Unity审片通过 | 原基线无已知必需图片缺失；实际战斗/新春节UI角色位待验 |

三英雄没有单独头像文件，不能写成“头像PNG已交付”。固定源码选角卡直接使用walkSpriteSequence[0]；若最新春节/队伍/图鉴UI实际加入圆形头像位，应按其裁切窗导出并验收。八怪/首领的512头像和256目标图已经存在，但是否在真实业务中使用仍需对应UI绑定。

## 适用性边界与真实源码证据

- 2D精灵而非3D模型：`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\reference-code\VampireSurvivorsClone\Assets\Scripts\Character\Character.cs` 的SpriteRenderer；当前无需制作模型/骨骼贴图包。
- 原玩家walk：`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\reference-code\VampireSurvivorsClone\Assets\Scripts\Character\Character.cs:95`；左右镜像`:112`；停走重置首帧`:276`。原怪walk与左右镜像：`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\reference-code\VampireSurvivorsClone\Assets\Scripts\Monsters\Monster.cs:70`、`:92`。当前审片 `ArtActor.cs:35`也只做flipX，不是8方向贴图。
- 选角卡：`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\reference-code\VampireSurvivorsClone\Assets\Scripts\Main Menu\CharacterCard.cs:48` 直接把walk首帧赋给characterImage；不会因为角色有姓名就硬需另画头像。
- 受击/死亡：`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\reference-code\VampireSurvivorsClone\Assets\Scripts\Character\Character.cs:213` hitMaterial，`:225`死亡粒子，`:232`材质Wipe；`E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\reference-code\VampireSurvivorsClone\Assets\Scripts\Monsters\Monster.cs:126`白闪、`:143`可空死亡粒子、`:172`回池。独立run/attack/cast/hurt/death身体套组并非固定commit硬需。
- 攻击武器、弹体、抛投、特效按各能力Prefab及实际角色绑定配置，共用资产可复用；不能把30名人物都套成原主角攻击，也不能无绑定就要求30份相同特效。

## 新30正式采用前需分配的美术用途

| 类型 | 现在真实已有 | 正式采用后的适用工作 |
|---|---|---|
| 全身立绘/静态图 | 30张透明候选，技术与既有审片记录通过 | 用户视觉采用，确定对应角色用途与UI占位 |
| 头像/小图标 | 当前30清单无独立头像导出 | 若选角/图鉴/队伍需要，从对应master按实际遮罩与尺寸导出；原生头部细节不够则真实附master补画，不把技术放大说成原生高清 |
| 卡面人物图 | master可复用，未建立专用卡面输出 | 按正式卡槽裁切/布局，文字和共用框分离；30张排版不等于30次AI生图 |
| 玩法精灵、Pivot、朝向 | 当前单视角静态候选 | 先定可玩/NPC/敌人及镜头；需要移动时按既定walk/hover合同补真实动作并验收；镜像或多朝向按实际绑定 |
| run/attack/cast/hurt/death | 未为新30制作，也未配置为逐人硬需 | 仅明确玩法使用且不能由既有材质/粒子/器物运动满足时补画 |
| 武器/弹体/技能FX | 原库共用资产存在，新30尚无正式能力绑定 | 先定角色真实能力和挂点，再判断可共用或需独立造型；不自动给所有人旧攻击 |
| 3D模型 | 无 | 当前2D合同不适用；不把“模型或精灵”同时当两种硬需 |

上述是适用导出/绑定需求，不是已生成成果；本次没有制作30张头像、30张卡面或120张动作帧。

## 精确记录入口

本次11份固定蓝图文件当前SHA均与旧审计记录的01f8c76e40f52b853117f436d6d3d08f80a41506文本快照一致；JSON逐个保留expected/current哈希。

- 当前242选择：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\runtime-art-manifest-v3.json`。
- 原11身份与Unity绑定：`E:\work\image\道家Q版UI_20261026_054400\unity-project-v1\Assets\Resources\DaoArtCatalog.json`；`E:\work\image\道家Q版UI_20261026_054400\unity-project-v1\Assets\Resources\DaoActors`。
- 既有实际11/44及115项专项：`E:\work\image\道家Q版UI_20261026_054400\unity-project-v1\IntegrationReports\v3-reference-refresh\playmode-review.json`，passed/editorSessionClean均true，实际战斗/设备flag仍false。
- 原行走浅深底、正常/半速真实历史审片：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\records\walk-playback-review.json`。
- 新30逐身份主图、真实参考及状态：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\classic-main-cast-30-v1-20261130\main-cast-manifest.json`。
- 本JSON逐身份列实际PNG路径/SHA、Unity复制路径、蓝图与源码行号、当前已验和未适用/待绑定项。

结论：原游戏既定图片基线已经交付；新30仍属静态候选，完整正式角色包尚未建立。最新整体春节UI新要求也尚未验收。二者不能被一句“整款全部美术终版已完成”合并覆盖。
