"""Build a file://-portable, per-source comparison for the26 refresh candidates."""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
from urllib.parse import quote
import argparse
import hashlib
import json
import os
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'candidates/reference-refresh-all-20261128'


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def url(path):
    try:
        return quote(os.path.relpath(path, OUT).replace('\\', '/'), safe='/:-._~')
    except ValueError:
        return path.as_uri()


def measurements(path):
    with Image.open(path) as image:
        image.load()
        alpha = image.getchannel('A') if 'A' in image.getbands() else None
        bbox = alpha.point(lambda x: 255 if x >= 16 else 0).getbbox() if alpha else None
        return {'size': list(image.size), 'mode': image.mode,
                'sha256': sha(path), 'alphaRange': list(alpha.getextrema()) if alpha else None,
                'visibleBBoxAlpha16': list(bbox) if bbox else None,
                'hasTrueTransparency': alpha is not None and alpha.getextrema()[0] == 0 and alpha.getextrema()[1] > 0}


NAMES = {
    1: '能力图标A', 2: '能力图标B', 3: '能力图标C', 4: '爆炸六帧',
    5: '火场六帧', 6: '粒子六件', 7: '经验与钱币掉落',
    8: '弹体A', 9: '弹体B与发射物', 10: '武器实体',
    11: '玄坛石尊', 12: '铜铃卫', 13: '青符灵', 14: '苔玉小魁',
    15: '灯芯小魅', 16: '竹甲小妖', 17: '四基础能力图标',
    18: '宝箱三状态', 19: '纸质面板', 20: '四消耗品',
    21: '三名英雄名册', 22: '界面控件', 23: '桃木小傀',
    24: '玄甲山魈', 25: '辅助效果', 26: '连续战斗地面',
}


HTML = '''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>一符镇万妖 · 26组附参考候选比较</title><link rel="stylesheet" href="review.css"></head>
<body data-art-background="checker"><header><p class="eyebrow">一符镇万妖 · 美术比较</p>
<h1>26组实际附参考的新候选</h1>
<p>原22组历史纯文母图，加本次追溯补出的4组。这里展示新旧图与逐张实际输入证据，候选仍需目验和导出检查。</p>
<p class="notice">候选未替换正式图；当前页面不代表全部242张资源都已重新生图。真实战斗、设备表现与整款终版仍待验。</p>
<p id="dagger-adoption">匕首已按你的选择独立采用：<a href="../../runtime-overrides-v2/README.md" target="_blank" rel="noopener">查看采用记录</a> · <a href="../../runtime-overrides-v2/assets/combat/weapons/weapon_dagger.png" target="_blank" rel="noopener">运行PNG</a></p>
<div id="summary" class="summary" aria-live="polite"></div></header>
<section class="controls" aria-label="比较筛选"><label>查找<input id="search" type="search" placeholder="组号、名称、源图或备注"></label>
<label>分类<select id="category"><option value="all">全部26组</option><option value="characters">人物与妖怪</option><option value="combat">战斗与掉落</option><option value="ui-environment">图标、界面与环境</option></select></label>
<label>进度<select id="status"><option value="all">全部进度</option><option value="generated">已落盘可比较</option><option value="pending">待成图</option><option value="evidence-pending">调用记录待补全</option></select></label>
<div class="backgrounds" role="group" aria-label="透明背景"><button type="button" data-background="checker" aria-pressed="true">棋盘</button><button type="button" data-background="light" aria-pressed="false">浅色</button><button type="button" data-background="dark" aria-pressed="false">深色</button></div></section>
<main><p id="visible-count" aria-live="polite"></p><div id="groups"></div><p id="empty" hidden>没有符合条件的组。</p></main>
<footer><p id="build-stamp"></p><p>页面可直接双击打开；所有比较数据随data.js保存，不请求本地JSON。逐图绝对参考路径、用途、SHA与记录链接在各组“参考图与检查”内。</p></footer>
<script src="data.js"></script><script src="review.js"></script></body></html>
'''

CSS = '''*{box-sizing:border-box}html{color-scheme:light}body{margin:0;background:#f4f0e3;color:#183f34;font:16px/1.55 system-ui,"Microsoft YaHei",sans-serif}header,main,footer,.controls{max-width:1440px;margin:auto;padding:24px}.eyebrow{letter-spacing:.12em;font-size:13px;color:#587165;margin:0}h1{font-size:clamp(26px,4vw,42px);line-height:1.2;margin:8px 0 14px}p{margin:10px 0}a{color:#176e62;text-underline-offset:3px;overflow-wrap:anywhere}.notice{padding:12px 16px;border-left:4px solid #b78233;background:#fff6d9;border-radius:0 8px 8px 0}.summary{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}.summary span,.badge{background:#e3eada;border:1px solid #ccd8c3;border-radius:30px;padding:5px 12px;font-size:14px}.controls{display:flex;align-items:end;gap:16px;flex-wrap:wrap;border-top:1px solid #d8dccb;border-bottom:1px solid #d8dccb;background:#f9f7ef;position:sticky;top:0;z-index:5}label{display:grid;gap:4px;font-size:14px}input,select,button{font:inherit;color:inherit;border:1px solid #bacbb9;border-radius:7px;background:#fffef7;padding:9px 12px}input{width:280px;max-width:100%}button{cursor:pointer}button[aria-pressed="true"]{background:#285b48;color:#fff8e6;border-color:#285b48}.backgrounds{display:flex;gap:6px}#groups{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}.group{min-width:0;background:#fffdf6;border:1px solid #d2d8c7;border-radius:13px;overflow:hidden;box-shadow:0 3px 15px #264a3610}.group header{padding:16px 18px}.group h2{font-size:21px;line-height:1.35;margin:0 0 7px}.group .tagline{font-size:13px;color:#607265;margin:0}.compare{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:#d2d8c7}.compare figure{margin:0;min-width:0;background:#fffdf6}.compare figcaption{padding:8px 12px;font-size:13px}.art-area{height:300px;display:flex;align-items:center;justify-content:center;padding:12px;background-color:#efe9da;background-image:linear-gradient(45deg,#d8d2c3 25%,transparent 25%),linear-gradient(-45deg,#d8d2c3 25%,transparent 25%),linear-gradient(45deg,transparent 75%,#d8d2c3 75%),linear-gradient(-45deg,transparent 75%,#d8d2c3 75%);background-size:24px 24px;background-position:0 0,0 12px,12px -12px,-12px 0}.art-area img{display:block;max-width:100%;max-height:100%;object-fit:contain}.art-area a{display:flex;width:100%;height:100%;align-items:center;justify-content:center}.art-area .pending{color:#5e7067;text-align:center;background:#f8f6eddd;padding:20px;border-radius:8px}.group details{padding:13px 18px;border-top:1px solid #e4e7dc;font-size:14px}.group summary{cursor:pointer;font-weight:600}.details-body{margin-top:10px}.meta{font-size:13px;color:#53685e}.hash,.path{font-family:ui-monospace,Consolas,monospace;font-size:12px;word-break:break-all}.finding{border-left:3px solid #9ab786;padding-left:10px}.references{padding-left:18px}.references li{margin-bottom:10px}.refs-label{font-weight:600}.pill{display:inline-block;font-size:12px;background:#eceddf;border-radius:5px;padding:2px 7px}.pill.pending{background:#fff0ca;color:#765619}.pill.confirmed{background:#dcebdc;color:#275b3e}.group footer{padding:0 18px 14px;font-size:12px}.dark .art-area,body[data-art-background="dark"] .art-area{background:#15372f;background-image:none}body[data-art-background="light"] .art-area{background:#fbf5e5;background-image:none}footer{font-size:13px;color:#617265}#empty{padding:40px;text-align:center}[hidden]{display:none!important}@media(max-width:1000px){#groups{grid-template-columns:1fr}.art-area{height:350px}}@media(max-width:550px){header,main,footer,.controls{padding:16px}.controls{position:static;gap:10px}.controls label:first-child{width:100%}input{width:100%}select{max-width:100%}.art-area{height:235px;padding:8px}.group header{padding:14px}.compare figcaption{padding:6px;font-size:12px}.badge{font-size:12px}.group details{padding:12px}.backgrounds{margin-top:6px}h1{font-size:29px}}
'''

JS = '''(()=>{"use strict";const data=window.DAO_REFERENCE_REFRESH_REVIEW;
const byId=id=>document.getElementById(id);const groups=byId("groups");
const esc=value=>String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function link(href,label){return `<a href="${esc(href)}" target="_blank" rel="noopener">${esc(label)}</a>`}
function image(item,label){if(!item)return `<div class="art-area"><span class="pending">等待成图</span></div>`;return `<div class="art-area">${link(item.url,"").replace("></a>",`><img loading="lazy" src="${esc(item.url)}" alt="${esc(label)}"></a>`)}</div>`}
function alpha(value){return value?`${value[0]}–${value[1]}`:"无Alpha通道"}
function card(row){const candidate=row.candidate;const references=row.actualImageInputs||[];
const evidence=row.actualReferenceCallConfirmed?`<span class="pill confirmed">实际附图调用已记录 · ${references.length}张输入</span>`:`<span class="pill pending">${candidate?"成图已落盘，调用结果记录待补全":"等待生成及调用记录"}</span>`;
const measures=candidate?`<p class="meta">${candidate.size.join(" × ")} · ${esc(candidate.mode)} · Alpha ${alpha(candidate.alphaRange)}</p><p class="hash">成图SHA256：${esc(candidate.sha256)}</p>`:"";
const refList=references.length?references.map(ref=>`<li><p>${esc(ref.purpose||"用途待补全")} ${ref.hashMatches===false?'<span class="pill pending">记录SHA不匹配</span>':""}</p><p class="path">${link(ref.url,ref.file)}</p><p class="hash">SHA256：${esc(ref.currentSha256||"文件尚未找到")}</p>${ref.viewedAtUtc?`<p class="meta">调用前查看记录：${esc(ref.viewedAtUtc)}</p>`:""}</li>`).join(""):"<li>此组实际输入记录尚未落盘；不能由提示词路径推断已附图。</li>";
const records=row.records.map(rec=>link(rec.url,rec.name)).join(" · ");
const article=document.createElement("article");article.className="group";article.dataset.group=String(row.group);
article.innerHTML=`<header><h2>${String(row.group).padStart(2,"0")} · ${esc(row.name)}</h2><p class="tagline">${esc(row.oldSource.name)} · 冻结正式派生${row.formalDerivativeCount}张</p><p><span class="badge">${candidate?"新候选待目验 · 未替换正式":"待生成"}</span></p>${evidence}</header><div class="compare"><figure><figcaption>旧源母图 · 保留历史</figcaption>${image(row.oldSource,`第${row.group}组旧源`)}</figure><figure><figcaption>本次附参考候选</figcaption>${image(candidate,`第${row.group}组新候选`)}</figure></div><details><summary>参考图与检查</summary><div class="details-body">${measures}${row.finding?`<p class="finding">${esc(row.finding)}</p>`:""}<p class="meta">候选未完成全部正式切片、pivot、动画或实际游戏接入验收；本页的尺寸及Alpha来自独立读取PNG。</p><p class="refs-label">${row.actualReferenceCallConfirmed?"逐图实际参考":"请求参数中的参考（调用结果待核）"}</p><ol class="references">${refList}</ol><p class="meta">原始记录：${records||"待落盘"}</p><p class="path">旧源：${link(row.oldSource.url,row.oldSource.file)}</p><p class="hash">旧源SHA256：${esc(row.oldSource.sha256)}</p></div></details>`;
return article;}
const cards=data.groups.map(row=>({row,node:card(row)}));cards.forEach(item=>groups.append(item.node));
byId("summary").innerHTML=`<span>源组 ${data.expectedGroupCount}</span><span>已落盘 ${data.generatedGroupCount}</span><span>附图调用记录完整 ${data.actualReferenceCallConfirmedCount}</span><span>新候选采用 0</span>`;
byId("build-stamp").textContent=`比较数据生成：${data.builtAtUtc}；历史来源不改写。`;
function filter(){const query=byId("search").value.trim().toLowerCase(),category=byId("category").value,status=byId("status").value;let visible=0;
for(const {row,node}of cards){const haystack=[row.group,row.name,row.key,row.oldSource.name,row.finding].join(" ").toLowerCase();const matches=(!query||haystack.includes(query))&&(category==="all"||category===row.category)&&(status==="all"||(status==="generated"&&row.candidate)||(status==="pending"&&!row.candidate)||(status==="evidence-pending"&&row.candidate&&!row.actualReferenceCallConfirmed));node.hidden=!matches;if(matches)visible++;}byId("visible-count").textContent=`显示 ${visible} / ${data.expectedGroupCount} 组`;byId("empty").hidden=visible!==0;}
byId("search").addEventListener("input",filter);byId("category").addEventListener("change",filter);byId("status").addEventListener("change",filter);
for(const button of document.querySelectorAll("[data-background]")){button.addEventListener("click",()=>{document.body.dataset.artBackground=button.dataset.background;for(const other of document.querySelectorAll("[data-background]"))other.setAttribute("aria-pressed",String(other===button));});}filter();
window.DAO_REFRESH_REVIEW={getState:()=>({total:data.expectedGroupCount,generated:data.generatedGroupCount,recorded:data.actualReferenceCallConfirmedCount,visible:cards.filter(c=>!c.node.hidden).length,background:document.body.dataset.artBackground}),groups:data.groups};})();
'''


def build(require_complete=False):
    OUT.mkdir(parents=True, exist_ok=True)
    audit = read(ROOT / 'records/history-reference-review/audit.json')
    baseline = read(ROOT / 'records/complete-art-manifest.json')
    groups = []
    for old in audit['groups']:
        number = old['group']
        groups.append({'group': number, 'key': Path(old['source']).stem, 'name': NAMES[number],
                       'old': Path(old['source']), 'historicalRecord': old['generationRecord'],
                       'formalDerivativeCount': len(old['formalDerivedAssets']),
                       'category': 'characters' if 11 <= number <= 16 else 'combat' if 4 <= number <= 10 else 'ui-environment'})
    for number, key, category in [(23, 'orig_mob05', 'characters'), (24, 'orig_mob06', 'characters'),
                                  (25, 'utility_effects', 'ui-environment'), (26, 'env_battle_ground_01', 'ui-environment')]:
        original = ROOT / ('assets/native/' + key + '.png')
        derived = [a for a in baseline['assets'] if a.get('sourceAtlas') == 'assets/native/' + key + '.png' or a.get('sourceFile') == str(original)]
        groups.append({'group': number, 'key': key, 'name': NAMES[number], 'old': original,
                       'historicalRecord': str(original) + '.generation.json',
                       'formalDerivativeCount': len(derived), 'category': category})
    errors = []
    warnings = []
    for row in groups:
        row['records'] = []
        row['evidenceRows'] = []
        row['oldSource'] = {'file': str(row['old']), 'name': row['old'].name, 'url': url(row['old']), 'sha256': sha(row['old'])}
    for directory in ('characters', 'combat', 'ui-environment'):
        folder = OUT / directory
        if not folder.exists():
            continue
        for path in sorted(folder.glob('*.json')):
            try:
                evidence = read(path)
            except (ValueError, OSError) as exc:
                warnings.append(f'Record in progress/unreadable: {path.name}: {exc}')
                continue
            if not isinstance(evidence, dict):
                continue
            args = evidence.get('args', evidence.get('actualSubmittedToolArguments', evidence.get('actualSubmittedParameters', evidence)))
            refs = args.get('referenced_image_paths', []) if isinstance(args, dict) else []
            first_ref = Path(refs[0]).name if refs else None
            # First attached target image is a more robust identity than each
            # producer's optional group numbering for the four supplementary groups.
            row = next((g for g in groups if first_ref and g['old'].name == first_ref), None)
            if row is None:
                number = evidence.get('historicalGroup', evidence.get('sourceGroup', evidence.get('group')))
                row = next((g for g in groups if g['group'] == number and g['category'] == directory), None)
            if row is None:
                key = evidence.get('key', evidence.get('id'))
                row = next((g for g in groups if g['key'] == key and g['category'] == directory), None)
            if row is None:
                continue
            row['records'].append({'name': path.name, 'url': url(path)})
            row['evidenceRows'].append((path, evidence, args, refs))
    output = []
    for row in groups:
        records = row['evidenceRows']
        records.sort(key=lambda item: (item[0].name.endswith('.request.json'), not item[0].name.endswith('.review.json')))
        chosen = records[0] if records else None
        candidate = None
        candidates = []
        for path, evidence, args, refs in records:
            for field in ('file', 'candidateFile', 'outputFile', 'output'):
                value = evidence.get(field)
                if isinstance(value, dict):
                    value = value.get('file')
                if isinstance(value, str) and value.lower().endswith('.png'):
                    maybe = Path(value)
                    if not maybe.is_absolute():
                        maybe = path.parent / maybe
                    if maybe.is_file() and OUT in maybe.parents:
                        candidates.append(maybe)
            stem = path.name.replace('.request.json', '').replace('.review.json', '').replace('.generation.json', '')
            candidates += [path.parent / (stem + suffix) for suffix in ('-candidate.png', '.png')]
        candidate_file = next((p for p in candidates if p.is_file()), None)
        if candidate_file:
            candidate = {'file': str(candidate_file), 'url': url(candidate_file), **measurements(candidate_file)}
        refs_out = []
        confirmed = False
        finding = ''
        if chosen:
            path, evidence, args, refs = chosen
            has_result = bool(evidence.get('generatedAtUtc') or evidence.get('completedAtUtc') or evidence.get('toolReturnedAtUtc') or evidence.get('generatedOriginal') or evidence.get('rawGeneratedFile') or evidence.get('actualImageInputsConfirmed') or evidence.get('actualCallCompleted'))
            confirmed = candidate is not None and bool(refs) and has_result
            ref_metadata = evidence.get('references', [])
            metadata = {r.get('path', r.get('file')): r for r in ref_metadata if isinstance(r, dict)} if isinstance(ref_metadata, list) else {}
            purposes = evidence.get('referencePurposes', evidence.get('referenceRoles', []))
            for i, ref_path in enumerate(refs):
                meta = metadata.get(ref_path, {})
                p = Path(ref_path)
                current = sha(p) if p.is_file() else None
                expected = meta.get('sha256')
                purpose = meta.get('purpose', meta.get('role')) or (purposes[i] if i < len(purposes) else '同类旧源身份与道家Q版色材；具体用途见原始prompt')
                valid = expected == current if expected else None
                if not current or valid is False:
                    errors.append('Missing/hash mismatch reference: ' + str(row['group']) + ' ' + ref_path)
                refs_out.append({'file': ref_path, 'url': url(p), 'purpose': purpose,
                                 'currentSha256': current, 'recordedSha256': expected, 'hashMatches': valid,
                                 'viewedAtUtc': meta.get('viewedAtUtc', meta.get('viewedBeforeCallUtc', evidence.get('viewedBeforeCallUtc', evidence.get('viewedAtUtc', evidence.get('referenceViewedAtUtc'))))),
                                 'actualCallConfirmed': confirmed})
            review = evidence.get('visualReview', {})
            finding = evidence.get('currentReview', evidence.get('reviewFinding', '')) or (review.get('finding', review.get('note', '')) if isinstance(review, dict) else str(review))
            expected = evidence.get('sha256') or (evidence['output'].get('sha256') if isinstance(evidence.get('output'), dict) else None)
            if candidate and expected and expected != candidate['sha256']:
                errors.append('Candidate output record hash mismatch: ' + str(row['group']))
        output.append({'group': row['group'], 'name': row['name'], 'key': row['key'], 'category': row['category'],
                       'oldSource': row['oldSource'], 'formalDerivativeCount': row['formalDerivativeCount'],
                       'records': row['records'], 'candidate': candidate, 'finding': finding,
                       'actualImageInputs': refs_out, 'actualReferenceCallConfirmed': confirmed,
                       'formalReplacement': False, 'userVisualApproval': False,
                       'candidateStatus': 'candidate-pending-user-review-and-normalization' if candidate else 'not-generated-yet'})
    data = {'schemaVersion': 1, 'builtAtUtc': datetime.now(timezone.utc).isoformat(),
            'expectedGroupCount': 26, 'originalHistoricalGroups': 22, 'additionalHistoricalGroups': 4,
            'generatedGroupCount': sum(g['candidate'] is not None for g in output),
            'actualReferenceCallConfirmedCount': sum(g['actualReferenceCallConfirmed'] for g in output),
            'newCandidatesAdopted': 0, 'all242Regenerated': False, 'wholeGameFinalAccepted': False,
            'realCombatGameplayVerified': False, 'physicalDevicesVerified': False,
            'groups': output, 'integrityErrors': errors, 'warnings': warnings,
            'approvedDaggerIsSeparate': '../../runtime-overrides-v2/manifest.json'}
    (OUT / 'data.js').write_text('window.DAO_REFERENCE_REFRESH_REVIEW = ' + json.dumps(data, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
    (OUT / 'index.html').write_text(HTML, encoding='utf-8')
    (OUT / 'review.css').write_text(CSS, encoding='utf-8')
    (OUT / 'review.js').write_text(JS, encoding='utf-8')
    (OUT / 'review-summary.json').write_text(json.dumps({k: v for k, v in data.items() if k != 'groups'}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    lines = ['# 26组历史源母图的实际附参考新候选', '',
             '用户要求原22组全部重新附图制作新候选；本次全量追溯再发现4组，共26组。原有纯文生成记录、冻结242张正式PNG与131张UI设计不改写。', '',
             f'当前成图{data["generatedGroupCount"]}/26组；结果及实际输入记录完整{data["actualReferenceCallConfirmedCount"]}/26组。', '',
             '本目录新候选全部保留待用户目验、切片及运行检查状态，没有自动替换正式图，也不表示242张都已重新附参考生成。匕首另一次独立候选已经用户明确批准并进入runtime-overrides-v2；其采用记录与本目录26组的待审状态分开。', '',
             '直接双击index.html比较新旧图，查看浅/深/棋盘背景、原图与逐图参考证据。data.js离线加载，不fetch本地JSON。文件需保留项目目录结构才能正确读取既有旧源。', '',
             '真实战斗、实体输入设备、移动端安全区和整款终版仍待验。生成器对PNG独立读取尺寸、Alpha和SHA，不把文件存在当作视觉验收。', '',
             '重建命令：`python full-game-art-v1/source/build_reference_refresh_review.py`；全部到齐后可加`--require-complete`，要求26张候选及实际调用结果记录齐全且哈希无误。', '', '## 参考图', '']
    for row in output:
        lines += [f'### {row["group"]:02d} {row["name"]}', '',
                  ('成图：`' + row['candidate']['file'] + '`；待用户目验，未替换正式。') if row['candidate'] else '成图尚未落盘。', '']
        for ref in row['actualImageInputs']:
            status = '实际调用输入有结果记录' if row['actualReferenceCallConfirmed'] else '请求中已列入，调用完成证据待补全'
            lines.append('- `' + ref['file'] + '`：' + ref['purpose'] + '；' + status + '。')
        if not row['actualImageInputs']:
            lines.append('- 尚无可核实的本次实际输入记录，不补造参考事实。')
        lines.append('')
    (OUT / 'README.md').write_text('\n'.join(lines), encoding='utf-8')
    complete = data['generatedGroupCount'] == 26 and data['actualReferenceCallConfirmedCount'] == 26
    print(json.dumps({k: data[k] for k in ('generatedGroupCount', 'actualReferenceCallConfirmedCount', 'integrityErrors', 'warnings')}, ensure_ascii=False))
    if errors or (require_complete and not complete):
        raise SystemExit(1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--require-complete', action='store_true')
    build(parser.parse_args().require_complete)
