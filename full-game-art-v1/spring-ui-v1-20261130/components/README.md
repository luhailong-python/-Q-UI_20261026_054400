# 春节UI组件技术组合

31个精确logical输入：原27种布局控件+pressed两图/vertical tab两图。8按钮改用本轮真实附图生成的主/副三态母图；保留原画布与目标九宫格数值，两端等比保形、只改无字中段宽，原边界像素不再保留。其余23控件按已有规则保留原尺寸/九宫格/边界，小红金春节饰件避让文字中心；微小箭头滑块原样继承已验青玉/象牙/暖金。

这些是技术组合，不是31次AI。按钮实际2次母图调用记录在candidates/spring-ui-v1-20261130/buttons；其它装饰母图调用在decorations/generation.json。旧母图未证不补造；按钮新源两端比旧九宫格边宽时另有几何保护mask，最终文字ink由重放器实际复核。

## assets/common/button_primary.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`；SHA `db0ece14ae25bb6ed4fba8e62b3874689e058b38d0b00d1444a9f2dbd120e2db`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_primary.png`：本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入。
按钮母图最近AI调用实际参考（不是本组件另一次AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/button_primary_disabled.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`；SHA `306da34f24a9f3c1ab72f7682f92d4d2d0ee55bfa0a2ed20ded13b79dc8486da`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_primary_disabled.png`：本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入。
按钮母图最近AI调用实际参考（不是本组件另一次AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/button_primary_pressed.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`；SHA `ce258deb308f1399f15f7f79ba0925869485fb9b885f27d2320cff2822880899`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_primary_pressed.png`：本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入。
按钮母图最近AI调用实际参考（不是本组件另一次AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/button_secondary.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`；SHA `5790f5d38b95ab3c0c8794f02ba434e6529eb2410a124625ed11b12afb953b53`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_secondary.png`：本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入。
按钮母图最近AI调用实际参考（不是本组件另一次AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/button_secondary_disabled.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`；SHA `66b624b122a4e6788c718d2830e81328a23bc75a207fb7be528f858c065dbf13`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_secondary_disabled.png`：本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入。
按钮母图最近AI调用实际参考（不是本组件另一次AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/button_secondary_pressed.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`；SHA `3b140da9e534d8e10a7444f4a3c422c644bf5f94c7b0dcf992385e59c23c6e25`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\assets\common\button_secondary_pressed.png`：本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入。
按钮母图最近AI调用实际参考（不是本组件另一次AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/card_normal.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\card_normal.png`；SHA `da1f414fe8c99259e6209d0bdcafba21e0f9bbcd9ad37b1920237129c67ca93b`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\card_normal.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/card_paper.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\card_paper.png`；SHA `0ae2b381d8fdb9b17ea61309703c47c4eaeb733dd3c93df5ec09025abc1e12df`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\card_paper.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/card_selected.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\card_selected.png`；SHA `824905793358dfab98da5ad566132e7928daafbd777baffaa17214559b5fb0ab`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\card_selected.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/checkbox_off.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\checkbox_off.png`；SHA `76b6c9f4246d3e979010fe65002dc5566f816f4008892e2a6ef541a747f49407`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\checkbox_off.png`：已验同类控件原框、材质、状态与九宫格边界。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/checkbox_on.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\checkbox_on.png`；SHA `35cf5de473b3a6273b1e81113bf4f26852950f9057d1e15382ced690e6af250c`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\checkbox_on.png`：已验同类控件原框、材质、状态与九宫格边界。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/close.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\close.png`；SHA `26b3ccd040e44df84573174ab22bbfe72bceacc35dd96f5538c879ccfb8df3cc`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\close.png`：已验同类控件原框、材质、状态与九宫格边界。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/item_slot_tile.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\item_slot_tile.png`；SHA `51e54914773973869b0eafa23cc0bcd6940e14fc653d3b86bf00eb336241b9e2`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\item_slot_tile.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/notice_icon.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\notice_icon.png`；SHA `cbf6754ffe44bbbbf2c6fc31e27153e22b07debcd9072ac55188ed388aff510b`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\notice_icon.png`：已验同类控件原框、材质、状态与九宫格边界。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/panel_main.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\panel_main.png`；SHA `e1b72a857fc2a1f3e0169b3acd73280b13247bd21d5ee781183817b653858b00`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\panel_main.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/section_plate.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\section_plate.png`；SHA `3dc73fe1932f86dbe2ee02378ddd923a31df7e10481e7d1b8beed98f8b6b90cb`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\section_plate.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/slider_fill.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\slider_fill.png`；SHA `6613b6f5a4ac1d03e1e92082efc92fd61c339b98d04523ac2a289bdac75acf0f`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\slider_fill.png`：已验同类控件原框、材质、状态与九宫格边界。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/slider_thumb.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\slider_thumb.png`；SHA `9cab35f55f601663f5f0020600e5815b81de09e303262ddda4be2571207d2aef`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\slider_thumb.png`：已验同类控件原框、材质、状态与九宫格边界。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/slider_track.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\slider_track.png`；SHA `f35d337bd76d4481db6636aba64172c0d86621fbddc043f3af1c6f7e1ae9697f`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\slider_track.png`：已验同类控件原框、材质、状态与九宫格边界。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/slot_selection.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\slot_selection.png`；SHA `5cafc97936892aa2c72c66aad227241529ad3448aca696c181f6a9f2c8f42da9`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\slot_selection.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/tab_vertical_normal.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\tab_vertical_normal.png`；SHA `1f38589b74c051cd5649af9300c8a2cf9b64142d21dcfdd94f26246d0b3460f6`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\tab_vertical_normal.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/tab_vertical_selected.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\tab_vertical_selected.png`；SHA `07c05d1a89ebd021757bcc50e108a5a30ac2f294d0e089b94887fe8ddf7f6fdb`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\tab_vertical_selected.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## assets/common/title_plate.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\title_plate.png`；SHA `751c0a41f684e8b5da39065724cefde17ad28cbf6574b9be1d5bd6070b0d12ea`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\assets\common\title_plate.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\lantern-left.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## original-monsters-v1/assets/ui-kit/button_primary.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\original-monsters-v1\assets\ui-kit\button_primary.png`；SHA `ab0166d0708a1ebb3e849da83e9fddd557fd20b277cef6d8654cf9853569c9db`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\original-monsters-v1\assets\ui-kit\button_primary.png`：本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入。
按钮母图最近AI调用实际参考（不是本组件另一次AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。最终每实例文字ink保护与131页检查由重放器另记。

## original-monsters-v1/assets/ui-kit/button_secondary.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\original-monsters-v1\assets\ui-kit\button_secondary.png`；SHA `52fc60c63a5f97b04c3748614d970afbf9667f9b207c779fcf21f7620ebf3471`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\adapted\original-monsters-v1\assets\ui-kit\button_secondary.png`：本轮实际附参考春节按钮母图的真实切片/三段适配成图；按字节作为界面控件输入。
按钮母图最近AI调用实际参考（不是本组件另一次AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\controls-v0-states.jpg`：本项目同类按钮框型/材质/三状态拼图；本次实际输入为该拼图。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary.png`：primary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_pressed.png`：primary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_primary_disabled.png`：primary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_primary_disabled.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary.png`：secondary normal 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_pressed.png`：secondary pressed 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_pressed.png`。
  - 拼图所含原图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\buttons\reference\included-originals\button_secondary_disabled.png`：secondary disabled 同类框型、色材、状态参考；实际传入的是总拼图，不是逐张同时上传；创建拼图时原路径 `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\assets\common\button_secondary_disabled.png`。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`：本轮实际附图春节母图的哑红绸/灯笼/元宝钱串/福斗方/金云；仅取节庆元素与色材，不取透明底RGB光晕。
检查：PNG解码、原画布/目标九宫格；新母图两端比例保持，原边界像素未保留。最终每实例文字ink保护与131页检查由重放器另记。

## original-monsters-v1/assets/ui-kit/card_normal.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\original-monsters-v1\assets\ui-kit\card_normal.png`；SHA `c48adb92b1ec9c27bee7152b032811d15f6a768577f97be061505290f0fc33c1`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\assets\ui-kit\card_normal.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## original-monsters-v1/assets/ui-kit/card_selected.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\original-monsters-v1\assets\ui-kit\card_selected.png`；SHA `e47ba89773bd7148daa338fc03241d5a46120dbed9ec13c36dfaca81e8e05a1a`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\assets\ui-kit\card_selected.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## original-monsters-v1/assets/ui-kit/panel_main.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\original-monsters-v1\assets\ui-kit\panel_main.png`；SHA `547d0901a952ecdcaba4ab4563522ff11f5e31238a13150f83cd13dd510048fa`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\assets\ui-kit\panel_main.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## original-monsters-v1/assets/ui-kit/panel_small.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\original-monsters-v1\assets\ui-kit\panel_small.png`；SHA `00be9232e410e497e956c64a5731ee7662476f6c9eeccc77ecf7f47c591e12a3`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\assets\ui-kit\panel_small.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## original-monsters-v1/assets/ui-kit/panel_surface.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\original-monsters-v1\assets\ui-kit\panel_surface.png`；SHA `0904aaef8ebe5ad10fb21f8d353058cc53ce9661c7f13b983e296fc85f952591`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\assets\ui-kit\panel_surface.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。

## original-monsters-v1/assets/ui-kit/title_plate.png

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\original-monsters-v1\assets\ui-kit\title_plate.png`；SHA `c36cff001aed4edf7c99b44c93d191b757c50f67047527783f1c8530a327d7a2`。
本次实际技术图像输入：
- `E:\work\image\道家Q版UI_20261026_054400\original-monsters-v1\assets\ui-kit\title_plate.png`：已验同类控件原框、材质、状态与九宫格边界。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\lantern-left.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\spring-ui-v1-20261130\components\ingredient-crops\fu.png`：真实附参考生成的春节红金装饰，作为UI组合输入。
装饰母图最近AI调用实际参考（不是本组件另一次新AI）：
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
检查：PNG解码、原尺寸/九宫格、原边界像素保持。最终每实例文字ink保护与131页检查由重放器另记。
