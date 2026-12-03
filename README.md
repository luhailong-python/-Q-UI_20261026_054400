# 一符镇万妖 · 道家Q版游戏美术

最新交付已整理为[一份完整已采用图片包](full-game-art-v1/delivery/yifu_zhen_wanyao_complete_approved_pictures_v1_20261203.zip)，解压后直接打开 `yifu_zhen_wanyao_art/index.html`，无需叠加旧包。[统一离线图库](full-game-art-v1/final-picture-delivery-v1-20261203/index.html)收齐242个运行图片ID、131张春节UI及30人90张原画／头像／图鉴卡面，并附11组44帧动作规格、两款字体及OFL。[当前统一交付说明](full-game-art-v1/docs/COMPLETE_APPROVED_PICTURES_20261203.md)。本轮只整理已采用字节与交付依赖，不新增AI图片、不改历史生成记录。

按2026-11-29用户“只要做完图”的范围，当前配置所需图片已完成：242个正式运行ID、131张UI、11身份44帧，373张图片解码及逐项SHA匹配。26组新母图已归一为115个正式替换，Unity导入与审片通过。完整游戏玩法与设备终验属于独立范围，不作为本轮图片交付的欠项。[当前图片完成记录](full-game-art-v1/records/picture-delivery-acceptance-20261129.json)

2026-11-30用户已明确确认采用[131张道家Q版春节界面](full-game-art-v1/spring-ui-v1-20261130/index.html)及三国、水浒、西游各10名人物的全身原画、[30张专用头像](full-game-art-v1/candidates/classic-main-cast-30-v1-20261130/portraits-v1/README.md)和[30张图鉴卡面](full-game-art-v1/candidates/classic-main-cast-30-v1-20261130/cards-v1/index.html)。[v4正式图片选择](full-game-art-v1/records/picture-art-selection-v4-20261130.json)记录242运行图片ID的当前选择（35项春节UI资源覆盖）、131张春节界面和90张人物图库图片；原11角色44帧继续采用，未新增玩法角色配置。[用户采用确认](full-game-art-v1/records/visual-adoption-20261130.json)按成图SHA生效，原生成史、旧冻结图和Unity证据未改。本轮新生成均实际附入同类参考，131页文字与新饰件重叠0。[无损图片包](full-game-art-v1/delivery/yifu_zhen_wanyao_spring_ui_and_portraits_stage_20261130.zip)与[采用确认小补丁](full-game-art-v1/delivery/yifu_zhen_wanyao_spring_ui_adopted_metadata_20261130.zip)分别保存像素和最新采用状态，避免重传全部原图。[当前图片终版范围与恢复说明](full-game-art-v1/docs/ART_PICTURE_STATUS_20261130.md)

远端 `codex/reference-refresh-runtime-v3` 已上传全部v3正式资源和114MB增量ZIP，提交8ffd48fde276875a670c288877d294556542bb93及ZIP的LFS下载动作已核验；此前 `codex/reference-runtime-v3-sources` 仍保留源文件备份。新说明、追溯结果及扩展候选在完整交付分支后续正常提交，不改写既有历史。

[采用后的实际恢复与离线验收](full-game-art-v1/records/spring-ui-approved-browser-qa-20261130.json)：无损图片包842项与采用补丁13项真实恢复成功，源目录和恢复目录每轮221张图片解码、三组图库44项检查通过。

[最新逐图参考追溯](full-game-art-v1/records/reference-evidence-recheck-20261129/README.md)：242项中188项有明确参数或回执，8项有当时会话附图说明但绝对身份未全证，41项是已验复用、母图调用未确认，5项为程序资源。131张UI均为有实际图片依赖的技术排版，不能冒称131次独立AI调用，也不把未确认历史补记成曾附图。

新增名著人物系列现有[12人离线预览](full-game-art-v1/candidates/classic-heroes-expansion-20261130/index.html)：三国关羽/诸葛亮/赵云/张飞，水浒武松/林冲/鲁智深/扈三娘，西游孙悟空/唐僧/猪八戒/沙悟净。本轮9张新图加上一批3张按字节复用，均为独立透明静态候选；未并入原11身份或既有242个ID，不使用三国志11造型或图片。[12人透明PNG轻量包](full-game-art-v1/delivery/yifu_zhen_wanyao_classic_heroes_12_candidates_20261130.zip) · [本批逐图参考与检查](full-game-art-v1/candidates/classic-heroes-expansion-20261130/README.md)

当前进一步完成[30名主要人物预览](full-game-art-v1/candidates/classic-main-cast-30-v1-20261130/index.html)，每部10名，18新制+12原图复用。新增刘备、曹操、孙权、吕布、周瑜、貂蝉；宋江、吴用、李逵、晁盖、燕青、公孙胜；小白龙、观音、牛魔王、铁扇公主、红孩儿、白骨精。[30人透明PNG包](full-game-art-v1/delivery/yifu_zhen_wanyao_classic_main_cast_30_candidates_20261130.zip) · [逐图真实参考](full-game-art-v1/candidates/classic-main-cast-30-v1-20261130/README.md)。当前为可目验的静态原画选择，不冒称三部小说全部人物或新增完整动作套组，原242运行ID/131UI及先前图片均保持不变。

Unity下一阶段已启动：[接入工程与实际验证状态](unity-project-v1/README.md)。本地旧Git已清理，仅从当前交付快照继续；缓存/Library等不纳入版本。

已完成并验收的本地美术交付，对应固定功能基线与已确认演示扩展。正式名称与Logo已纳入本仓库。

- **242张正式PNG**：235张游戏美术与7张Logo/徽记尺寸版本。
- **131张横竖UI与状态图**，保持已确认原像素。
- **3角色、6普通怪、2首领**，11组原创行走/浮游循环、44张正式帧。
- 21类能力图标，武器/弹体/粒子/特效，经验/钱币/消耗品/宝箱，战斗地面与辅助图，两套字体及OFL。

[统一交付说明](full-game-art-v1/docs/COMPLETE_DELIVERY.md) · [逐图统一清单](full-game-art-v1/records/complete-art-manifest.json) · [Unity导入建议](full-game-art-v1/docs/UNITY_IMPORT.md)

最新全量复核：[图片、原UI、动作证据、字体、ZIP与已提交LFS指针校验](full-game-art-v1/records/complete-art-verification.json)。冻结成品已复核；当前Unity导入和审片通过，真实战斗及设备表现仍待验。

[下载完整美术ZIP](full-game-art-v1/delivery/yifu_zhen_wanyao_complete_art_20261029.zip) · [ZIP SHA-256](full-game-art-v1/delivery/yifu_zhen_wanyao_complete_art_20261029.zip.sha256) · [包内逐文件校验记录](full-game-art-v1/records/complete-delivery-package.json)

![11身份动作总览](full-game-art-v1/previews/all-actors-walk-contact.jpg)

![游戏Logo](full-game-art-v1/branding-v1/assets/yifu-zhen-wanyao-logo-primary.png)

## 交付边界

身体动作为每身份4张独立绘制关键姿势组成的分格循环，已做正常/半速与浅深底美术审片。Unity已真实导入、编译并生成Prefab/动画/场景，审片13项和匕首专项通过；完整业务、战斗流程与设备验证尚未完成。具体保留的原画差异与地面诊断见[验收说明](full-game-art-v1/docs/ACCEPTANCE.md)。

美术交付快照只收最终采用资源、原画来源、提示词、规格与验收证据，后续Unity工作在 `codex/unity-art-integration-v1` 分支继续。未上传早期废弃怪物408帧或参考代码子仓库。早期批次ZIP只保留为本地文件；交付以统一完整ZIP为准。旧本地main历史已按要求删除，已推送的美术快照保留。

## 获取大交付包

ZIP通过Git LFS保存。使用已安装Git LFS的Git客户端克隆此分支，必要时在仓库中执行 `git lfs pull` 获取真实ZIP；GitHub网页也可从上方下载链接取文件。图片、字体和ZIP均通过Git LFS保存；克隆后请确认Git LFS已安装并执行 `git lfs pull`，取回真正的PNG/字体/ZIP。仓库原始Git树中的LFS指针仅用于版本管理，不是运行时素材。
