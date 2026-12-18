"""Exercise routing with synthetic inputs and no external dependencies."""
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/rag-data-intake/scripts"))
from plan_refresh import plan, sha256, CATEGORIES


class Refresh(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "Client"
        self.gov = Path(tmp.name) / "PlanCard/governance"
        self.gov.mkdir(parents=True)
        self.doc = self.root / "Performance/data.csv"
        self.doc.parent.mkdir(parents=True)
        self.doc.write_text("sales\n5\n")
        self.item = dict(source_id="SRC-001", filename="data.csv", sha256=sha256(self.doc),
                         repository_path="Performance/data.csv", original_path="data.csv")
        self.save()
        (self.gov / "intake_audit.json").write_text(json.dumps([dict(self.item, decision="include")]))
        self.assertEqual(plan(self.root)["mode"], "onboarding")
        (self.root / "00_Test_Repository_Index.md").touch()
        for folder, suffix in CATEGORIES.items():
            (self.root / folder).mkdir(exist_ok=True)
            (self.root / folder / f"00_Test_{suffix}_Summary.md").touch()

    def save(self):
        (self.gov / "source_manifest.json").write_text(json.dumps(dict(
            client="Test", sources=[self.item])))

    def scan(self):
        return plan(self.root, self.gov.parent)

    def test_idempotent_and_new(self):
        self.assertEqual(self.scan()["mode"], "no_source_changes")
        (self.root / "April.csv").write_text("sales\n6\n")
        self.assertEqual(self.scan()["mode"], "incremental_refresh")

    def test_mixed(self):
        self.doc.write_text("sales\n7\n")
        (self.root / "May.csv").write_text("sales\n8\n")
        result = self.scan()
        self.assertEqual(result["mode"], "revision_review")
        self.assertIn("new", {x["status"] for x in result["files"]})

    def test_duplicate_and_relocation(self):
        (self.root / "other.csv").write_bytes(self.doc.read_bytes())
        self.assertIn("duplicate", {x["status"] for x in self.scan()["files"]})
        self.doc.unlink()
        self.assertFalse(self.scan()["missing_ids"])
        self.assertIn("relocated", {x["status"] for x in self.scan()["files"]})

    def test_partial(self):
        self.doc.unlink()
        self.assertEqual(self.scan()["missing_ids"], ["SRC-001"])
        self.assertFalse(plan(self.root, self.gov.parent, incoming=True)["missing_ids"])

    def test_legacy(self):
        del self.item["repository_path"]
        self.save()
        self.assertEqual(self.scan()["legacy_ids"], ["SRC-001"])
        self.assertEqual(self.scan()["mode"], "reconcile")
        with self.assertRaises(ValueError):
            plan(self.root)


if __name__ == "__main__":
    unittest.main()
