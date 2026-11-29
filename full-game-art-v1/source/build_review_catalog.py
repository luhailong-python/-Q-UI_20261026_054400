"""Portable catalog from accepted art; raster assets are never changed."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8-sig"))


def main():
    manifest = read("records/complete-art-manifest.json")
    keys = ("id", "name", "file", "kind", "size", "mode", "sha256", "deliveryGroup", "state")
    assets = [{k: a[k] for k in keys if k in a} for a in manifest["assets"]]
    override_file = ROOT / 'runtime-overrides-v3/manifest.json'
    overrides = read('runtime-overrides-v3/manifest.json')['assets'] if override_file.is_file() else []
    adopted = {a['id']: a for a in overrides}
    for asset in assets:
        replacement = adopted.get(asset['id'])
        if replacement:
            assert replacement['userAdoptionApproved']
            file = ROOT / replacement['file']
            assert hashlib.sha256(file.read_bytes()).hexdigest() == replacement['sha256']
            asset['baselineFile'] = asset['file']
            asset.update({k: replacement[k] for k in ('file','sha256','size','mode') if k in replacement})
            asset['sourceLayer'] = 'approved-reference-refresh-v3'
        else:
            asset['sourceLayer'] = 'preserved-baseline'
    screens = [{"id": a["file"], "name": Path(a["file"]).stem, "kind": "ui-design",
                **{k: a[k] for k in ("file", "sha256", "orientation", "state") if k in a}}
               for a in manifest["screens"]]
    clips = []
    for clip in read("records/walk-exports.json")["clips"]:
        row = {k: clip[k] for k in ("id", "actor", "name", "durationMs", "size", "pivot",
                                    "outputAnchorTopLeftXY", "playbackAccepted")}
        row["frames"] = [{k: f[k] for k in ("file", "sha256", "durationMs")} for f in clip["frames"]]
        clips.append(row)
    fonts = [{k: f[k] for k in ("id", "family", "fontFile", "fontSha256", "licenseFile")}
             for f in read("records/font-sources.json")["fontFiles"]]
    data = {"assets": assets, "screens": screens, "clips": clips, "fonts": fonts,
            "stage": "approved-reference-refresh-v3" if adopted else "art-review-integration-stage",
            "adoptedReferenceRefreshAssetCount": len(adopted), "wholeGameFinalAccepted": False}
    js = "// Generated from accepted manifests; no absolute source paths.\nwindow.DAO_REVIEW_CATALOG = "
    js += json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (ROOT / "previews/catalog.js").write_text(js, encoding="utf-8", newline="\n")
    print(json.dumps({"assets": len(assets), "screens": len(screens), "clips": len(clips), "fonts": len(fonts)}))


if __name__ == "__main__":
    main()
