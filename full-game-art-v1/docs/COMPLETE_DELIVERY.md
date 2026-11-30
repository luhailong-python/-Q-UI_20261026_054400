# 一符镇万妖 · 全游戏美术统一交付

2026-11-29用户明确本轮“只要做完图”。当前配置所需美术图片已齐，交付包括原完整美术与正式名称/Logo，以及已采用的v3运行替换。完整战斗玩法和设备终验属于独立工程工作，不作为图片交付完成的阻塞，也不表述为还欠美术图。

**当前采用状态以 [v3正式接入说明](REFERENCE_RUNTIME_V3_20261128.md) 为准。** 用户已确认26组视觉方向，115个运行ID完成正式归一并接入Unity；匕首已独立获批采用。v3专项与原13项PlayMode复测均通过，报告见 `../../unity-project-v1/IntegrationReports/v3-reference-refresh/`。下表仍为242个运行ID，替换不会增加ID总数。既有逐项美术验收与历史来源记录保留。

[REVIEW_STAGE_20261128.md](REVIEW_STAGE_20261128.md) 是早期阶段快照，其中“匕首待目验/未采用”和“Search异常导致未通过”描述当时状态；后续修复及采用已由v3记录覆盖，不能作为当前未完成项。历史纯文生图母图的实际空输入不改写。

| 内容 | 已交付 |
|---|---|
| 正式PNG | 242张：235张游戏美术 + 7张Logo/徽记及尺寸版本 |
| 横竖UI设计与状态图 | 131张，保留原像素 |
| 角色与怪物 | 3角色、6普通怪、2首领，共11身份 |
| 必需身体动作 | 11组原创行走/浮游循环，共44张正式帧 |
| 能力与战斗美术 | 21类能力图标，配套武器、弹体、粒子、爆裂、流火、引力井 |
| 拾取与物件 | 4档经验、5档钱币、4消耗品、共用宝箱三态 |
| 场景与辅助图 | 战斗重复地面、噪声、方向标记、阴影、白闪 |
| 字体 | 两套字体及对应OFL许可，正文/标题回退规则已附 |

当前运行规格、来源与SHA以 `records/runtime-art-manifest-v3.json` 为索引；`records/complete-art-manifest.json` 和 `assets/complete-asset-list.csv` 保留原冻结基线。原批次清单保留以便溯源，不会把本次合并打包说成新画了242张原画。

## 查看与使用

- `previews/index.html`：动作、全角色叠加、地面和特效播放入口。
- `previews/all-actors-walk-contact.jpg`：11身份的四姿势浅深底总览。
- `branding-v1/README.md`：主Logo、符印徽记与多尺寸透明PNG。
- `docs/UNITY_IMPORT.md`：Sprite、Pivot、九宫格、字体与纹理导入建议。
- `docs/ACCEPTANCE.md`：实际验收证据、保留的地面诊断和原画差异。

动作按每身份4张独立AI关键姿势组成分格循环，保留既有浅深底和正常/半速审片记录。Unity接入已实际编译/导入、生成Prefab/动画/场景；v3专项及原13项PlayMode复测通过，`editorSessionClean=true`，错误数组为空。早期Search首次索引竞态及失败回执保留为历史，现已修正审片启动时序。详情见 `../../unity-project-v1/README.md`。这些检查证明美术资源接入；完整战斗玩法与实体设备终验仍未执行，不影响本轮图片交付结论。

原完整包合并本项目已采用成果与品牌文件，未重画131张UI，当时未读写F盘；后续v3按获批参考流程制作并采用，逐图事实见v3说明。美术快照已提交并Push至 `codex/deliver-yifu-zhen-wanyao-lfs`，后续工程与说明在 `codex/unity-art-integration-v1` 继续。旧本地Git历史已按用户要求删除，工作素材保留。

完整包：`delivery/yifu_zhen_wanyao_complete_art_20261029.zip`；同名`.zip.sha256`为包校验值，逐文件打包记录保存在`records/complete-delivery-package.json`。ZIP保持原字节，包内“未提交”等文字是打包时的历史状态；当前以本仓库说明为准。最新重新校验结果见 `records/complete-art-verification.json`，可用 `source/verify_complete_delivery.py` 重跑图片、原UI、动作验收对应帧、字体、ZIP全部1045条目及已提交LFS指针检查。

恢复当前采用图片时，再将 `delivery/yifu_zhen_wanyao_reference_runtime_v3_20261128.zip` 解压到同一 `yifu_zhen_wanyao_art/` 根目录；该增量包包含115项正式替换及对应来源、参考和验收证据。原冻结ZIP不改写。
