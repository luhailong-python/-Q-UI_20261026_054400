# 一符镇万妖 · 全游戏美术统一交付

当前成品库覆盖已确认的游戏美术范围，既有逐项美术验收与来源记录保留。本统一包收齐原游戏美术和正式名称/Logo，不需要另外寻找品牌补充包。

**2026-11-28当前阶段：全量审片与Unity接入验证。整款游戏终版尚未验收。** 新增的匕首一致性候选待用户目验，未纳入下表242张成品；历史22张纯文生图母图的实际空输入不改写。最新修复、逐组追溯、阶段补充包和真实游戏画面待验项见 [REVIEW_STAGE_20261128.md](REVIEW_STAGE_20261128.md)。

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

逐图规格、来源与SHA以 `records/complete-art-manifest.json` 和 `assets/complete-asset-list.csv` 为统一索引。原批次清单保留以便溯源，不会把本次合并打包说成新画了242张原画。

## 查看与使用

- `previews/index.html`：动作、全角色叠加、地面和特效播放入口。
- `previews/all-actors-walk-contact.jpg`：11身份的四姿势浅深底总览。
- `branding-v1/README.md`：主Logo、符印徽记与多尺寸透明PNG。
- `docs/UNITY_IMPORT.md`：Sprite、Pivot、九宫格、字体与纹理导入建议。
- `docs/ACCEPTANCE.md`：实际验收证据、保留的地面诊断和原画差异。

动作按每身份4张独立AI关键姿势组成分格循环，保留既有浅深底和正常/半速审片记录。Unity接入本轮已实际编译/导入、生成Prefab/动画/场景，并运行13项审片功能检查及横竖渲染；编辑器Search索引异常仍使整体验证未通过，真实战斗与设备验收待完成。详情见 `../../unity-project-v1/README.md` 与本轮阶段说明，不能据此标记整款终版。

本次交付只合并本项目已采用成果与新增品牌文件，未重画131张UI，未读写F盘。美术快照已提交并Push至 `codex/deliver-yifu-zhen-wanyao-lfs`，后续工程与说明在 `codex/unity-art-integration-v1` 继续。旧本地Git历史已按用户要求删除，工作素材保留。

完整包：`delivery/yifu_zhen_wanyao_complete_art_20261029.zip`；同名`.zip.sha256`为包校验值，逐文件打包记录保存在`records/complete-delivery-package.json`。ZIP保持原字节，包内“未提交”等文字是打包时的历史状态；当前以本仓库说明为准。最新重新校验结果见 `records/complete-art-verification.json`，可用 `source/verify_complete_delivery.py` 重跑图片、原UI、动作验收对应帧、字体、ZIP全部1045条目及已提交LFS指针检查。
