'use strict';
(() => {
  const data = window.DAO_REVIEW_CATALOG, $ = id => document.getElementById(id);
  const names = {abilities:'能力图标',branding:'品牌','character-walk-frame':'动作帧',combat:'战斗 / 拾取',environment:'环境','new-static':'补齐角色 / 辅助','original-base':'角色 / 原创基础','preserved-ui':'原界面控件','technical-data':'技术纹理','ui-design':'UI 设计'};
  let group = 'assets';
  function sourceRows() { return group === 'screens' ? data.screens : group === 'branding' ? data.assets.filter(a => a.deliveryGroup === 'branding') : data.assets; }
  function kind(a) { return a.kind || a.deliveryGroup; }
  function open(row) {
    $('detail-title').textContent = row.name; $('detail-image').src = '../' + row.file; $('detail-image').alt = row.name;
    $('detail-info').textContent = [row.size ? row.size.join(' × ') + ' px' : '',row.mode || '',row.orientation || '',row.state || ''].filter(Boolean).join(' · ');
    $('detail-path').textContent = row.file; $('detail-sha').textContent = row.sha256; $('original').href = '../' + row.file; $('detail').showModal();
  }
  function categories() { $('kind').replaceChildren(new Option('全部类别','')); for (const k of [...new Set(sourceRows().map(kind))].sort()) $('kind').add(new Option(names[k] || k,k)); }
  function render() {
    $('gallery').hidden = group === 'fonts'; $('fonts').hidden = group !== 'fonts'; $('search').disabled = $('kind').disabled = group === 'fonts'; $('gallery').replaceChildren();
    if (group === 'fonts') { $('count').textContent = '两套字体与各自 OFL 许可 · 正文 / 标题示例'; $('empty').hidden = true; return; }
    const query = $('search').value.trim().toLowerCase(), category = $('kind').value;
    const rows = sourceRows().filter(a => (!category || kind(a) === category) && [a.name,a.file,a.state,a.orientation,a.id].join(' ').toLowerCase().includes(query));
    $('count').textContent = `显示 ${rows.length} / ${sourceRows().length} 张 · ${group === 'screens' ? '已保留的横竖设计与状态图' : group === 'branding' ? '正式名称与透明品牌导出' : '正式采用资源'}`; $('empty').hidden = rows.length !== 0;
    for (const row of rows) {
      const card = document.createElement('article'); card.className = 'card'; card.dataset.file = row.file; card.dataset.ui = group === 'screens';
      const button = document.createElement('button'); button.className = 'thumb'; button.setAttribute('aria-label','查看 ' + row.name);
      const im = new Image(); im.src = '../' + row.file; im.alt = row.name; im.loading = 'lazy'; im.decoding = 'async'; im.onerror = () => { card.classList.add('bad-image'); card.dataset.loadError = 'true'; }; button.append(im); button.onclick = () => open(row);
      const caption = document.createElement('div'); caption.className = 'caption'; const title = document.createElement('strong'); title.textContent = row.name;
      const meta = document.createElement('small'); meta.textContent = [names[kind(row)] || kind(row),row.size ? row.size.join('×') : '',row.orientation || '',row.state && row.state !== 'normal' ? row.state : ''].filter(Boolean).join(' · ');
      caption.append(title,meta); card.append(button,caption); $('gallery').append(card);
    }
    document.body.dataset.group = group; document.body.dataset.resultCount = rows.length;
  }
  for (const f of data.fonts) {
    const card = document.createElement('article'); card.className = 'font-card'; const title = document.createElement('h2'); title.textContent = f.family;
    const text = document.createElement('p'); text.className = 'font-sample' + (f.id === 'ma-shan-zheng' ? ' font-title-sample' : ''); text.textContent = f.id === 'ma-shan-zheng' ? '一符镇万妖　青云道童　灵符护身' : '一符镇万妖　青云道童　灵符护身　天地玄黄 · 0123456789';
    const note = document.createElement('p'); note.className = 'font-note'; note.textContent = f.id === 'ma-shan-zheng' ? '装饰标题示例；缺字时整条标签回退 Noto 正文字体。示例不等同于实际游戏字体绑定验收。' : '正文示例。横竖布局与真实设备文本表现仍需接入验收。';
    const link = document.createElement('a'); link.href = '../' + f.fontFile; link.textContent = '字体文件'; const license = document.createElement('a'); license.href = '../' + f.licenseFile; license.textContent = 'OFL 许可'; license.style.marginLeft = '20px';
    card.append(title,text,note,link,license); $('fonts').append(card);
  }
  document.querySelectorAll('[data-group]').forEach(button => button.onclick = () => { group = button.dataset.group; document.querySelectorAll('[data-group]').forEach(b => b.setAttribute('aria-pressed',String(b === button))); $('search').value = ''; categories(); render(); });
  $('search').oninput = render; $('kind').onchange = render; $('background').onchange = () => { const v = $('background').value; $('gallery').className = 'gallery ' + v; $('detail-stage').className = 'detail-stage ' + v; };
  $('close').onclick = () => $('detail').close();
  $('detail').onclick = e => { if (e.target === $('detail')) { const r = e.target.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) e.target.close(); } };
  categories(); render(); document.body.dataset.ready = 'true';
})();
