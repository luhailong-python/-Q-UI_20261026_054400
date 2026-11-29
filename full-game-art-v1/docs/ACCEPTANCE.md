# 美术交付验收

本批范围是固定commit `01f8c76e40f52b853117f436d6d3d08f80a41506` 对应的全部游戏图片、美术与已确认演示任务扩展。当前交付仓库为 `luhailong-python/-Q-UI_20261026_054400`。131张旧UI保持原像素；新增游戏美术均使用本项目原创来源。

核心美术汇总：235张正式图片、131张横竖设计/状态图、11个身体身份、11组4姿势行走共44帧、21类能力图标、4档经验/5档钱、4类消耗品、宝箱三态、战斗场景、弹体/武器/粒子/特效与辅助纹理。后来已完成正式名称“一符镇万妖”及7张Logo/徽记导出，统一交付总计242张正式PNG；品牌验收见 `branding-v1/records/acceptance.json`。数量是交付文件数，不冒充独立原画数量。

核心美术最终判定与逐图SHA：`records/final-acceptance.json`、`records/final-resource-manifest.json`；含品牌的统一索引为 `records/complete-art-manifest.json`。动作须以 `walk-playback-review.json` 当前帧SHA匹配为准。静态功能审计文档中的“缺失”是制作前快照，当前状态由最终记录覆盖。最新磁盘与完整ZIP复核见 `records/complete-art-verification.json`，绑定既有实际审片记录，不冒称本次重新播放验收。

## 实际检查

- 131张设计图逐张与原E盘图做字节哈希核对，保持现有UI像素。
- 11组原画均检查身份、持物同手、接触腿和抬腿交替；灯芯小魅检查原有壳体、两条带和三穗的真实变化。错误旧稿保留在工作目录，没有当作运行时帧。
- 注册后的正式帧检查浅米、深玉底，正常/半速播放、逐帧与首尾恢复；全角色叠加在移动重复地面复核。记录中明确区分原画检查和播放验收。
- PNG解码、尺寸、真实Alpha、留白、源/正式哈希、帧时长、Pivot与Border均核对。字体本体和两份OFL验证，正文缺字0；装饰标题缺字时整条回退正文。
- 独立ZIP含正式资源、选定原画、来源、设计图、预览、提示词、许可与导入建议。包CRC及每个解压条目SHA结果见 `records/delivery-package.json` 和ZIP旁SHA文件。

## 公开保留限制

动作是每身份4张独立AI绘制关键姿势组成的有意分格循环，存在轻微手绘造型变化；不是图生视频、连续流体动作或新增run/attack/death套组。工具的实际型号与质量未披露，不将配置目标当返回证据。

地面诊断保留两项WARN（不是未修复图片错误）：

| id | value | threshold / requested | file | 处理 |
|---|---|---|---|---|
| native-size-below-prompt-target | [1254,1254] | requested [2048,2048] | assets/native/env_battle_ground_01.png | 保留原生1254²，不放大或宣称2048原生细节 |
| opposite-edge-not-identical | leftRightMeanAbsRGB 11.144869804382324; topBottomMeanAbsRGB 11.169590950012207 | 0 | assets/native/env_battle_ground_01.png | 实际平铺及移动审片通过；不称数学逐像素无缝 |

Unity接入已在6000.6.0f1真实编译/导入并生成Prefab、动画与场景。13项PlayMode审片功能检查有实际证据，横竖Camera RenderTexture截图已保存；此前Search首次索引竞态已在审片启动时序中修正，完整13项及匕首专项当前均通过且编辑器错误数组为空；真实战斗与设备表现仍待验。技术导入、审片功能、整款终版验收分开记录，最新详情见 `REVIEW_STAGE_20261128.md`。

美术已经Git提交并Push至 `codex/deliver-yifu-zhen-wanyao-lfs`，后续工作在 `codex/unity-art-integration-v1`。旧“未提交”字段保留在原验收JSON及冻结ZIP中，表示当时的历史状态；当前以本说明和已发布分支为准。

## 第二阶段当前状态

用户要求原22组全部实际附参考制作新候选，另4组追溯补齐，共26组；匕首独立获批并接入运行覆盖层。新26组保持待目验/切片/动作兼容验收状态。整库实际参考事实与当前边界见 [第二阶段说明](REFERENCE_REFRESH_STAGE_V2_20261128.md)，不因候选齐全而标整款终版。

## 当前正式运行接入v3

用户已确认26候选视觉方向，115个正式运行ID完成技术归一并进入Unity。专项115资源、27静态、44行走帧、6+6FX、九宫格、地面边值及六张实渲染画面已检查通过；原13项PlayMode复测通过。原UI131张字节保留。逐图实际参考与技术余量见 [v3正式接入说明](REFERENCE_RUNTIME_V3_20261128.md)；整款真实战斗和设备验收仍待验。
