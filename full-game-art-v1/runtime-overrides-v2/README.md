# 已批准的匕首运行覆盖层

用户于2026-11-28明确选择采用新候选替换旧实体。冻结242张基线与原ZIP保留；Unity通过本目录manifest读取此替换。

512×256，真实透明Alpha，握持pivot仍为(0.203125,0.5)。整张1774×887候选等比缩小，置于(0,1)，未裁掉非透明像素。未通过画边或阈值抠图改变原画。

握持锚点经实际查看选在原候选(360,440)处象牙缠柄的起段，对应旧实体握持位置；变换误差小于0.1像素。

## 参考图

下列三张均为原候选生成时实际打开并附入的输入，本次只是确定性导出，没有新增AI生图调用。

- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\combat\weapons\weapon_dagger.png`：Current horizontal world dagger: retain orientation and physical role；文件SHA已核对。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\abilities\icons\ability_dagger.png`：Approved ability_dagger icon: ivory wrap, jade cloud guard and tassel design authority；文件SHA已核对。
- `E:\work\image\道家Q版UI_20261026_054400\full-game-art-v1\assets\final\original-base\heroes\hero_daotong.png`：Approved hero_daotong: Daoist chibi material/edge/palette consistency；文件SHA已核对。

候选原始prompt与实际工具参数：`../candidates/reference-refresh-20261128/generation-request.json`。本覆盖层JSON记录原图、候选、批准、变换、输出与参考的完整SHA链。

技术检查与真实Unity结果见`../../unity-project-v1/IntegrationReports/dagger-override-review.json`；真实战斗与设备输入仍待验，不能据此标整款终版。
