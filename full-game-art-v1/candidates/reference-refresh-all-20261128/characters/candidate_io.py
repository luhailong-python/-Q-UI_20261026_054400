"""Persist new candidate evidence without changing accepted assets or old provenance."""
import base64
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def dump(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def begin(data):
    key = data["key"]
    audit = json.loads((ROOT / "records/history-reference-review/audit.json").read_text("utf-8-sig"))
    group = next((g for g in audit["groups"] if g["group"] == data.get("historicalGroup")), None)
    manifest = json.loads((ROOT / "records/complete-art-manifest.json").read_text("utf-8-sig"))
    source = Path(data["args"]["referenced_image_paths"][0])
    derived = group["formalDerivedAssets"] if group else [
        {"id": a["id"], "file": str(ROOT / a["file"]), "sha256": a["sha256"]}
        for a in manifest["assets"] if a.get("sourceAtlas") == "assets/native/" + key + ".png"
    ]
    data.update({
        "schemaVersion": 1,
        "phase": "request-recorded",
        "route": "builtin-image_gen",
        "historicalSource": str(source),
        "historicalSourceSha256": sha(source),
        "oldHistoricalInputRecordUnmodified": True,
        "existingFormalDerivatives": derived,
        "modelAndQualitySelectorsExposed": False,
        "actualSubmittedModel": None,
        "actualSubmittedQuality": None,
        "actualReturnedModel": None,
        "actualReturnedQuality": None,
        "references": [{"path": p, "sha256": sha(p), "purpose": purpose,
                        "actuallyViewedBeforeCall": True,
                        "viewedBeforeCallUtc": data["viewedBeforeCallUtc"]}
                       for p, purpose in zip(data["args"]["referenced_image_paths"], data["referencePurposes"])],
        "formalReplacement": False,
        "userVisualApproval": False,
        "animationCompatibilityVerified": False,
    })
    dump(HERE / (key + ".generation.json"), data)
    return {"request": str(HERE / (key + ".generation.json"))}


def finish(data):
    key = data["key"]
    record = HERE / (key + ".generation.json")
    item = json.loads(record.read_text("utf-8"))
    src = Path(data["generatedFile"])
    out = HERE / (key + "-candidate.png")
    if out.exists():
        raise FileExistsError(out)
    shutil.copy2(src, out)
    image = Image.open(out)
    rgba = image.convert("RGBA")
    alpha = rgba.getchannel("A")
    box = alpha.point(lambda a: 255 if a >= 16 else 0).getbbox()
    item.update({
        "phase": "generated-candidate-pending-review",
        "generatedAtUtc": datetime.now(timezone.utc).isoformat(),
        "rawGeneratedFile": str(src),
        "file": str(out),
        "sha256": sha(out),
        "rawCopyByteIdentical": sha(src) == sha(out),
        "size": list(image.size), "mode": image.mode,
        "alphaRange": list(alpha.getextrema()),
        "visibleBBoxAlpha16": list(box) if box else None,
        "visibleMarginsLTRB": [box[0], box[1], image.width-box[2], image.height-box[3]] if box else None,
        "trueTransparency": image.mode == "RGBA" and alpha.getextrema()[0] == 0 and alpha.getextrema()[1] == 255,
        "technicalNormalizationDone": False,
        "engineImported": False,
        "currentReview": data.get("review"),
    })
    dump(record, item)
    lines = ["# " + key + "：实际附参考的新候选", "", "状态：待用户目验；未替换正式资源，未重新绑定旧行走动画。", "",
             "本次使用内置 image_gen。真实型号与质量未披露，记录为 null。旧纯文历史保留原样。", "",
             "## 参考图（本次调用前实际打开，并作为真实图像输入）", ""]
    lines += ["- `" + r["path"] + "`：" + r["purpose"] + "；SHA256 `" + r["sha256"] + "`。" for r in item["references"]]
    lines += ["", "未使用参考拼图。", "", "## 检查", "",
              "输出：`" + str(out) + "`。", "", "尺寸 " + str(item["size"]) + "，模式 " + item["mode"] + "，Alpha " + str(item["alphaRange"]) + "。",
              "", "完整提示词、实际工具参数、旧源和派生资源、哈希见同名 `.generation.json`。", "",
              item.get("currentReview") or "成图已落盘，待视觉复核。", ""]
    (HERE / (key + "-README.md")).write_text("\n".join(lines), encoding="utf-8")
    return {"file": str(out), "size": item["size"], "alphaRange": item["alphaRange"]}


def contact():
    records = [json.loads(p.read_text("utf-8")) for p in sorted(HERE.glob("*.generation.json"))]
    records = [r for r in records if r.get("file")]
    sheet = Image.new("RGB", (1200, max(1, len(records)) * 320), "#e8e2d4")
    draw = ImageDraw.Draw(sheet)
    for row, r in enumerate(records):
        key = r["key"]
        paths = [r["historicalSource"], r["args"]["referenced_image_paths"][1], r["file"]]
        for col, path in enumerate(paths):
            bg = Image.new("RGBA", (400, 280), "#303c39" if col == 2 else "#f4eedc")
            im = Image.open(path).convert("RGBA")
            im.thumbnail((360, 260), Image.Resampling.LANCZOS)
            bg.alpha_composite(im, ((400-im.width)//2, (280-im.height)//2))
            sheet.paste(bg.convert("RGB"), (col*400, row*320+30))
        draw.text((12, row*320+8), key + " | old master | accepted walk frame | NEW CANDIDATE", fill="black")
    sheet.save(HERE / "characters-old-walk-new-contact.jpg", quality=92)
    dump(HERE / "characters-summary.json", {"candidateCount": len(records), "files": [{k:r.get(k) for k in ["key","historicalGroup","file","sha256","size","alphaRange","trueTransparency","currentReview"]} for r in records], "formalReplacement": False, "userVisualApproval": False, "existing44AnimationFramesChanged": False})
    return {"contact": str(HERE / "characters-old-walk-new-contact.jpg"), "count": len(records)}


if __name__ == "__main__":
    mode = sys.argv[1]
    data = (json.loads(sys.stdin.read()) if sys.argv[2] == "-" else json.loads(base64.b64decode(sys.argv[2]).decode("utf-8"))) if len(sys.argv) > 2 else None
    print(json.dumps({"begin": begin, "finish": finish}.get(mode, lambda _: contact())(data), ensure_ascii=False))
