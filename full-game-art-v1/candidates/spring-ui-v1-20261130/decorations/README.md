# 道家Q版春节饰件 · 12张原生像素切片

6项原生饰件及灯笼、角花、分隔饰的左右独立子片，共12张PNG。六项母图真实附入本项目已验同类参考生成，本次仅矩形裁切、透明留白与Alpha≤1数值尾部清零，没有新增AI调用、语义抠图、色调重绘或缩放。

整体保留青玉、象牙、暖金手绘质感，加入哑红中国结、灯笼、福斗方、元宝钱串、红梅。灯笼不画夜间亮光；作为标题/面板外围饰件使用，不能遮挡实际文字、人物或操作区。

状态：12张技术与内部明暗底视觉检查通过；用户视觉采用待确认。

灯笼左右子片在原生两灯间最弱Alpha间隙分开。分界处原始Alpha最大5/6（0–255），不是完全零Alpha；这些低透明外缘没有涂抹或清除，只做矩形分界并加透明留白。没有大于16的强轮廓被切断；需保留两灯完整软外缘时用lantern_pair.png。其它切片原始外边界Alpha≤1。

母图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；真实调用记录：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\generation.json`；实际参数：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\request.json`。母图和历史调用文件保持原字节。

## 参考图（逐张成图）

每张的“技术像素输入”均为母图。随后列出的“母图AI实际参考”来自母图那一次真实调用，本次切片未同时上传图像、未调用AI。没有使用参考拼图。

### 红绸金云标题顶饰

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\title_ribbon_cloud.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生红绸金云标题顶饰外形、颜色与透明通道。
- 实际用途：标题顶部外侧，中央透明留字；不得覆盖标题文字。
- 母图矩形取景：`[0, 0, 620, 512]`；Alpha尾值清理后原生内容框：`[44, 125, 610, 425]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：582×316 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 左右灯笼一对

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\lantern_pair.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生左右灯笼一对外形、颜色与透明通道。
- 实际用途：标题、面板两侧挂饰，成对保留完整弱透明外缘。
- 母图矩形取景：`[620, 0, 1040, 512]`；Alpha尾值清理后原生内容框：`[641, 35, 1038, 456]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：413×437 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 正向福字斗方

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\fu_diamond.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生正向福字斗方外形、颜色与透明通道。
- 实际用途：面板外角或场景窗边，勿压文字与操作区。
- 母图矩形取景：`[1040, 0, 1536, 512]`；Alpha尾值清理后原生内容框：`[1119, 48, 1456, 510]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：353×478 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 左右红绸角花一对

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\corner_pair.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生左右红绸角花一对外形、颜色与透明通道。
- 实际用途：面板左上和右上外角，内部透明。
- 母图矩形取景：`[0, 512, 620, 1024]`；Alpha尾值清理后原生内容框：`[55, 591, 616, 908]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：577×333 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 元宝钱串中国结

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\ingot_coin_knot.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生元宝钱串中国结外形、颜色与透明通道。
- 实际用途：奖励标题或边角的小型招财挂饰，不作物品数值图标。
- 母图矩形取景：`[620, 512, 944, 1024]`；Alpha尾值清理后原生内容框：`[665, 542, 893, 978]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：244×452 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 金云红梅分隔饰一对

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\divider_pair.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生金云红梅分隔饰一对外形、颜色与透明通道。
- 实际用途：标题分隔线两侧，中央留字。
- 母图矩形取景：`[944, 512, 1536, 1024]`；Alpha尾值清理后原生内容框：`[966, 585, 1518, 770]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：568×201 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 左灯笼

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\lantern_left.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生左灯笼外形、颜色与透明通道。
- 实际用途：单独左侧挂饰；从成对母图透明间隙作矩形分开。
- 母图矩形取景：`[620, 0, 829, 512]`；Alpha尾值清理后原生内容框：`[641, 98, 829, 450]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：204×368 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 右灯笼

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\lantern_right.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生右灯笼外形、颜色与透明通道。
- 实际用途：单独右侧挂饰；从成对母图透明间隙作矩形分开。
- 母图矩形取景：`[829, 0, 1040, 512]`；Alpha尾值清理后原生内容框：`[829, 35, 1038, 456]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：225×437 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 左上红绸角花

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\corner_left.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生左上红绸角花外形、颜色与透明通道。
- 实际用途：面板左上外角，勿覆盖实际文字。
- 母图矩形取景：`[0, 512, 310, 1024]`；Alpha尾值清理后原生内容框：`[55, 615, 275, 903]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：236×304 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 右上红绸角花

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\corner_right.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生右上红绸角花外形、颜色与透明通道。
- 实际用途：面板右上外角，勿覆盖实际文字。
- 母图矩形取景：`[310, 512, 620, 1024]`；Alpha尾值清理后原生内容框：`[352, 591, 616, 908]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：280×333 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 左金云红梅分隔饰

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\divider_left.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生左金云红梅分隔饰外形、颜色与透明通道。
- 实际用途：标题左侧细线饰，中央字区外。
- 母图矩形取景：`[944, 512, 1224, 1024]`；Alpha尾值清理后原生内容框：`[966, 697, 1218, 770]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：268×89 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

### 右金云红梅分隔饰

成图：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\divider_right.png`

- 技术像素输入：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\candidates\spring-ui-v1-20261130\decorations\native.png`；用途：原生右金云红梅分隔饰外形、颜色与透明通道。
- 实际用途：标题右侧细线饰，中央字区外。
- 母图矩形取景：`[1224, 512, 1536, 1024]`；Alpha尾值清理后原生内容框：`[1233, 585, 1518, 769]`；四周透明留白8像素，未缩放。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\title_plate.png`；用途：本项目已验标题牌：青玉、象牙暖纸、暖金云纹的材质和细线；本次只延续饰边，不复制大底板。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\lantern.png`；用途：本项目已验灯笼：Q版圆润形制、金属边和短流苏；本次红纸哑光，不复制其高亮发光。
- 母图AI实际参考：`E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\preserved-ui\common\divider.png`；用途：本项目已验分隔饰：细暖金线、如意云纹和青玉小节点；本次短横向节庆化。
- 检查：301×200 RGBA，导出边缘Alpha0，原生像素重建一致；明暗底实际查看通过；用户待采用。

## 恢复

运行slice_decorations.py从本目录native.png重建12张切片；assets.json记录每张尺寸、SHA256、矩形、透明留白、母图及实际参考用途，qa-final.json绑定当前资产清单哈希。

slices-light.jpg和slices-dark.jpg仅为审片合成图，不是AI输入。审片标签用本机Windows字体，未复制字体文件；PNG饰件不含这类标签。
