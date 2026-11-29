"""Technical atlas ownership cropping and registration, preserving original painted pixels."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
ASSETS = OUT / "assets/characters"
ASSETS.mkdir(parents=True, exist_ok=True)
MANIFEST = json.loads((ROOT / "records/complete-art-manifest.json").read_text("utf-8-sig"))
BASE = {a["id"]: a for a in MANIFEST["assets"]}
SOURCE = ROOT / "candidates/reference-refresh-all-20261128"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def write(p, data):
    Path(p).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def measure(im):
    al = im.getchannel("A")
    bbox = al.point(lambda a: 255 if a >= 16 else 0).getbbox()
    return {"mode": im.mode, "alphaRange": list(al.getextrema()), "visibleBBoxAlpha16": list(bbox) if bbox else None,
            "visibleMarginsLTRB": [bbox[0], bbox[1], im.width-bbox[2], im.height-bbox[3]] if bbox else None}


def actor_info(key):
    if key.startswith("hero_"):
        src = SOURCE / "ui-environment/21-hero-roster.png"
        record = SOURCE / "ui-environment/21-hero-roster.generation.json"
        ownership = {"hero_daotong": [0, 0, 532, 1024], "hero_lingyi": [532, 0, 994, 1024],
                     "hero_leixiu": [994, 0, 1536, 1024]}[key]
        ids = ["original-base__" + key]
    else:
        src = SOURCE / ("characters/" + key + "-candidate.png")
        record = SOURCE / ("characters/" + key + ".generation.json")
        ownership = [0, 0, *Image.open(src).size]
        if key in ("orig_mob05", "orig_mob06"):
            ids = [key + "_" + x for x in ("runtime", "portrait", "target")]
        else:
            ids = ["original-base__" + key + "_" + x for x in ("runtime_E", "portrait", "target")]
    return src, record, ownership, ids


def export(key):
    src, record, own, ids = actor_info(key)
    evidence = json.loads(record.read_text("utf-8"))
    args = evidence.get("args", evidence.get("actualSubmittedToolArguments"))
    assert len(args["referenced_image_paths"]) == 3
    metadata = {r["path"]: r for r in evidence["references"]}
    refs = []
    for p in args["referenced_image_paths"]:
        r = metadata[p]
        assert sha(p) == r["sha256"]
        refs.append({"file": p, "purpose": r["purpose"], "sha256": r["sha256"],
                     "actualInputForNativeCandidate": True, "evidence": str(record)})
    full = Image.open(src).convert("RGBA")
    im = full.crop(tuple(own))
    b = measure(im)["visibleBBoxAlpha16"]
    assert b
    outputs = []
    for aid in ids:
        old = BASE[aid]
        assert sha(ROOT / old["file"]) == old["sha256"]
        old_im = Image.open(ROOT / old["file"]).convert("RGBA")
        old_b = measure(old_im)["visibleBBoxAlpha16"]
        width, height = old["size"]
        scale = min((old_b[2]-old_b[0])/(b[2]-b[0]), (old_b[3]-old_b[1])/(b[3]-b[1]), 1.0)
        body = aid.endswith("runtime") or aid.endswith("runtime_E") or key.startswith("hero_")
        source_anchor = [(b[0]+b[2])/2, b[3] if body else (b[1]+b[3])/2]
        anchor = [round(old["pivot"][0]*width), round((1-old["pivot"][1])*height)] if body else [(old_b[0]+old_b[2])/2,(old_b[1]+old_b[3])/2]
        resized = [round(im.width*scale), round(im.height*scale)]
        actual_scale = [resized[0]/im.width, resized[1]/im.height]
        offset = [round(anchor[i]-source_anchor[i]*actual_scale[i]) for i in range(2)]
        scaled = im.convert("RGBa").resize(tuple(resized), Image.Resampling.LANCZOS).convert("RGBA")
        canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        canvas.alpha_composite(scaled, tuple(offset))
        # Check pixels outside destination, without removing alpha or repainting the sprite.
        extended = Image.new("RGBA", (max(width, offset[0]+resized[0])-min(0,offset[0]),
                                       max(height, offset[1]+resized[1])-min(0,offset[1])), (0,0,0,0))
        origin = [-min(0,offset[0]),-min(0,offset[1])]
        extended.alpha_composite(scaled,(offset[0]+origin[0],offset[1]+origin[1]))
        outside = extended.getchannel("A")
        ImageDraw.Draw(outside).rectangle((origin[0],origin[1],origin[0]+width-1,origin[1]+height-1),fill=0)
        clipped_visible = sum(outside.histogram()[16:])
        clipped_nonzero = sum(outside.histogram()[1:])
        assert clipped_visible == 0, (aid, "visible clipping")
        path = ASSETS / (aid + ".png")
        canvas.save(path)
        outputs.append({
            "id": aid, "actor": key, "file": path.relative_to(ROOT).as_posix(), "sha256": sha(path),
            "size": [width,height], "pivot": old["pivot"], "borderLeftBottomRightTop": old["borderLeftBottomRightTop"],
            "baselineFile": old["file"], "baselineSha256": old["sha256"],
            "nativeCandidate": str(src), "nativeCandidateSha256": sha(src),
            "nativeGenerationRecord": str(record), "nativeGenerationRecordSha256": sha(record),
            "actualReferenceImages": refs, "userAdoptionApproved": True,
            "approvalEvidence": "2026-11-28: user confirmed all26 candidate visual direction and authorized formal slicing, motion matching and Unity integration, as relayed by root.",
            "operation": "Ownership-rectangle crop, premultiplied-alpha Lanczos uniform downscale, integer placement onto baseline-size canvas; no repaint, masking, alpha threshold cleanup, or detail upscaling.",
            "sourceRectTopLeftXYWH": [own[0],own[1],own[2]-own[0],own[3]-own[1]],
            "sourceAnchorXY": source_anchor, "outputAnchorTopLeftXY": anchor,
            "actualTransformedAnchorXY": [source_anchor[i]*actual_scale[i]+offset[i] for i in range(2)],
            "transform": {"scale": scale, "actualRasterScaleXY": actual_scale, "resizedSize": resized,
                          "offsetTopLeft": offset, "croppedNonzeroAlphaPixels": clipped_nonzero,
                          "croppedVisibleAlpha16Pixels": clipped_visible, "nativeDetailIncreased": False,
                          "sizeRule": "Fit new alpha>=16 visible silhouette within prior visible width/height; align body physical root to unchanged baseline pivot or center UI portrait/target."},
            "measurements": measure(canvas), "runtimeSourceStatus": "adopted-user-approved-runtime-override",
            "unityImportVerified": False, "unityPlayModeResourceVerified": False,
            "realCombatGameplayVerified": False,
        })
    return outputs


def contact(rows):
    keys = ["hero_daotong","hero_lingyi","hero_leixiu","orig_boss01","orig_boss_minor",*['orig_mob%02d'%i for i in range(1,7)]]
    sheets=[]
    for start in range(0,len(keys),4):
        subset=keys[start:start+4]
        canvas=Image.new("RGB",(1400,len(subset)*310),"#e4dfd1")
        draw=ImageDraw.Draw(canvas)
        for j,key in enumerate(subset):
            body=next(a for a in rows if a['actor']==key and (a['id'].endswith('runtime') or a['id'].endswith('runtime_E') or key.startswith('hero_')))
            paths=[ROOT/body['file']]+[ROOT/('assets/motion/'+key+'/walk/'+key+'_walk_%02d.png'%i) for i in range(4)]
            for col,path in enumerate(paths):
                im=Image.open(path).convert('RGBA');im.thumbnail((270,270),Image.Resampling.LANCZOS)
                bg=Image.new('RGBA',(280,280),'#f5efdd' if col==0 else '#243c34')
                bg.alpha_composite(im,((280-im.width)//2,(280-im.height)//2));canvas.paste(bg.convert('RGB'),(col*280,j*310+27))
            draw.text((8,j*310+8),key+' | NEW registered master | old walk00 | old walk01 | old walk02 | old walk03',fill='black')
        p=OUT/('character-motion-review-5col-%02d.jpg'%(start//4+1));canvas.save(p,quality=95);sheets.append(str(p))
    return sheets


if __name__=='__main__':
    rows=[]
    for key in ["orig_boss01","orig_boss_minor",*['orig_mob%02d'%i for i in range(1,7)],"hero_daotong","hero_lingyi","hero_leixiu"]:
        rows+=export(key)
    assert len(rows)==27 and len({a['id'] for a in rows})==27
    sheets=contact(rows)
    write(OUT/'characters-overrides.json',{'schemaVersion':1,'createdAtUtc':datetime.now(timezone.utc).isoformat(),
          'scope':'27 user-approved character overrides, preserving immutable baseline source and old animation provenance. Unity evidence belongs to root integration.',
          'assets':rows,'wholeGameFinalAccepted':False,'existing44WalkFramesChanged':False,
          'motionIdentityVisualReview':'pending-contact-inspection','contactSheets':sheets})
    print(json.dumps({'outputs':len(rows),'contactSheets':sheets},ensure_ascii=False))
