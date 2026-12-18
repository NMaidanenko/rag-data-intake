"""Read-only comparison. Supply a full repository or an incoming-only folder."""
import argparse
import json
import os
import re
from collections import defaultdict
from pathlib import Path

from check_repository import CATEGORIES, read, require, sha256


def scan(root):
    def fail(exc):
        raise exc
    for directory, dirs, files in os.walk(root, onerror=fail):
        for name in dirs + files:
            path = Path(directory) / name
            require(not path.is_symlink() and path.resolve().is_relative_to(root),
                    f"Review linked path separately: {path}")
        for name in files:
            path = Path(directory) / name
            require(path.is_file(), f"Unsupported input {path}")
            yield path.relative_to(root).as_posix()


def plan(root, archive=None, incoming=False):
    root = root.resolve(strict=True)
    require(root.is_dir(), "Expected input directory")
    paths = sorted(scan(root))
    require(len(set(p.casefold() for p in paths)) == len(paths), "Case collision")
    present = set(paths)
    by_hash, by_path, by_name = (defaultdict(set) for _ in range(3))
    ids, legacy, prior = set(), [], {}
    guides, derived = set(), set()
    if archive:
        archive = archive.resolve(strict=True)
        require(not archive.is_relative_to(root) and not root.is_relative_to(archive),
                "Separate archive from input")
        gov = archive / "governance"
        prior = json.loads(read(gov / "source_manifest.json"))
        require(prior["sources"], "Empty baseline")
        audit_path = gov / "intake_audit.json"
        audits = {a["source_id"]: a for a in json.loads(read(audit_path))} if audit_path.exists() else {}
        key = prior.get("client_key") or prior.get("client") or prior.get("advertiser")
        require(key, "Identify baseline client first")
        guides.add(f"00_{key}_Repository_Index.md")
        guides.update(f"{cat}/00_{key}_{suffix}_Summary.md" for cat, suffix in CATEGORIES.items())
        derived.update(prior.get("derived_files", []))
        for s in prior["sources"]:
            sid = s["source_id"]
            require(sid not in ids and re.fullmatch(r"SRC-\d{3,}", sid), "Invalid baseline ID")
            ids.add(sid)
            a = audits.get(sid, {})
            require(a.get("decision", "include") in ("include", "extract"), "Baseline audit conflict")
            digest = s["sha256"].lower()
            require(re.fullmatch("[0-9a-f]{64}", digest), f"Invalid hash {sid}")
            by_hash[digest].add(sid)
            if a.get("sha256"):
                by_hash[a["sha256"].lower()].add(sid)
            rel = s.get("repository_path")
            if not rel or not a:
                legacy.append(sid)
            for path in ([a.get("original_path"), s.get("original_path")] if incoming else [rel]):
                if path:
                    by_path[path.replace("\\", "/").casefold()].add(sid)
                    by_name[Path(path).name.casefold()].add(sid)
            by_name[s["filename"].casefold()].add(sid)
    else:
        require(not incoming, "Incoming mode needs the previous archive")
        require(not any(p.endswith("_Repository_Index.md") or
                        Path(p).name in ("source_manifest.json", "intake_audit.json") or
                        re.match(r"00_.+_Summary\.md$", Path(p).name) for p in paths),
                "Existing collection detected. Locate or reconstruct its baseline first.")
    rows, seen, assigned = [], {}, set()
    # Prefer files at their established locations over incoming duplicate copies.
    for rel in sorted(paths, key=lambda p: (p.casefold() not in by_path, p)):
        if rel in guides | derived or Path(rel).name in (
                "source_manifest.json", "validation_report.md", "intake_audit.json"):
            rows.append(dict(path=rel, status="generated"))
            continue
        digest = sha256(root / rel)
        exact = by_path.get(rel.casefold(), set())
        same = by_hash.get(digest, set())
        names = by_name.get(Path(rel).name.casefold(), set())
        candidates = exact or same or names
        row = dict(path=rel, sha256=digest, candidates=sorted(candidates | same))
        if exact and not exact.intersection(same):
            status = "revision_candidate" if len(exact) == 1 and not same else "conflict"
        elif digest in seen:
            status = "duplicate"
            row["duplicate_of"] = seen[digest]
        elif same:
            match = exact.intersection(same) or same
            if len(match) != 1:
                status = "conflict"
            else:
                sid = next(iter(match))
                assigned.add(sid)
                row["source_id"] = sid
                status = "unchanged" if exact or incoming else "relocated"
        elif names:
            status = "revision_candidate" if len(names) == 1 else "conflict"
        else:
            status = "new"
        if status == "revision_candidate":
            assigned.update(candidates)
        if status != "conflict":
            seen.setdefault(digest, rel)
        row["status"] = status
        rows.append(row)
    missing = sorted(ids - assigned) if not incoming else []
    statuses = {r["status"] for r in rows}
    absent = sorted((guides | derived) - present) if not incoming else []
    if not archive:
        mode = "onboarding"
    elif statuses & {"revision_candidate", "conflict"}:
        mode = "revision_review"
    elif "new" in statuses:
        mode = "incremental_refresh"
    elif missing or absent or legacy or statuses & {"relocated", "duplicate"}:
        mode = "reconcile"
    else:
        mode = "no_source_changes"
    return dict(mode=mode, incoming_only=incoming, legacy_ids=legacy, missing_ids=missing,
                missing_generated=absent, files=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--incoming", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(plan(args.root, args.archive, args.incoming), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, f"Review required: {exc}\n")
