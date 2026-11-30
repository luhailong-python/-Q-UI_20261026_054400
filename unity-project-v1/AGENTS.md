# Unity接入阶段

2026-11-29用户明确本轮“只要做完图”。当前配置所需美术图片已齐，26组视觉方向已确认，115个运行ID已正式采用并接入Unity。当前采用及验证以 `../full-game-art-v1/docs/REFERENCE_RUNTIME_V3_20261128.md`、`IntegrationReports/v3-reference-refresh/` 为准。本轮仅完成图片交付，不开展新战斗玩法代码；完整游戏战斗和实体设备终验独立保留未执行，不作为还欠美术图或图片交付阻塞。

Unity运行资源使用本项目最终美术，不把外部参考图或上游游戏图片直接混入运行素材。2026-11-27用户指定的F盘/E盘共享图片允许按 `../full-game-art-v1/docs/REFERENCE_IMAGE_WORKFLOW.md` 只读查看并作为美术生成参考；每次生图/编辑前实际打开并作为图像输入，逐图交付参考清单。原美术目录只读。本目录允许C#、Unity设置、场景与Prefab构建工具。

2026-11-28已实际使用 `E:\u3d\6000.6.0f1\Editor\Unity.exe` 编译/导入并生成接入资产，不再沿用旧“无编辑器”结论。v3专项及原13项PlayMode复测均通过，`passed=true`、`editorSessionClean=true`，错误数组为空；真实运行及横竖RenderTexture证据见 `IntegrationReports/v3-reference-refresh/playmode-review.json`、`original-thirteen-check-review.json` 和已绑定截图记录。早期UnityEditor.Search首次索引异常及`passed=false`是历史复现，审片启动时序已修正，保留旧失败记录，不将旧失败误写为当前结果。匕首已独立获批采用，26组不再是待采用候选。真实战斗游戏与设备未验。

所有阶段声明区分：磁盘资源校验、代码语法检查、Unity编译、Editor导入、播放/设备验收。后四项未执行不得标成功。本阶段场景是接入审片场景，不冒称已完成战斗业务或整款可玩游戏。
