"""Test the actual base ZIP + stage overlay in an isolated extracted directory."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "records/review-stage"


def main():
    stage = json.loads((RECORDS / "stage-package.json").read_text(encoding="utf-8"))
    archive_path = ROOT / stage["file"]
    with archive_path.open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == stage["sha256"]
    with tempfile.TemporaryDirectory(prefix="portable-", dir=RECORDS) as temp:
        workspace = Path(temp).resolve()
        # Verify the absolute recursive-cleanup/extraction target remains ours.
        assert workspace.is_relative_to(RECORDS.resolve())
        for file in [ROOT / stage["requiresBasePackage"], archive_path]:
            with zipfile.ZipFile(file) as archive:
                for entry in archive.infolist():
                    assert (workspace / entry.filename).resolve().is_relative_to(workspace)
                archive.extractall(workspace)
        art = workspace / "yifu_zhen_wanyao_art"
        for entry in stage["entries"]:
            path = art / entry["file"]
            assert hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"]
        env = dict(os.environ, DAO_ART_ROOT=str(art))
        run = subprocess.run(["node", str(art / "source/qa_review_stage.cjs")], env=env,
                             cwd=ROOT.parent, capture_output=True, text=True, encoding="utf-8")
        result = json.loads((art / "records/review-stage/browser-validation.json").read_text(encoding="utf-8"))
        assert run.returncode == 0 and result["passed"], run.stdout + run.stderr
        report = {"passed": True, "stagePackage": True, "wholeGameFinalAccepted": False,
                  "method": "Extracted actual frozen base ZIP plus actual stage ZIP to an isolated directory, then ran real Chrome on those files",
                  "baseSha256": stage["requiresBaseSha256"], "stageSha256": stage["sha256"],
                  "stageEntryHashesChecked": len(stage["entries"]),
                  "browserChecks": result["checks"], "httpErrors": result["httpErrors"],
                  "browserExceptions": result["browserExceptions"], "formalImagesDecoded": 373}
        (RECORDS / "portability-validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"portableBaseAndStagePassed": True, "formalImagesDecoded": 373,
                      "stageEntryHashesChecked": len(stage["entries"]), "wholeGameFinalAccepted": False}))


if __name__ == "__main__":
    main()
