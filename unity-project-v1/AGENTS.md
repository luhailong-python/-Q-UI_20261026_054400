# Unity接入阶段

Unity运行资源使用本项目最终美术，不把外部参考图或上游游戏图片直接混入运行素材。2026-11-27用户指定的F盘/E盘共享图片允许按 `../full-game-art-v1/docs/REFERENCE_IMAGE_WORKFLOW.md` 只读查看并作为美术生成参考；每次生图/编辑前实际打开并作为图像输入，逐图交付参考清单。原美术目录只读。本目录允许C#、Unity设置、场景与Prefab构建工具。

2026-11-28已实际使用 `E:\u3d\6000.6.0f1\Editor\Unity.exe` 编译/导入并生成接入资产，不再沿用旧“无编辑器”结论。PlayMode真实运行与横竖RenderTexture截图见 `IntegrationReports/playmode-review.json`；13项功能检查通过，但UnityEditor.Search索引异常仍保留，整体验证passed=false，不能隐去或改称全程无错。真实战斗游戏与设备未验。

所有阶段声明区分：磁盘资源校验、代码语法检查、Unity编译、Editor导入、播放/设备验收。后四项未执行不得标成功。本阶段场景是接入审片场景，不冒称已完成战斗业务或整款可玩游戏。
