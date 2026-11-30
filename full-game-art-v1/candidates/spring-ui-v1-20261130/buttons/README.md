# 春节按钮：实际附图母图切片及规格适配

2次真实AI调用，8张技术适配PNG（主/副各正常、按下、禁用，以及功能UI主/副正常）。技术切片不是8次AI。原母图与参考拼图/6张所含原图冻结保留。三态母图实际比原控件画布更扁，因此按高度等比保留两端、只对无字中段作横向压缩；整数取整误差逐图记录。保持原画布和九宫格数值，不声称保留旧边界像素，也不以旧九宫格数值冒充新饰件完整落在其内。

已实际打开两张native及两张亮/暗底预览：道家Q版青玉/象牙暖纸/暖金，红结灯笼元宝春节点缀清楚；按下更深内凹，禁用淡化；真实Alpha、无纸底/发光雾、框体完整。用户视觉验收仍待确认。

## assets/common/button_primary.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_primary.png`；SHA `db0ece14ae25bb6ed4fba8e62b3874689e058b38d0b00d1444a9f2dbd120e2db`；尺寸 [376, 97]。
实际技术输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\primary\native.png`：实际附图生成的primary按钮母图中normal行；矩形切片与三段规格适配。
该母图实际AI参考图（不是另一次新切片AI调用）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。

## original-monsters-v1/assets/ui-kit/button_primary.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\original-monsters-v1\assets\ui-kit\button_primary.png`；SHA `ab0166d0708a1ebb3e849da83e9fddd557fd20b277cef6d8654cf9853569c9db`；尺寸 [435, 142]。
实际技术输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\primary\native.png`：实际附图生成的primary按钮母图中normal行；矩形切片与三段规格适配。
该母图实际AI参考图（不是另一次新切片AI调用）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。

## assets/common/button_primary_pressed.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_primary_pressed.png`；SHA `ce258deb308f1399f15f7f79ba0925869485fb9b885f27d2320cff2822880899`；尺寸 [376, 97]。
实际技术输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\primary\native.png`：实际附图生成的primary按钮母图中pressed行；矩形切片与三段规格适配。
该母图实际AI参考图（不是另一次新切片AI调用）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。

## assets/common/button_primary_disabled.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_primary_disabled.png`；SHA `306da34f24a9f3c1ab72f7682f92d4d2d0ee55bfa0a2ed20ded13b79dc8486da`；尺寸 [376, 97]。
实际技术输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\primary\native.png`：实际附图生成的primary按钮母图中disabled行；矩形切片与三段规格适配。
该母图实际AI参考图（不是另一次新切片AI调用）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。

## assets/common/button_secondary.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_secondary.png`；SHA `5790f5d38b95ab3c0c8794f02ba434e6529eb2410a124625ed11b12afb953b53`；尺寸 [271, 82]。
实际技术输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\secondary\native.png`：实际附图生成的secondary按钮母图中normal行；矩形切片与三段规格适配。
该母图实际AI参考图（不是另一次新切片AI调用）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。

## original-monsters-v1/assets/ui-kit/button_secondary.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\original-monsters-v1\assets\ui-kit\button_secondary.png`；SHA `52fc60c63a5f97b04c3748614d970afbf9667f9b207c779fcf21f7620ebf3471`；尺寸 [446, 141]。
实际技术输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\secondary\native.png`：实际附图生成的secondary按钮母图中normal行；矩形切片与三段规格适配。
该母图实际AI参考图（不是另一次新切片AI调用）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。

## assets/common/button_secondary_pressed.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_secondary_pressed.png`；SHA `3b140da9e534d8e10a7444f4a3c422c644bf5f94c7b0dcf992385e59c23c6e25`；尺寸 [271, 82]。
实际技术输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\secondary\native.png`：实际附图生成的secondary按钮母图中pressed行；矩形切片与三段规格适配。
该母图实际AI参考图（不是另一次新切片AI调用）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。

## assets/common/button_secondary_disabled.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_secondary_disabled.png`；SHA `66b624b122a4e6788c718d2830e81328a23bc75a207fb7be528f858c065dbf13`；尺寸 [271, 82]。
实际技术输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\secondary\native.png`：实际附图生成的secondary按钮母图中disabled行；矩形切片与三段规格适配。
该母图实际AI参考图（不是另一次新切片AI调用）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传。创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码/规格、透明外边0、无剪裁；保留实际AI参数与所有参考哈希；切片/适配/边框保护范围详见assets.json。最终131页文字ink碰撞由UI重放器另记。

## 六态文字检查

`representative-label-qa.json`按真实Windows微软雅黑24px、四字代表标签绘制ink，六态与新端饰真实Alpha的交集像素均为0；已实际打开`buttons-six-states-with-labels-light-dark.jpg`逐态检查。最短原画布中心宽为副按钮133px；功能主按钮195px、功能副按钮206px。此样例不替代最终131页全部文本和实例的重放检查。Windows字体仅记录路径，未复制字体二进制。
