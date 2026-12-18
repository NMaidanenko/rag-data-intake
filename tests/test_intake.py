"""Fictional data only. Run from the repository root with python -B."""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/rag-data-intake/scripts"))
from check_repository import check, CATEGORIES, sha256


def put(path, body):
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(body, encoding="utf8")


def rejected(message):
    try:
        check(root, archive)
    except ValueError as exc:
        if message not in str(exc):
            raise
        print("Rejected", message)
    else:
        raise AssertionError(message)


with TemporaryDirectory() as tmp:
    root = Path(tmp) / "Acme"
    archive = Path(tmp) / "Private/PlanCard"
    gov = archive / "governance"
    rel = "Performance/Q3.csv"
    content = "cost,impressions\n500,50000\n"
    put(root / rel, content)
    src = dict(filename="Q3.csv", repository_path=rel, source_id="SRC-001",
               sha256=sha256(root / rel), extraction_status="processed")
    manifest = dict(client="Acme", client_key="Acme", sources=[src])
    put(gov / "source_manifest.json", json.dumps(manifest))
    put(gov / "validation_report.md", "One file checked")
    audit = gov / "intake_audit.json"
    item = dict(source_id="SRC-001", sha256=src["sha256"], original_path="Q3.csv",
                decision="include", reason="Verified totals")
    put(audit, json.dumps([item]))
    put(archive / "summary.md", "CPM $10 [AC-E001 | reported | SRC-001, rows 1-2]\nSRC-001 Q3.csv")
    idx = ["SRC-001 " + rel]
    for category, key in CATEGORIES.items():
        guide = f"{category}/00_Acme_{key}_Summary.md"
        idx.append(guide)
        put(root / guide, category + (" AC-E001" if key == "Performance" else " unavailable"))
    put(root / "00_Acme_Repository_Index.md", "\n".join(idx))
    assert check(root, archive)["status"] == "pass"
    for decision in ("hold", "exclude", "extract"):
        item["decision"] = decision
        put(audit, json.dumps([item]))
        rejected("Unchanged raw" if decision == "extract" else "Unapproved source")
    item["sha256"] = "0" * 64
    assert item["decision"] == "extract"
    put(audit, json.dumps([item]))
    assert check(root, archive)["status"] == "pass"
    put(root / rel, "changed")
    rejected("Changed bytes")
    put(root / rel, content)
    put(root / guide, "Creative AC-E099")
    rejected("Unknown evidence")
    put(root / guide, "Creative SRC-009")
    rejected("Unknown sources")
    put(root / guide, "Creative unavailable")
    put(root / "governance/notes.txt", "private")
    rejected("Archive artifact")
