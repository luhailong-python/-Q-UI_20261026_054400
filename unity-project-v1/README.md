# 一符镇万妖 · Unity资源接入工程 v1

当前已进入原约定的下一阶段。工程目标是把已验收美术变成Unity可用的Sprite、动画、Prefab和可操作审片场景。本批不把美术预览页面冒充游戏，也不将接入预览说成已实现生存战斗业务。

## 已落盘

- 242张PNG已复制到 `Assets/Resources/DaoArt/`；当前115张来自获批v3正式归一层，127张保留冻结基线。匕首的v3引用仍指向已独立获批v2源。冻结旧PNG和ZIP保留原字节。
- 11身份/44帧的动作与静态尺度、真实Pivot、逐帧时长、9宫格Border已转成 `Assets/Resources/DaoArtCatalog.json`。
- 两套中文字体及OFL已复制；运行预览用包内Noto CJK，不依赖Windows系统字体。
- `DaoArtImporter.cs`：Sprite/透明/原生尺寸/PPU128/九宫格，地面与噪声分开按Repeat Texture导入。
- `DaoProjectBuilder.cs`：Unity首次编译导入后生成11个Actor Prefab、11个Animator Controller、11个Walk和11个停走首帧Clip，以及1个ArtIntegration场景。
- `ArtIntegrationPreview.cs`：原风格主标和三名角色选择、全部11动作正常/半速预览、WASD/方向键/触屏拖动移动、停走与左右翻转、相机跟随和重复地面。

**2026-11-28已在真实Unity 6000.6.0f1执行生成器。** `Assets/Resources/DaoActors/` 已生成11个Prefab，`Assets/Generated/Animations/` 已生成22个Clip和11个Controller，`Assets/Scenes/ArtIntegration.unity` 已生成；实际导入报告为 `IntegrationReports/editor-import.json`。首次实测发现PNG被错误导成Cubemap，现已在导入器明确设置Texture2D，修复后的Sprite读取成功。批处理新场景创建也已修复，避免空白未命名场景阻止Additive生成。

`IntegrationReports/playmode-review.json` 来自真实Editor PlayMode：菜单三角色与Logo、11身份的44帧实际Sprite变化、半速、移动/停走/翻转、超出旧100单位边界后的地面跟随共13项功能检查通过。2026-11-28 13:48Z复测的 `passed=true`、`editorSessionClean=true`，`runtimeErrors`和`editorDiagnostics`均为空。

**2026-11-28 17:51Z已完成v3接入后的两项真实复测。** 专项 `IntegrationReports/v3-reference-refresh/playmode-review.json` 逐项核对115个实际Resources贴图/Sprite的SHA、尺寸、pivot和border；27张人物静态/头像/target、11个Animator的44帧变化、两组六帧FX的真实切换、5个实际Sliced控件和Unity解码地面对边差0均通过。`passed=true`、`editorSessionClean=true`，错误数组为空。随后原13项也在当前v3下全部通过，其副本在同目录 `original-thirteen-check-review.json`。

本专项输出六张实际Camera RenderTexture横竖截图，展示27项静态、五项九宫格与十二帧FX、11个Actor和重复地面；已逐张实际打开检查。`bound-evidence.json`绑定115项实际SHA、当前v3manifest、catalog、9个C#源码和六图SHA，`visual-capture-review.json`记录逐图观察。它们证明资源接入审片，不能证明整款战斗、UI业务或实体设备已完成。

`Tools/prepare_project.py`按baseline→v2→v3选择，每项 `sourceLayer`明确保存。它验证v3必须115个唯一已批准ID、冻结基线绑定、原尺寸/pivot/border、源PNG解码及SHA；v3文件须在本工程v3/assets内，只有已批准匕首可沿用v2路径。`validate_disk_project.py`独立重读当前层清单核对实际复制及导入合同。

此前立即进入Play的命令会撞上首次Search索引初始化；批处理与普通编辑器均已真实复现，历史错误保存在 `playmode-review-batch-repro.json` 与 `playmode-review-normal-repro.json`。审片命令现等待Editor启动回调完成再进入Play，没有屏蔽日志或修改全局设置。原因判断与复测证据见 `IntegrationReports/search-startup-race-review.json`。此项修复针对审片命令启动时序。

已批准匕首等比缩小为512×256，真实Alpha与原握持pivot保留；准备脚本读取明确的批准覆盖清单，不会将新图伪装为旧基线。 `IntegrationReports/dagger-override-review.json` 对真实PlayMode的资源SHA、Sprite/Texture2D导入、(104,128)像素pivot及Camera截图检查通过，编辑器会话无错；截图为 `captures/dagger-approved-runtime.png`。此图不是完整战斗截图，也未证明战斗武器挂点业务。

五张横竖审片截图在 `IntegrationReports/captures/`。这些是实际PlayMode对象和UI经Camera RenderTexture渲染的1920×1080/1080×1920图，字体按目标像素重新布局；不是完整战斗游戏截图。移动通过实际控制器方法测试，尚未证明实体键盘、手柄或触屏设备表现。旧disk/syntax JSON保留各次静态检查事实，不能覆盖后来的真实Editor报告。

## 本机环境与打开方法

当前工程版本已升级为实际已安装的6000.6.0f1；可执行文件为 `E:\u3d\6000.6.0f1\Editor\Unity.exe`。Packages锁定实际解析版本，并包含2D Sprite；旧6000.4.5f1只在历史准备记录中保留。不要用资源准备脚本覆盖已经被真实编辑器生成的ProjectSettings或包版本。

1. 在Unity Hub中添加本目录 `unity-project-v1`。
2. 等待Packages与C#完成导入。首次自动执行生成器；也可用菜单“一符镇万妖 → 生成资源接入场景与预制体”。
3. 打开生成的 `Assets/Scenes/ArtIntegration.unity`，按Play，检查选角、全身份动作、半速和移动页。
4. 横向1920×1080、竖向1080×1920分别检查；真实设备与Safe Area仍需后续验收。

批处理入口（将路径替换为真实Unity.exe）：

```powershell
& '实际编辑器目录\Unity.exe' -batchmode -quit -projectPath 'E:\work\image\道家Q版UI_20261026_054400\unity-project-v1' -executeMethod YifuArt.Editor.DaoProjectBuilder.BuildAndValidate -logFile 'E:\work\image\道家Q版UI_20261026_054400\unity-project-v1\IntegrationReports\unity-batch.log'
```

## 当前未完成的下一阶段工作

用户横竖画面目验、真实移动端触控/旋转/安全区/设备表现仍需完成。完整战斗还需怪物波次与伤害、经验/掉落/升级选卡、能力、Boss、任务与原UI业务状态、存档及胜负闭环。本批是资源接入审片阶段，尚不能标记整款游戏终版。

真实PlayMode复测入口为 `YifuArt.Editor.DaoPlayModeReview.Run`，批处理调用时不要加 `-quit`，方法会在完成或失败后主动退出并写报告；`DaoProjectBuilder.BuildAndValidate` 的纯导入批处理可加 `-quit`。

本批v3专项入口为 `YifuArt.Editor.DaoReferenceRefreshReview.Run`，同样不要加 `-quit`；报告写入独立v3-reference-refresh目录。启动先通过Editor延迟回调并等待至少1秒导入/编译空闲，属于当前机器复测通过的时序处理，不是任意慢机器上的Search完成保证。

本次C#与工程设置为本项目新写；没有复制上游图片、代码或第三方场景。冻结美术与131张设计图保持不变，获批匕首按版本化运行覆盖层采用。Git仅版本化源文件与美术，Library/Temp/Obj/Logs/本地构建/工具bin、obj必须忽略，LFS缓存可在远端验证后清理。
