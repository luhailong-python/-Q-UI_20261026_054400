# 春节UI生产只读审计

当前原版131张已冻结验收：109张旧演示UI+22张功能UI，横65、竖66；全部原图/布局绑定SHA核对通过。实际图像依赖74个，合计2642个资产实例；控件相关输入27个。此审计没有改旧成品，没有生图，没有Git操作。

## 可以完整重放，但应运行隔离的原生产函数

- 项目根source/complete_all_art.py::build()生成109张，经compose_ui.Screen和complete_ui、角色/背包/任务/图鉴扩展依原绘制顺序执行。
- original-monsters-v1/source/compose_levelup.py::main()生成6张选卡；compose_functional_ui.py::main()生成16张HUD/选角/结算/语言。
- 原layout位于full-game-art-v1/designs/preserved与functional，均含landscape/portrait。旧109的asset相对项目根；功能22相对original-monsters-v1。
- 只按JSON把所有asset先画完、再画texts/primitives不能声称逐像素原样：总绘制顺序、旧line绘制、valign/lineHeight未完整存入。

## 最小schema

资产：asset；rectTopLeft=[x,y,width,height]；renderMode=contain/cover/stretch/sliced/Sliced；borderLeftBottomRightTop=[left,bottom,right,top]；alpha默认为255。
文字：text、rectTopLeft、fontPixels、fontRole(body/heading)、color、align、strokePixels、strokeColor。原109行距size×1.45，功能22为×1.4，原函数还决定垂直居中。功能layout有primitives(ellipse/rounded-rect/solid-background)，JSON分组并非完整绘制事件顺序。

## 安全新版本最小依赖

建议9个Python生产模块、6份必要JSON、78张精确PNG输入（74布局依赖加状态预览额外项）；详见production-audit.json的sourceScripts/minimumMetadataInputs/extraStateReviewImageInputs。不得复制408运动帧、reference-code或整个旧工程。
所有原ROOT/OUT/REC/PRE必须在隔离shadow；clone_screen读ROOT/designs，不能只改OUT。原main会写辅助mask、状态图、contacts和records；必须只在shadow副本运行，并记录输入复制与原SHA前后不变。

## 春节化仍需实际制作与验收

原版冻结不等于春节版完成。必须取得真实新春节背景/装饰PNG及实际参考证明，在新画布按原函数绘制顺序逐组件排版；不是贴旧整屏PNG再加边。标题、面板角、控件边饰可接入实际装饰图，文本框和核心控件区域应预先保护并逐实例记录位置。pressed/disabled可保原状态材质与对比关系，仍要列入状态验收。131张技术组合逐图列实际输入路径与SHA，不冒充131次独立AI调用。

## 按钮状态

- button_primary_normal：normal，实际源`E:\work\image\道家Q版UI_20261026_054400\assets\common\button_primary.png`，131布局实例157，Border[66, 30, 66, 30]。
- button_primary_pressed：pressed，实际源`E:\work\image\道家Q版UI_20261026_054400\assets\common\button_primary_pressed.png`，131布局实例0，Border[66, 30, 66, 30]。
- button_primary_disabled：disabled，实际源`E:\work\image\道家Q版UI_20261026_054400\assets\common\button_primary_disabled.png`，131布局实例24，Border[66, 30, 66, 30]。
- button_secondary_normal：normal，实际源`E:\work\image\道家Q版UI_20261026_054400\assets\common\button_secondary.png`，131布局实例297，Border[30, 27, 30, 27]。
- button_secondary_pressed：pressed，实际源`E:\work\image\道家Q版UI_20261026_054400\assets\common\button_secondary_pressed.png`，131布局实例0，Border[30, 27, 30, 27]。
- button_secondary_disabled：disabled，实际源`E:\work\image\道家Q版UI_20261026_054400\assets\common\button_secondary_disabled.png`，131布局实例16，Border[30, 27, 30, 27]。

## 精确源码入口

- `E:\work\image\道家Q版UI_20261026_054400\source\compose_ui.py`；SHA `a983e3890c5e4c2c82e243a8cc02069ed861a44c66f69fa8e900d72795f238d5`。
- `E:\work\image\道家Q版UI_20261026_054400\source\complete_ui.py`；SHA `a5d23fdca8dc5f1bb1b5480c53c07d6feeb7736b6be697346b743a3f8189d219`。
- `E:\work\image\道家Q版UI_20261026_054400\source\complete_all_art.py`；SHA `24e2e61f3f3016d172f1a357338c2c502f92575757119934a7b1003efe7a06a7`。
- `E:\work\image\道家Q版UI_20261026_054400\source\ui_character_extension.py`；SHA `b8e5bbaa1c2331dc4f413306df41984ee39351129f2450a9534faa36439a3241`。
- `E:\work\image\道家Q版UI_20261026_054400\source\ui_inventory_extension.py`；SHA `45aa6b8db0f5f718f2be2a72bbdf374c47ba8629dafc39dc10d8053cf92e5745`。
- `E:\work\image\道家Q版UI_20261026_054400\source\ui_quests_extension.py`；SHA `593225957b44fa6c1991d1014d8ae49e7dada24b679a4ebc03e3219009f929a6`。
- `E:\work\image\道家Q版UI_20261026_054400\source\ui_bestiary_extension.py`；SHA `a072b5322133b2ab42d504cd56b57a2671dbee4215c79238400834d426fac6d7`。
- `E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\source\compose_levelup.py`；SHA `3dfcb0d0398edb0c9dd01e5d33d5d833ff6cf08e2c7cd75d315be6031462fb25`。
- `E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\source\compose_functional_ui.py`；SHA `3519456946f2f91942235c3b59dca52aa3714307ce4cf920797a3bcfd9e6013f`。

## 字体与注意

原静态生产用STKAITI.TTF和msyh.ttc，不能把字体文件当作允许再分发素材。项目已带OFL的NotoSansCJKsc与MaShanZheng可作新UI输入，但替换会改变度量，需要文字溢出与回退检查。保留原像素的普通重放首先应记录实际字体路线；没有实际新春节图输入时只能标重放就绪。
