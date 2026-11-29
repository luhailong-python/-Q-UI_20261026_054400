# 地面与辅助效果正式归一层

用户已批准26组候选视觉方向继续正式接入。本子清单仅包含地面、引力井、方向环与软影四个ID，冻结基线和新候选原文件保持不变。

本轮没有新增AI生成。用Python/Pillow/numpy执行获准的技术周期化、ownership裁切、中心注册和重采样；不是新绘画，不声明原生细节增加。

## 地面技术修缝

1254×1254 RGB原尺寸保留。仅将相对边各64原像素条带作余弦凸交叉混合，边缘两行/列使用对边均值作为周期padding。中心区域原字节完全保留。此技术wrap blend不是AI原生数学无缝。

左右和上下边差值max/mean均0；首末一像素梯度差max0。全图P99梯度修前29/35、修后仍29/35，max修前82/84、修后80/84。初试Hermite虽然边值为0但产生明显条纹，已经视觉拒绝并保留QA证据；清单只指向余弦版本。

已实际查看3×3和移动Canvas的深浅背景，当前审片尺度不见明显接缝条纹；石头构图重复节律仍存在。地面为RGB，夜间只在QA覆盖25%暗色，不修改正式输出。真实Unity Repeat/游戏相机运动仍待总清单导入验收。

## 三件辅助图

按627×627象限ownership独立切出。明确将原候选Alpha≤1像素置为全透明RGBA0，记录删除数量；这会改变低Alpha尾值，不能叫未经处理原Alpha。保留抗锯齿正常梯度。引力井与方向环通过独立闭合全透明孔洞的连通域质心注册到原.5/.5pivot，避免把带箭头的外接矩形中心误当圆心。

导出尺寸为512×512、256×256、512×256；四边Alpha均0，两环中心Alpha0、方向向右。引力井与软影按用户授权作技术Lanczos上采样，最终Alpha≥16有效宽严格恢复旧448px；方向环维持192px。原512/256/512×256画布及.5/.5pivot保留。上采样不会增加原生绘画细节，nativeDetailIncreased:false。软影逐像素Alpha乘以133/原候选峰值253并四舍五入，插值过冲上限钳到133，输出峰值严格133，与旧正式图一致；此操作明确改变Alpha，并非未经处理raw。真实业务效果半径仍待游戏运行。

## 参考图与追溯

### env_battle_ground_01

归一输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\reference-refresh-all-20261128\ui-environment\26-battle-ground.png`。原候选生成时的实际参考如下，技术导出本身没有AI调用：

- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\native\env_battle_ground_01.png`：已采用战斗地面的小石块尺度、俯视角度、低对比环境基调；当前SHA与原记录已核对。
- `F:\work\image\designs\world-map-original-20260925\world-map-original.png`：用户指定道家Q地图的自然环境画法与环境色，不复制地图建筑/UI；当前SHA与原记录已核对。

逐图变换、源/输出SHA、实际参考记录与技术限制见`environment-utility-overrides.json`及`environment-utility-qa/*normalization.json`。

### fx_gravity_well

归一输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\reference-refresh-all-20261128\ui-environment\25-utility-effects.png`。原候选生成时的实际参考如下，技术导出本身没有AI调用：

- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\reference-refresh-all-20261128\ui-environment\25-utility-effects-rejected-haze.png`：编辑目标：原三件道家Q版效果与色材，收紧占格和透明边缘；当前SHA与原记录已核对。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\native\utility_effects.png`：原始同类母图：中空引力圈、右箭头方向圈、软影身份与2x2三件布局；当前SHA与原记录已核对。

逐图变换、源/输出SHA、实际参考记录与技术限制见`environment-utility-overrides.json`及`environment-utility-qa/*normalization.json`。

### look_indicator

归一输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\reference-refresh-all-20261128\ui-environment\25-utility-effects.png`。原候选生成时的实际参考如下，技术导出本身没有AI调用：

- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\reference-refresh-all-20261128\ui-environment\25-utility-effects-rejected-haze.png`：编辑目标：原三件道家Q版效果与色材，收紧占格和透明边缘；当前SHA与原记录已核对。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\native\utility_effects.png`：原始同类母图：中空引力圈、右箭头方向圈、软影身份与2x2三件布局；当前SHA与原记录已核对。

逐图变换、源/输出SHA、实际参考记录与技术限制见`environment-utility-overrides.json`及`environment-utility-qa/*normalization.json`。

### soft_shadow

归一输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\reference-refresh-all-20261128\ui-environment\25-utility-effects.png`。原候选生成时的实际参考如下，技术导出本身没有AI调用：

- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\reference-refresh-all-20261128\ui-environment\25-utility-effects-rejected-haze.png`：编辑目标：原三件道家Q版效果与色材，收紧占格和透明边缘；当前SHA与原记录已核对。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\native\utility_effects.png`：原始同类母图：中空引力圈、右箭头方向圈、软影身份与2x2三件布局；当前SHA与原记录已核对。

逐图变换、源/输出SHA、实际参考记录与技术限制见`environment-utility-overrides.json`及`environment-utility-qa/*normalization.json`。

## 查看

双击`environment-utility-qa/preview.html`可移动/暂停地面并切换深浅背景。Chrome实际检查见browser-validation.json；该网页审片不可冒充Unity、完整战斗或实体设备验证。
