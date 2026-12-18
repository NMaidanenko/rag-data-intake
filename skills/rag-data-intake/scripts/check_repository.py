"""Read-only structural and byte-integrity checks for a curated client repository."""
import argparse
import hashlib
import json
import re
from pathlib import Path, PureWindowsPath

CATEGORIES = dict(zip(
    ("Marketing Plan", "Media Plan", "Buy Sheets", "Performance", "Strategy", "Creative"),
    ("Marketing", "Media", "Investment", "Performance", "Strategy", "Creative")))
TYPES = {"reported", "executed", "planned", "modeled", "experimentally_measured"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read(path):
    return path.read_text(encoding="utf-8-sig")


def check(root, archive):
    root, archive = root.resolve(strict=True), archive.resolve(strict=True)
    require(root != archive and root not in archive.parents and archive not in root.parents,
            "Keep the PlanCard and indexed repository separate")
    gov = archive / "governance"
    manifest = json.loads(read(gov / "source_manifest.json"))
    master = read(archive / "summary.md").replace(r"\|", "|")
    require(read(gov / "validation_report.md").strip(), "Empty validation report")
    key = manifest["client_key"]
    require(re.fullmatch(r"[\w .-]+", key) and manifest["client"].strip(), "Invalid client")
    expected = set()
    warnings = []

    def register(rel):
        parts = rel.split("/")
        require(not PureWindowsPath(rel).drive and "\\" not in rel and ":" not in rel
                and all(p not in ("", ".", "..") for p in parts), f"Unsafe path {rel}")
        require(rel.casefold() not in expected, f"Duplicate path {rel}")
        path = root / rel
        require(root in path.resolve(strict=True).parents and path.is_file(), f"Invalid file {rel}")
        expected.add(rel.casefold())
        return path

    index = read(register(f"00_{key}_Repository_Index.md"))
    docs = [index]
    for category, suffix in CATEGORIES.items():
        rel = f"{category}/00_{key}_{suffix}_Summary.md"
        require(rel in index, f"Missing guide path in index: {rel}")
        guide = read(register(rel))
        require(guide.strip() and category in guide, f"Empty or mislabeled guide {rel}")
        docs.append(guide)
    audit = json.loads(read(gov / "intake_audit.json"))
    approved = {}
    seen = set()
    for record in audit:
        sid = record["source_id"]
        decision = record["decision"]
        require(sid not in seen and record["reason"].strip() and record["original_path"],
                f"Missing rationale or duplicate audit ID {sid}")
        seen.add(sid)
        require(decision in ("include", "extract", "hold", "exclude"), f"Unknown decision {sid}")
        if decision in ("include", "extract"):
            require(re.fullmatch("[0-9a-fA-F]{64}", record["sha256"] or ""), f"Bad hash {sid}")
            approved[sid] = record
    ids, hashes = set(), {}
    require(manifest["sources"], "No sources")
    for s in manifest["sources"]:
        sid, rel = s["source_id"], s["repository_path"]
        require(re.fullmatch(r"SRC-\d{3,}", sid) and sid not in ids, f"Invalid or duplicate {sid}")
        require(sid in approved, f"Unapproved source {sid}")
        ids.add(sid)
        require(rel.split("/")[0] in CATEGORIES and Path(rel).name == s["filename"],
                f"Misplaced or renamed source {sid}")
        require(rel in index and sid in index and sid in master and s["filename"] in master,
                f"Missing register entry {sid}")
        digest = sha256(register(rel))
        require(digest == s["sha256"].lower(), f"Changed bytes {rel}")
        raw = approved[sid]["sha256"].lower()
        if approved[sid]["decision"] == "include":
            require(digest == raw, f"Original does not match intake {sid}")
        else:
            require(digest != raw, f"Unchanged raw input marked as extract {sid}")
        if digest in hashes:
            warnings.append(f"Identical content {sid} and {hashes[digest]}")
        hashes[digest] = sid
        if s["extraction_status"] != "processed":
            warnings.append(f"{sid} extraction {s['extraction_status']}")
    require(ids == set(approved), "Approved inputs missing from manifest")
    for rel in manifest.get("derived_files", []):
        require(rel.split("/")[0] in CATEGORIES and rel in index, f"Unmapped derivative {rel}")
        register(rel)
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        require(root in path.resolve().parents, f"Outside repository {rel}")
        require(not any(p.casefold() in {"governance", "plancard", "source_manifest.json",
                "validation_report.md", "intake_audit.json", "summary.md"} for p in rel.parts), f"Archive artifact {rel}")
        if path.is_file():
            require(rel.as_posix().casefold() in expected, f"Unlisted file {rel}")
    eid = r"\b[A-Z0-9_]+-E\d{3,}\b"
    anchors = re.findall(r"\[(" + eid + r")\s*\|\s*(\w+)\s*\|\s*(SRC-\d+),\s*([^\]\n]+)\]", master)
    known = {a[0] for a in anchors}
    require(anchors and len(anchors) == len(known), "Missing or repeated primary evidence IDs")
    for ref, kind, sid, loc in anchors:
        require(kind in TYPES and sid in ids and loc.strip(), f"Invalid evidence {ref}")
    combined = "\n".join([master] + docs)
    unknown = set(re.findall(eid, combined)) - known
    require(not unknown, f"Unknown evidence IDs {unknown}")
    unknown = set(re.findall(r"\bSRC-\d+\b", combined)) - ids
    require(not unknown, f"Unknown sources {unknown}")
    return dict(client=manifest["client"], sources=len(ids), guides=len(docs),
                evidence=len(known), warnings=warnings, status="review" if warnings else "pass")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    try:
        result = check(args.root, args.archive)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"FAIL: {exc}\n")
    print(json.dumps(result, indent=2))
    if result["warnings"]:
        parser.exit(2)
