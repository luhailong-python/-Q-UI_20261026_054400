"""Freeze a small review-stage supplement; accepted art/base ZIP stay unchanged."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil
import sys
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
UNITY = ROOT.parent / "unity-project-v1"
RECORDS = ROOT / "records/review-stage"


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def main():
    dest = ROOT / "delivery/yifu_zhen_wanyao_review_stage_20261128.zip"
    if dest.exists():
        raise FileExistsError("Preserve the existing stage package; choose a new version")
    subprocess.run([sys.executable, str(ROOT / "source/verify_complete_delivery.py")], check=True)
    browser = read(RECORDS / "browser-validation.json")
    audit = read(ROOT / "records/history-reference-review/audit.json")
    candidate = read(ROOT / "candidates/reference-refresh-20261128/candidate-review.json")
    imported = read(UNITY / "IntegrationReports/editor-import.json")
    play = read(UNITY / "IntegrationReports/playmode-review.json")
    stable = read(UNITY / "IntegrationReports/guid-stability.json")
    assert browser["passed"] and audit["groupCount"] == 22 and audit["formalDerivedFileIdCount"] == 105
    assert not audit["integrityErrors"] and audit["all22HistoricalRecordsHaveNoAttachedImage"]
    assert candidate["technicalChecksPassed"] and len(candidate["references"]) == 3
    assert all(a["actuallyViewed"] and a["actuallyAttached"] for a in candidate["references"])
    assert candidate["actualVisualReview"]["performed"] and not candidate["formalReplacementPerformed"]
    assert imported["passed"] and play["functionalChecksPassed"] and stable["passed"]
    # The Editor Search diagnostic is intentionally retained. It does not turn a
    # stage supplement into an accepted complete game or a clean Editor session.
    copies = []
    for source in ["editor-import.json", "playmode-review.json", "guid-stability.json"]:
        src = UNITY / "IntegrationReports" / source
        target = RECORDS / ("unity-" + source)
        shutil.copyfile(src, target)
        copies.append({"source": str(src), "file": target.relative_to(ROOT).as_posix(), "sha256": sha(target)})
    for file in play["captureFiles"]:
        src = UNITY / file
        target = ROOT / "previews/review-stage" / ("unity-" + src.name)
        shutil.copyfile(src, target)
        copies.append({"source": str(src), "file": target.relative_to(ROOT).as_posix(), "sha256": sha(target)})
    status = {
        "recordedAtUtc": datetime.now(timezone.utc).isoformat(),
        "stage": "art-review-and-engine-integration", "stagePackage": True,
        "formalArtImages": 242, "originalUiDesigns": 131, "adoptedWalkFrames": 44,
        "browserValidationPassed": True, "historicalTextOnlyMasters": 22,
        "historicalFormalDerivedFileIds": 105, "historicalUniquePixelHashes": 101,
        "historicalImageInputsRewritten": False, "candidateCount": 1,
        "candidateState": "awaiting-user-visual-review", "candidateFormalReplacement": False,
        "realUnityEditorVersion": imported["editorVersion"], "unityImportPassed": imported["passed"],
        "unityPlayModeFunctionalChecksPassed": play["functionalChecksPassed"],
        "unityEditorSessionClean": play["editorSessionClean"], "unityPlayModeOverallPassed": play["passed"],
        "unityEditorDiagnostics": play["editorDiagnostics"],
        "wholeGameFinalAccepted": False, "realCombatGameplayVerified": False,
        "physicalDeviceVerified": False, "motherLibraryReleaseReferenceUpdated": False,
        "pending": ["User visual review of the referenced dagger candidate", "Clean Editor run without Search indexing exception",
                    "Real combat/skill/UI binding and crowded-game visual validation", "Physical input, device/safe-area/performance verification"],
        "engineEvidenceCopies": copies,
    }
    write(RECORDS / "status.json", status)
    selected = set()
    for file in ["index.html", "catalog.js", "catalog.css", "catalog-view.js", "playback.html",
                 "composite-playback.html", "fx-playback.html", "review-player.css", "review-player.js"]:
        selected.add(ROOT / "previews" / file)
    for folder in ["candidates/reference-refresh-20261128", "records/history-reference-review",
                   "previews/history-reference-review", "records/review-stage", "previews/review-stage"]:
        selected.update(p for p in (ROOT / folder).rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    for file in ["AGENTS.md", "IMAGE_MODEL_POLICY.md", "docs/REFERENCE_IMAGE_WORKFLOW.md",
                 "docs/REVIEW_STAGE_20261128.md", "docs/COMPLETE_DELIVERY.md", "docs/ACCEPTANCE.md", "branding-v1/README.md",
                 "source/build_review_catalog.py", "source/build_review_players.py", "source/qa_review_stage.cjs",
                 "source/finalize_review_stage.py"]:
        selected.add(ROOT / file)
    entries = []
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in sorted(selected):
            assert path.resolve().is_relative_to(ROOT.resolve())
            rel = path.relative_to(ROOT).as_posix()
            archive.write(path, "yifu_zhen_wanyao_art/" + rel)
            entries.append({"file": rel, "sha256": sha(path), "bytes": path.stat().st_size})
    with zipfile.ZipFile(dest) as archive:
        for entry in entries:
            data = archive.read("yifu_zhen_wanyao_art/" + entry["file"])
            assert hashlib.sha256(data).hexdigest() == entry["sha256"]
    base = read(ROOT / "records/complete-delivery-package.json")
    report = {"stagePackage": True, "wholeGameFinalAccepted": False,
              "file": dest.relative_to(ROOT).as_posix(), "bytes": dest.stat().st_size, "sha256": sha(dest),
              "requiresBasePackage": base["file"], "requiresBaseSha256": base["sha256"],
              "baseArchivePreserved": sha(ROOT / base["file"]) == base["sha256"],
              "entryCount": len(entries), "archiveHashesAndCrcVerified": True, "entries": entries}
    assert report["baseArchivePreserved"]
    write(RECORDS / "stage-package.json", report)
    dest.with_suffix(".zip.sha256").write_text(report["sha256"] + "  " + dest.name + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: report[k] for k in ["file", "bytes", "sha256", "entryCount", "stagePackage", "wholeGameFinalAccepted"]}))


if __name__ == "__main__":
    main()
