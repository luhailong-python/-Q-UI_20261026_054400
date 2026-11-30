# 74项保留资源与131张UI的证据重新核对

这次仅新增审计文件，未修改旧ledger、manifest、正式PNG、冻结UI或Git；没有网络或F盘读取。项目内每个当前正式文件、原来源记录和布局均实际读取并校验SHA。

## 结论与口径

74个旧“逐调用附图未确认”不能一概当成纯文图或无参照设计。重新查找本项目更早记录后：

| 当前可证实分类 | 74项中数量 | 证据边界 |
|---|---:|---|
| generation/receipt有明确referenced_image_paths | 9 | 5个庭院/示范人物ID来自3图；4按钮状态来自1状态母图，正常底图的祖先调用仍未证 |
| 真实会话输入receipt+2张输入的路径/用途记录 | 13 | 6宠物母图的静态/头像/目标导出；会话JPEG原字节SHA未在此补造 |
| 当时generation明确写num_last_images_to_include=1，但绝对身份/缩略图SHA不全 | 8 | team-ui-v2母图的8个技术裁片；保留角色级证据，不编造绝对输入路径 |
| 确定性程序遮罩/描边，无AI调用 | 3 | overlay_dim、cooldown_mask、slot_selection |
| 已验技术引用/裁切有源图SHA，但母图调用尚未证明 | 39 | 不是“无参考设计”；是生成调用证据缺口 |
| reference列表声明风格图，但无真实transport参数或receipt | 2 | equipment icon_sword/icon_boots；不把声明升级为实际附图 |

故：22项找到结构化参数或调用回执，另8项找到当时会话附图说明，3项为程序资源，仍41项需保留原调用未确认。**不能把74都改为已附图，也不能把41都改为纯文。**

如主清单此前为166个最近源附图、74未确认、2程序，则更精确的当前242分类是：188结构化参数/receipt已记录最近母图输入、8会话附图说明但绝对身份未全证、41原调用未确认、5程序资源。若将会话说明一起统计，可写196个“有附图记录（含8个仅角色级说明）”，必须附上上述分层，不能写196个输入原字节全验。

## 来自多少母图

74项可定位到32个来源根组：29个图片根组、3个程序配方。图片根组中11组有最近附图调用或明确会话说明，余18组只是导出metadata中的源路径/独立文件根，**并不能证实它们恰好是18次原AI调用**。来源根组列表见source-groups.csv；每项当前文件SHA、证据绝对路径及SHA、参数、参考身份/用途与可达范围见audit.json / assets-74.csv。

## 131张冻结UI

131张都有对应.layout.json，当前PNG、原E盘源PNG及layout绑定SHA全部匹配。109张原UI与22张功能UI均写明Static composition，即已验PNG的九宫格/透明叠加/独立文本排版，**不是131次独立AI生成**。全131张layout的技术引用图片路径在本项目内均可达。

因此UI逐图应写“技术组合；参考为layout中的实际图片路径及SHA；上游图像生成参考按各母图记录追溯”。不该给这些排版图虚构referenced_image_paths，也不必重画131张来消除一个不存在的独立AI调用。ui-131.csv逐图列出当前路径、SHA、layout证据和实际排版输入。

## 视觉复核

已实际查看49控件联系表、按钮状态、六宠物身份总览、两庭院原图与hero_demo原图。未见明确必须重画的新增风格阻断。暖纸/青绿/暖金边材质连贯；宠物多色躯体属于身份差别，庭院属于UI景而非战斗地面。此结论是上述实际可见范围，不冒称逐像素重验全部74或131画面。完整查看范围见visual-read.json。

## 剩41项的最小行动

先回收缺失源记录，保留其批准复用状态；不能因“缺逐调用证明”直接等同“没有参照”。本项目副本只包含部分导出manifest，原母图生成记录不全。如果要以后每个当前采用的绘制母图都有可复现的实际附图输入，可在另层制作下列候选，逐批目验批准后再切片进入运行覆盖层；原131 UI与冻结ZIP不覆写：

- 属性UI五组母图覆盖24项（01-plates7、02-main-window1、03-content-window1、05-ornaments3、06-attribute-fields12）。
- 邮件奖励/空槽两组清理母图覆盖5项（mail-clean-skin4、mail-controls-clean1）。
- 装备图标一组覆盖2项（sword/boots），checkbox可一张状态对候选覆盖2项。
- 邮件八个独立旧物件可按物件/徽记分两组新母图覆盖8项；这两批是新候选生产分组，不冒称当年只有两次调用。

即新候选制作可规划约11个受控母图批次覆盖41项，仍必须实际打开并附入当前已验同类图，记录真实输出和逐图参考，且不自动采用。若只要求“目前所有图都有可追溯参照”，已验技术引用与程序组合应被如实单列，而非通过重画去改写过去。

## 剩余18来源根组

以下源路径只按原记录照录；qdao_ui_style_recut_v10相对路径没有可证明的原绝对母图位置，未擅自补全。每个正式ID前缀为preserved-ui__。

- `qdao_ui_style_recut_v10/source/01-plates.png`：7项；`preserved-ui__button_primary`、`preserved-ui__button_scheme`、`preserved-ui__button_secondary`、`preserved-ui__card_normal`、`preserved-ui__card_selected`、`preserved-ui__tab_horizontal`、`preserved-ui__title_plate`。
- `designs/equipment-ui-20261008/sprites/checkbox_off.png`：1项；`preserved-ui__checkbox_off`。
- `designs/equipment-ui-20261008/sprites/checkbox_on.png`：1项；`preserved-ui__checkbox_on`。
- `qdao_ui_style_recut_v10/source/05-ornaments.png`：3项；`preserved-ui__divider`、`preserved-ui__notice_icon`、`preserved-ui__tassel`。
- `qdao_ui_style_recut_v10/source/06-attribute-fields.png`：12项；`preserved-ui__dropdown_arrow`、`preserved-ui__item_slot_frame`、`preserved-ui__section_header`、`preserved-ui__slider_fill`、`preserved-ui__slider_thumb`、`preserved-ui__slider_track`、`preserved-ui__stat_field`、`preserved-ui__step_minus`、`preserved-ui__step_plate`、`preserved-ui__step_plus`、`preserved-ui__tab_vertical_normal`、`preserved-ui__tab_vertical_selected`。
- `E:\work\image\designs\mail-ui-v1\fidelity-20261016\art\mail-controls-clean.png`：1项；`preserved-ui__item_slot_tile`。
- `designs/mail-ui-v1/assets/lantern.png`：1项；`preserved-ui__lantern`。
- `qdao_ui_style_recut_v10/source/02-main-window.png`：1项；`preserved-ui__panel_main`。
- `qdao_ui_style_recut_v10/source/03-content-window.png`：1项；`preserved-ui__paper_tile`。
- `designs/mail-ui-v1/assets/round_badge_compass.png`：1项；`preserved-ui__badge_compass`。
- `designs/mail-ui-v1/assets/round_badge_lotus.png`：1项；`preserved-ui__badge_lotus`。
- `designs/mail-ui-v1/assets/round_badge_taiji.png`：1项；`preserved-ui__badge_taiji`。
- `designs/equipment-ui-20261008/equipment-icons.png`：2项；`preserved-ui__icon_boots`、`preserved-ui__icon_sword`。
- `designs/mail-ui-v1/assets/icon-pill.png`：1项；`preserved-ui__icon_gourd`。
- `designs/mail-ui-v1/assets/icon-chest.png`：1项；`preserved-ui__icon_pavilion`。
- `designs/mail-ui-v1/assets/icon-scroll.png`：1项；`preserved-ui__icon_scroll`。
- `designs/mail-ui-v1/assets/icon-talisman.png`：1项；`preserved-ui__icon_talisman`。
- `E:\work\image\designs\mail-ui-v1\fidelity-20261016\art\mail-clean-skin.png`：4项；`preserved-ui__reward_coin_tile`、`preserved-ui__reward_crystal_tile`、`preserved-ui__reward_gourd_tile`、`preserved-ui__reward_mooncake_tile`。
