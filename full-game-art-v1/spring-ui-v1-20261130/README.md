# 一符镇万妖 · 春节UI与人物头像阶段交付

打开 index.html 审阅131张春节界面；点击图片查看完整PNG。30名人物全身原画、专用头像和图鉴候选卡面随包；头像和卡面在相邻 candidates/classic-main-cast-30-v1-20261130/portraits-v1 与 cards-v1。

原242张运行素材、131张已确认旧UI、44动作帧和冻结ZIP继续保留。此目录是春节新版本，尚待用户视觉确认；新增30名人物没有自动并入原角色配置。

## 参考图

picture-references.json 按131张图列实际输入绝对路径、SHA和用途；每张layout.json记录绘制顺序与技术输入。components/components-manifest.json、春节母图generation.json、头像manifest.json记录派生链和实际AI输入。UI是确定性合成，不是131次AI生成。旧41项原始AI调用附图证据未齐，保持原记录，不补记。

## 保存与恢复

全部131张无损PNG与layout保存在 delivery/yifu_zhen_wanyao_spring_ui_and_portraits_stage_20261130.zip。Git只存这批最终PNG的一份ZIP恢复副本，避免与逐张PNG重复上传；本机designs/spring原图保持可用。将ZIP解压到full-game-art-v1后，index.html及图片相对链接可离线使用。原生母图、源素材快照、代码、JSON、预览另行正常跟踪。

重放入口 source/safe_replay.py；隔离shadow和baseline为可再生检查缓存，不随包。重新逐像素渲染依赖原记录所列本机字体，未再分发Windows字体；直接使用包内PNG不依赖字体。
