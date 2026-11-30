"""Read old in-project evidence; never infer attachments from prompt text.

Writes only sibling audit outputs. F-drive files, external project files, old
ledgers, accepted PNGs and Git are never read or modified by this script.
"""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
import csv
import hashlib
import json

OUT = Path(__file__).resolve().parent
ART = OUT.parents[1]
PROJECT = ART.parent


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def evidence(path):
    path = Path(path).resolve()
    if not path.is_relative_to(PROJECT):
        raise ValueError("Outside permitted project: " + str(path))
    return {"path": str(path), "exists": path.is_file(),
            "sha256": digest(path) if path.is_file() else None}


def recorded_refs(data):
    rows = data.get("references", [])
    if not isinstance(rows, list):
        return [{"recordedValue": rows, "absoluteInputIdentityNotProven": True}]
    out = []
    for row in rows:
        item = dict(row)
        name = row.get("file") or row.get("path")
        item["recordedPath"] = name
        item["currentInputBytesChecked"] = False
        item["inputBytesLimit"] = "Historical external path or conversation thumbnail; not read outside this project."
        if row.get("sha256"):
            for local in [PROJECT / "source/style-reference/mail.png", PROJECT / "source/style-reference/team.png"]:
                if local.is_file() and digest(local) == row["sha256"]:
                    item["matchingLocalReferenceCopy"] = evidence(local)
        out.append(item)
    return out


def write_csv(name, rows):
    keys = sorted({k for r in rows for k in r})
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, keys)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v for k, v in row.items()})


def main():
    ledger_path = ART / "records/reference-coverage-20261128.json"
    runtime_path = ART / "records/runtime-art-manifest-v3.json"
    ledger, runtime = read(ledger_path), read(runtime_path)
    reused = {a["id"]: a for a in read(PROJECT / "records/reused-assets.json")["assets"]}
    monsters = {a["id"]: a for a in read(PROJECT / "records/monster-assets.json")["assets"]}
    aux = {a["id"]: a for a in read(PROJECT / "records/ui-auxiliary-assets.json")["assets"]}
    rows, integrity = [], []
    old = [a for a in ledger["assets"] if a["inputStatus"] == "preserved-source-per-call-image-input-unverified"]
    for item in old:
        local = ART / item["file"]
        ident = item["id"].split("__", 1)[1]
        row = {"id": item["id"], "file": str(local), "expectedSha256": item["sha256"],
               "currentSha256": digest(local), "currentBytesMatch": digest(local) == item["sha256"],
               "previousStatus": item["inputStatus"], "generationEvidence": [], "derivationEvidence": [],
               "actualInputParameters": None, "recordedReferenceIdentities": [], "allAncestralCallsConfirmed": False,
               "originalHistoricalRecordsChanged": False}
        if ident in aux:
            a = aux[ident]
            row.update(status="procedural-ui-data-no-AI-call", sourceGroup="procedural:" + ident,
                       sourceOperation=a["operation"], recipe=a["recipe"],
                       derivationEvidence=[evidence(PROJECT / "records/ui-auxiliary-assets.json"), evidence(PROJECT / "source/compose_ui.py")])
        elif ident.startswith("bg_courtyard_") or ident == "hero_demo":
            relative = "assets/characters/hero_demo.png" if ident == "hero_demo" else "assets/backgrounds/" + ident + ".png"
            genpath = PROJECT / (relative + ".generation.json")
            gen = read(genpath)
            receipt = PROJECT / ("records/character/hero_demo.tool-result.json" if ident == "hero_demo" else "records/" + ident + ".tool-result.json")
            row.update(status="recorded-explicit-image-input-paths-confirmed", sourceGroup=relative,
                       generationEvidence=[evidence(genpath), evidence(receipt)], actualInputParameters=gen["submittedParameters"],
                       recordedReferenceIdentities=recorded_refs(gen), motherOutputShaMatches=gen["sha256"] == item["sha256"],
                       sourceOperation=gen.get("operation", "AI edit, unchanged copy"))
        elif ident.endswith(("_disabled", "_pressed")):
            genpath = PROJECT / ("assets/common/" + ident + ".png.generation.json")
            sheet = PROJECT / "source/button-states-sheet.png.generation.json"
            gen, parent = read(genpath), read(sheet)
            row.update(status="recorded-explicit-image-input-paths-confirmed", sourceGroup="source/button-states-sheet.png",
                       generationEvidence=[evidence(sheet), evidence(PROJECT / "records/button-states-tool-receipt.json")],
                       derivationEvidence=[evidence(genpath)], actualInputParameters=parent["submittedParameters"],
                       recordedReferenceIdentities=recorded_refs(parent), motherShaBoundInDerivation=any(x["sha256"] == parent["sha256"] for x in gen["derivedFrom"]),
                       sourceOperation="AI state-face crop/composite on approved normal art", ancestorLimit="Original normal-button skin calls still unresolved; do not claim every painted pixel was regenerated with references.")
        elif ident in monsters:
            a = monsters[ident]
            deriv = PROJECT / a["sourceRecordFiles"][0]
            data = read(deriv)
            ref = data["derivedFrom"][0]
            static = deriv
            while static.name != "static":
                static = static.parent
            genpath = static / ref["generationRecord"]
            gen = read(genpath)
            receipt = static / gen["evidence"]["receipts"][0]
            rec = read(receipt)
            row.update(status="recorded-conversation-image-call-with-identities", sourceGroup=str(genpath.relative_to(PROJECT)),
                       generationEvidence=[evidence(genpath), evidence(receipt)], derivationEvidence=[evidence(PROJECT / "records/monster-assets.json"), evidence(deriv)],
                       actualInputParameters=rec.get("submittedParameters"), recordedReferenceIdentities=recorded_refs(rec),
                       motherShaBoundInDerivation=ref["sha256"] == gen["sha256"] == rec["sha256"],
                       sourceOperation=a["operation"], rawMotherBytesPresentInThisProject=False,
                       conversationImageLimit="Original receipt identifies paths/roles and count, not byte hash of the JPEG transport; no byte identity is invented.")
        elif ident in reused:
            a = reused[ident]
            meta = a["provenance"].get("sourceMetadataEntry", {})
            relative = a["sourceRelative"]
            row.update(derivationEvidence=[evidence(PROJECT / "records/reused-assets.json")],
                       sourceOperation=a["provenance"]["operation"], approvedReusedSourceRelative=relative,
                       expectedReusedSourceSha=a["sourceSha256"], technicalReferenceKnown=True,
                       localReusedBytesMatch=a["sha256"] == item["sha256"])
            if "/team-ui-v2/" in relative:
                genpath = PROJECT / "records/reference-evidence/designs/team-ui-v2/source/generation.json"
                mapping = PROJECT / "records/reference-evidence/designs/team-ui-v2/unity-slices/manifest.json"
                gen, mappingdata = read(genpath), read(mapping)
                row.update(status="recorded-conversation-image-call-role-only", sourceGroup="designs/team-ui-v2/team-ui-v2.png",
                           generationEvidence=[evidence(genpath)], actualInputParameters={"num_last_images_to_include": 1, "source": "generation.json referenceUsage narrative, not a saved structured argument"},
                           recordedReferenceIdentities=[{"recordedRelativePath": gen["reference"], "role": "style", "recordedTransport": gen["referenceUsage"], "absoluteInputIdentityNotProven": True, "currentInputBytesChecked": False}],
                           motherOutputShaBoundToSliceManifest=gen["sha256"].lower() == mappingdata["sourceSha256"],
                           derivationEvidence=row["derivationEvidence"] + [evidence(mapping)],
                           inputEvidenceStrength="Contemporaneous generation record explicitly states passed latest conversation image; count known, original absolute identity and thumbnail hash not available.")
            elif "/attribute-panels/" in relative:
                row.update(status="approved-technical-reuse-native-call-unverified", sourceGroup=meta["source"],
                           sourceGroupCountLimit="Native artwork path is known, generation call evidence is absent in copied project snapshot.",
                           derivationEvidence=row["derivationEvidence"] + [evidence(PROJECT / "records/reference-evidence/designs/attribute-panels/v2-painted/unity-slices/manifest.json")])
            elif "/fidelity-20261016/" in relative:
                row.update(status="approved-technical-reuse-native-call-unverified", sourceGroup=meta["source"],
                           derivationEvidence=row["derivationEvidence"] + [evidence(PROJECT / "records/reference-evidence/designs/mail-ui-v1/fidelity-20261016/sprite-manifest.json")],
                           missingGenerationRecords=a["provenance"]["historicalGenerationRecords"])
            elif "/equipment-ui-20261008/" in relative:
                key = "equipment-icons.png" if ident.startswith("icon_") else "sprites/" + ident + ".png"
                row.update(status="approved-technical-reuse-native-call-unverified", sourceGroup="designs/equipment-ui-20261008/" + key)
                if ident.startswith("icon_"):
                    genpath = PROJECT / "records/reference-evidence/designs/equipment-ui-20261008/equipment-icons.png.generation.json"
                    gen = read(genpath)
                    row.update(status="reference-declared-transport-unverified", generationEvidence=[evidence(genpath)],
                               actualInputParameters=gen["submittedParameters"], recordedReferenceIdentities=recorded_refs(gen),
                               inputEvidenceStrength="References list names a style image, but submittedParameters has neither referenced_image_paths nor num_last_images_to_include. No saved call receipt supplies them.")
            else:
                row.update(status="approved-technical-reuse-native-call-unverified", sourceGroup=relative,
                           derivationEvidence=row["derivationEvidence"] + [evidence(PROJECT / "records/reference-evidence/designs/mail-ui-v1/unity-slices/input-manifest.json")],
                           inputEvidenceStrength="Input-manifest binds reused asset bytes but is an import manifest. mail-ui-v1 source generation describes three other output files; it does not prove this standalone asset was generated in one of those calls.")
        else:
            raise ValueError("Unclassified " + ident)
        if not row["currentBytesMatch"]:
            integrity.append("Current file mismatch: " + item["id"])
        rows.append(row)

    screens = []
    for original in runtime["screens"]:
        local = ART / original["file"]
        source = Path(original["sourceFile"]).resolve()
        layout = local.with_suffix(".layout.json")
        record = read(layout)
        recipes = record.get("operation", "")
        assets = record.get("assets", [])
        sourcebase = PROJECT / "original-monsters-v1" if "functional/" in original["file"] else PROJECT
        dependencies = []
        for a in assets:
            ref = a.get("asset")
            if not ref:
                continue
            path = (sourcebase / ref).resolve()
            if not path.is_relative_to(PROJECT):
                raise ValueError("Unexpected external layout asset: " + ref)
            dependencies.append({"recordedPath": ref, "resolvedActualAssetPath": str(path),
                                 "exists": path.is_file(), "currentSha256": digest(path) if path.is_file() else None,
                                 "renderMode": a.get("renderMode")})
        row = {"id": original["file"], "file": str(local), "expectedSha256": original["sha256"],
               "currentSha256": digest(local), "originalSourceFile": str(source),
               "frozenPixelBytesMatch": digest(local) == original["sha256"] == digest(source),
               "layoutEvidence": evidence(layout), "layoutShaBindsPicture": record.get("sha256") == original["sha256"],
               "operation": recipes, "notAnIndependentAIGeneration": "Static composition" in recipes,
               "actualImageGenerationInputArguments": None,
               "classification": "frozen-deterministic-ui-composition-not-a-separate-AI-call",
               "technicalImageReferences": dependencies,
               "inputHistoryLimit": "Reference attachment status belongs to each painted ingredient's generation; image and layout existence cannot prove all ingredient ancestors had image inputs.",
               "originalUiOverwritten": False}
        if not row["frozenPixelBytesMatch"] or not row["layoutShaBindsPicture"]:
            integrity.append("Frozen UI mismatch: " + original["file"])
        screens.append(row)
    counts = Counter(a["status"] for a in rows)
    groups = defaultdict(list)
    for a in rows:
        groups[a["sourceGroup"]].append(a["id"])
    groups = [{"sourceGroup": group, "formalIdCount": len(ids), "ids": ids,
               "status": sorted({a["status"] for a in rows if a["sourceGroup"] == group})} for group, ids in groups.items()]
    report = {"checkedAtUtc": datetime.now(timezone.utc).isoformat(), "readScope": str(PROJECT),
              "sourceLedger": evidence(ledger_path), "runtimeManifest": evidence(runtime_path),
              "original74Count": len(rows), "classificationCounts": counts, "sourceRootGroupsIncludingProcedural": len(groups),
              "documentedLatestMotherImageInputIds": 30, "exactAbsoluteInputParameterEvidenceIds": 9,
              "conversationInputReceiptWithRecordedIdentitiesIds": 13, "conversationInputRoleOnlyIds": 8,
              "proceduralIdsReclassified": 3, "stillUnverifiedNativeAICallIds": 41,
              "remainingSourceRoots": 18, "documentedMotherCallsOrGenerationStatements": 11,
              "sourceRootCountLimit": "32 grouped roots comprise29 picture-root groups plus3 procedural recipes. Only11 picture-root calls have attached-image evidence;18 unresolved roots are metadata roots, not a proven count of original AI calls.",
              "proposedCurrent242Counts": {"explicitParametersOrCallReceiptsDocumentedLatestMotherInput": 188,
                                           "conversationInputExplicitlyStatedButAbsoluteIdentityUnproven": 8,
                                           "nativeCallStillUnverified": 41, "proceduralNoAICall": 5},
              "combinedDocumentedInputIncludingNarrativeStatements": 196,
              "cannotClaimAllAncestorsOrOriginalInputBytesVerified": True, "assets": rows, "sourceGroups": groups,
              "frozenUiCount": len(screens), "all131AreDeterministicLayouts": all(a["notAnIndependentAIGeneration"] for a in screens),
              "frozenUi": screens, "integrityErrors": integrity, "oldLedgersChanged": False,
              "formalImagesChanged": False, "networkOrFDriveRead": False}
    (OUT / "audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    write_csv("assets-74.csv", rows)
    write_csv("ui-131.csv", screens)
    write_csv("source-groups.csv", groups)
    print(json.dumps({k: report[k] for k in ("original74Count", "classificationCounts", "sourceRootGroupsIncludingProcedural", "frozenUiCount", "all131AreDeterministicLayouts", "integrityErrors")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
