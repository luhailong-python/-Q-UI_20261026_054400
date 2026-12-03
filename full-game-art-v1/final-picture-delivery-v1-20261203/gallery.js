/* Offline gallery: data, images, fonts and records stay within the delivery pack. */
"use strict";

(() => {
  const data = window.ART_DELIVERY;
  const byId = (id) => document.getElementById(id);
  if (!data || !Array.isArray(data.images)) {
    byId("data-error").hidden = false;
    byId("count").textContent = "图片清单尚未就绪";
    byId("animation-toggle").disabled = true;
    byId("animation-status").textContent = "暂无动作清单";
    return;
  }

  const categoryNames = { runtime: "战斗与场景", ui: "春节界面", library: "名著人物图鉴" };
  const images = data.images;
  const clips = Array.isArray(data.clips) ? data.clips : [];
  const fonts = Array.isArray(data.fonts) ? data.fonts : [];
  const elements = { grid: byId("grid"), category: byId("category"), search: byId("search"), background: byId("background"), mirror: byId("mirror"), count: byId("count"), empty: byId("empty-state"), animationGrid: byId("animation-grid"), toggle: byId("animation-toggle"), animationStatus: byId("animation-status") };
  const element = (tag, className, content) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (content !== undefined && content !== null) node.textContent = String(content);
    return node;
  };
  const localFile = (file) => {
    const path = String(file || "").replace(/\\/g, "/");
    if (!path || /^[a-z][a-z\d+.-]*:/i.test(path) || path.startsWith("//")) return "";
    return path.split("/").map((part) => encodeURIComponent(part)).join("/");
  };
  const linkTo = (file, className, label, newTab = false) => {
    const link = element("a", className, label);
    const href = localFile(file);
    if (href) link.href = href;
    if (newTab) { link.target = "_blank"; link.rel = "noopener"; }
    return link;
  };
  const addDetail = (list, term, value, className = "") => {
    list.append(element("dt", "", term));
    const description = element("dd", className);
    if (value instanceof Node) description.append(value);
    else description.textContent = value == null ? "未注明" : String(value);
    list.append(description);
  };
  const dimensionText = (asset) => `${asset.width || "—"} × ${asset.height || "—"}`;

  document.title = `${data.title || "一符镇万妖"} · 图片交付图库`;
  byId("game-title").textContent = data.title || "一符镇万妖";
  byId("total-images").textContent = images.length.toLocaleString("zh-CN");
  for (const category of Object.keys(categoryNames)) {
    byId(`${category}-images`).textContent = images.filter((asset) => asset.category === category).length.toLocaleString("zh-CN");
  }

  if (fonts.length) {
    const fontStyles = element("style");
    fontStyles.textContent = fonts.filter((font) => localFile(font.file) && font.family).map((font) => `@font-face{font-family:${JSON.stringify(font.family)};src:url(${JSON.stringify(localFile(font.file))});font-display:swap;font-style:normal;font-weight:100 900;}`).join("\n");
    document.head.append(fontStyles);
    const bodyFont = fonts.find((font) => /sans|hei|黑/i.test(font.family)) || fonts[0];
    const displayFont = fonts.find((font) => /serif|song|ming|宋|马善政/i.test(font.family) && !/sans/i.test(font.family)) || fonts.find((font) => font !== bodyFont) || fonts[0];
    if (bodyFont && bodyFont.family) document.documentElement.style.setProperty("--font-body", `${JSON.stringify(bodyFont.family)},"Microsoft YaHei",sans-serif`);
    if (displayFont && displayFont.family) document.documentElement.style.setProperty("--font-display", `${JSON.stringify(displayFont.family)},"Songti SC",serif`);
    const fontLinks = byId("font-links");
    fonts.forEach((font, index) => {
      if (font.file) fontLinks.append(linkTo(font.file, "", `${font.family || `字体 ${index + 1}`} 字体`));
      if (font.licenseFile) fontLinks.append(linkTo(font.licenseFile, "", `${font.family || `字体 ${index + 1}`} · OFL 授权`));
    });
  }

  const cards = [];
  const fragment = document.createDocumentFragment();
  const imagesById = new Map(images.map((asset) => [String(asset.id), asset]));
  for (const asset of images) {
    const card = element("article", "gallery-card");
    card.dataset.category = asset.category || "runtime";
    card.dataset.assetId = String(asset.id || "");
    const preview = linkTo(asset.file, "asset-preview", null, true);
    preview.setAttribute("aria-label", `查看原图：${asset.name || asset.id}`);
    const image = element("img", "gallery-image");
    image.src = localFile(asset.file);
    image.alt = asset.name || asset.id || "美术成图";
    image.loading = "lazy";
    image.decoding = "async";
    if (Number(asset.width) > 0) image.width = Number(asset.width);
    if (Number(asset.height) > 0) image.height = Number(asset.height);
    preview.append(image);

    const content = element("div", "card-content");
    const overline = element("div", "card-overline");
    overline.append(element("span", "category-label", categoryNames[asset.category] || "其他成图"));
    const accepted = asset.userVisualAccepted;
    const acceptance = accepted === true ? "已确认" : accepted === false ? "待目验" : "见验收记录";
    overline.append(element("span", `acceptance-badge${accepted === false ? " is-pending" : ""}`, acceptance));
    content.append(overline, element("h3", "", asset.name || asset.id || "未命名成图"), element("p", "asset-id", asset.id));
    const bottom = element("div", "card-bottom");
    bottom.append(element("span", "asset-dimensions", dimensionText(asset)));
    if (asset.referenceFile) {
      const referenceLink = linkTo(asset.referenceFile, "reference-link", "参考图记录", true);
      referenceLink.title = String(asset.referenceFile);
      referenceLink.setAttribute("aria-label", `${asset.name || asset.id}的参考图记录`);
      bottom.append(referenceLink);
    } else bottom.append(element("span", "reference-missing", "参考记录未提供"));
    content.append(bottom);
    const details = element("details", "asset-details");
    details.append(element("summary", "", "文件信息"));
    const metadata = element("dl");
    addDetail(metadata, "类型", asset.kind);
    addDetail(metadata, "尺寸", `${dimensionText(asset)} px · ${asset.mode || "未注明色彩模式"}`);
    addDetail(metadata, "原图", linkTo(asset.file, "", asset.file, true));
    addDetail(metadata, "SHA256", asset.sha256 || "未注明", "hash");
    if (asset.referenceFile) addDetail(metadata, "参考", linkTo(asset.referenceFile, "reference-path", asset.referenceFile, true));
    addDetail(metadata, "目验", acceptance);
    details.append(metadata);
    content.append(details);
    card.append(preview, content);
    fragment.append(card);
    cards.push({ node: card, category: asset.category, searchText: [asset.name, asset.id, asset.kind].filter(Boolean).join(" ").toLocaleLowerCase("zh-CN") });
  }
  elements.grid.append(fragment);

  const applyFilters = () => {
    const query = elements.search.value.trim().toLocaleLowerCase("zh-CN");
    const category = elements.category.value;
    let visible = 0;
    for (const card of cards) {
      const matchesCategory = !category || category === "all" || category === card.category;
      const matchesSearch = !query || card.searchText.includes(query);
      card.node.hidden = !(matchesCategory && matchesSearch);
      if (!card.node.hidden) visible += 1;
    }
    elements.count.textContent = `${visible} / ${images.length}`;
    elements.count.setAttribute("aria-label", `当前显示 ${visible} 张，共 ${images.length} 张图片`);
    elements.empty.hidden = visible !== 0;
  };
  elements.category.addEventListener("change", applyFilters);
  elements.search.addEventListener("input", applyFilters);
  elements.search.addEventListener("keydown", (event) => {
    if (event.key === "Escape") { elements.search.value = ""; applyFilters(); }
  });
  byId("reset-filters").addEventListener("click", () => {
    elements.category.value = "all";
    elements.search.value = "";
    applyFilters();
    elements.search.focus();
  });
  elements.background.addEventListener("change", () => {
    document.body.dataset.background = ["light", "dark", "checker"].includes(elements.background.value) ? elements.background.value : "checker";
  });
  elements.mirror.addEventListener("change", () => { document.body.dataset.mirror = String(elements.mirror.checked); });
  applyFilters();

  const clipStates = [];
  const clipFragment = document.createDocumentFragment();
  for (const clip of clips) {
    if (!Array.isArray(clip.frames) || !clip.frames.length) continue;
    const frames = clip.frames;
    const defaultDuration = Number(clip.durationMs) > 0 ? Number(clip.durationMs) / frames.length : 100;
    let totalDuration = 0;
    const frameEnds = frames.map((frame) => {
      totalDuration += Number(frame.durationMs) > 0 ? Number(frame.durationMs) : defaultDuration;
      return totalDuration;
    });
    const clipCard = element("article", "clip-card");
    const stage = element("div", "clip-stage");
    const frameImage = element("img", "clip-image");
    frameImage.dataset.clipId = String(clip.id);
    frameImage.dataset.frameIndex = "0";
    frameImage.alt = `${clip.actor || "角色"} · ${clip.name || clip.id}动作预览`;
    frameImage.decoding = "async";
    frameImage.src = localFile(frames[0].file);
    stage.append(frameImage);
    const clipContent = element("div", "clip-content");
    clipContent.append(element("p", "clip-actor", clip.actor || "已有角色"), element("h3", "", clip.name || clip.id));
    const metadata = element("div", "clip-metadata");
    const seconds = Number((totalDuration / 1000).toFixed(3));
    metadata.append(element("span", "", `${frames.length} 帧 · ${seconds} 秒${clip.loop === false ? "" : " · 循环"}`));
    const firstAsset = imagesById.get(String(frames[0].id));
    if (firstAsset && firstAsset.referenceFile) metadata.append(linkTo(firstAsset.referenceFile, "", "参考图记录", true));
    clipContent.append(metadata, element("p", "clip-id", clip.id));
    clipCard.append(stage, clipContent);
    clipFragment.append(clipCard);
    const warmImages = frames.map((frame) => { const preload = new Image(); preload.decoding = "async"; preload.src = localFile(frame.file); return preload; });
    clipStates.push({ clip, frames, frameEnds, totalDuration, image: frameImage, index: 0, warmImages });
  }
  elements.animationGrid.append(clipFragment);

  let playing = clipStates.length > 0;
  let animationRequest = 0;
  let elapsedMs = 0;
  let previousTimestamp = null;
  const updatePlaybackLabel = () => {
    elements.toggle.disabled = clipStates.length === 0;
    elements.toggle.setAttribute("aria-pressed", String(playing));
    elements.toggle.querySelector(".playback-icon").textContent = playing ? "Ⅱ" : "▷";
    elements.toggle.querySelector(".playback-label").textContent = playing ? "暂停播放" : "继续播放";
    elements.animationStatus.textContent = clipStates.length ? `${playing ? "正在播放" : "已暂停"} · ${clipStates.length} 组动作` : "本包暂无动作";
  };
  const advanceAnimation = (timestamp) => {
    if (!playing) return;
    if (previousTimestamp !== null && !document.hidden) elapsedMs += timestamp - previousTimestamp;
    previousTimestamp = timestamp;
    for (const state of clipStates) {
      const position = state.clip.loop === false ? Math.min(elapsedMs, state.totalDuration - 0.001) : elapsedMs % state.totalDuration;
      const index = state.frameEnds.findIndex((end) => position < end);
      const nextIndex = index >= 0 ? index : state.frames.length - 1;
      if (nextIndex !== state.index) {
        state.index = nextIndex;
        state.image.src = localFile(state.frames[nextIndex].file);
        state.image.dataset.frameIndex = String(nextIndex);
      }
    }
    animationRequest = requestAnimationFrame(advanceAnimation);
  };
  elements.toggle.addEventListener("click", () => {
    if (!clipStates.length) return;
    playing = !playing;
    previousTimestamp = null;
    if (playing) animationRequest = requestAnimationFrame(advanceAnimation);
    else cancelAnimationFrame(animationRequest);
    updatePlaybackLabel();
  });
  document.addEventListener("visibilitychange", () => { previousTimestamp = null; });
  window.addEventListener("pagehide", () => { cancelAnimationFrame(animationRequest); });
  updatePlaybackLabel();
  if (playing) animationRequest = requestAnimationFrame(advanceAnimation);
})();
