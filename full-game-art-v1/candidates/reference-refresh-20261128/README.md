# 匕首参考一致性原生图 · 已确认采用

此处保留原生新图与比较证据；获用户确认后，512×256版本已进入Unity运行覆盖层。冻结242张PNG和旧纯文生成事实保持原样。状态：**adopted-user-approved-runtime-override**。

已确认的比较点：旧实体匕首为玉绿直柄、暖金护手；已采用技能图标则为象牙缠柄、玉绿云形护手。新候选沿用实体的左柄右刃朝向，向图标的握柄和护手设计靠拢。用户2026-11-28已明确选择“采用新候选替换旧实体”。运行覆盖层见 ../../runtime-overrides-v2/README.md，已通过Unity尺寸、SHA、握持点和PlayMode审片；整款终版与真实战斗仍待验。

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\reference-refresh-20261128\dagger-horizontal-v2-candidate.png`

参考图（调用前均已实际打开，三张均通过 `referenced_image_paths` 作为本次真实图像输入，无拼图）：

| 实际参考绝对路径 | 用途 | 本轮检查 |
|---|---|---|
| `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\combat\weapons\weapon_dagger.png` | 编辑目标；保持横向实体、左侧握柄与右侧刀尖 | 实际查看、实际输入；保留现有正式图 |
| `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\abilities\icons\ability_dagger.png` | 同类设计依据；象牙缠柄、玉绿云护手、暖金边与流苏 | 实际查看、实际输入；新候选具备这些设计特征 |
| `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\original-base\heroes\hero_daotong.png` | 道家Q版画法、玉绿/象牙/暖金材质和边缘权重 | 实际查看、实际输入；未将人物画进武器图 |

工具为内置image_gen，实际型号/质量未披露。完整提示词与实际参数在 `generation-request.json`，参考SHA及输出检查在 `candidate-review.json`。真实输出1774×887 RGBA，有透明Alpha和安全留白；未冒称已经注册到正式512×256武器画布、握柄Pivot或通过Unity实战表现验收。

打开 `index.html` 查看旧实体、图标和新候选的浅深底、缩小显示比较。此页是候选比较，不是用户已批准的替换记录。

当前采用状态以 `../../runtime-overrides-v2/manifest.json` 为准；candidate-review.json是本次批准前的历史候选审查快照，保留当时事实。
