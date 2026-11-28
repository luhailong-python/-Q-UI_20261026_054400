"""Rebuild portable player shells; timing/rendering lives in review-player.js."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "playback.html": ("walk", "单角色 · 浅深底逐帧", "每身份四张原画，固定画布与根点；正常、半速与相邻帧比较。"),
    "composite-playback.html": ("composite", "全身份 · 地面叠加", "11身份与弹体/掉落同屏，检查透明、比例和重复地面；不是战斗游戏。"),
    "fx-playback.html": ("fx", "爆裂、流火与引力井", "爆裂在游戏中为单次播放，本页重复供审片；引力井为静态作用区。"),
}


def main():
    for file, (mode, title, description) in PAGES.items():
        html = f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>一符镇万妖 · {title}</title>
<link rel="stylesheet" href="review-player.css"><script defer src="catalog.js"></script><script defer src="review-player.js"></script></head>
<body data-review="{mode}"><a href="index.html">← 全量资源审片</a><h1>{title}</h1><p>{description}</p>
<p class="notice">阶段审片：采用当前正式清单；素材播放不等于Unity完整游戏与设备验收。</p>
<div class="controls"><label id="actor-label">身份 <select id="actor"></select></label>
<button id="toggle">暂停</button><button id="prev">上一帧</button><button id="next">下一帧</button><button id="restart">从头播放</button>
<label>速度 <select id="speed"><option value="1">正常 1×</option><option value="0.5">半速 0.5×</option></select></label>
<button id="orientation" hidden>查看竖向画幅</button></div>
<p id="info" role="status" aria-live="off">读取实际图片…</p><p id="status"></p>
<div id="walk-stages" class="pair" hidden><div class="frame"><img id="light" alt="当前角色浅底"><span class="root"></span></div><div class="frame dark"><img id="dark" alt="当前角色深底"><span class="root"></span></div></div>
<div id="canvas-stages" hidden><canvas id="board" width="1152" height="760" aria-label="素材叠加审片"></canvas><canvas id="board-dark" width="768" height="280" hidden aria-label="特效深底审片"></canvas></div>
</body></html>'''
        (ROOT / "previews" / file).write_text(html, encoding="utf-8", newline="\n")
    print("Generated three portable player shells")


if __name__ == "__main__":
    main()
