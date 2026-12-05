import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from tools.check_research import validate


class Records(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.file("README.md", "fixture")
        self.file("result.txt", "synthetic result")
        self.hash = hashlib.sha256(b"synthetic result").hexdigest()
        self.state = {"schema_version": 1, "revision": 1, "repository": "example/other-field",
                      "phase": "exploration", "next_action": "review", "active_task": {"read": ["README.md"]},
                      "workflow": {k: "README.md" for k in ("startup", "selection", "skills", "literature", "data", "paper")},
                      "accepted_new_scientific_claims": []}
        self.write("research_context/STATE.json", self.state)
        self.write("literature/INDEX.json", {"schema_version": 1, "records": [], "searches": []})
        self.index("data/INDEX.json", [])
        self.index("experiments/INDEX.json", [])
        self.index("paper/CLAIMS.json", [])

    def file(self, path, content):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")

    def write(self, path, content):
        self.file(path, json.dumps(content))

    def index(self, path, rows):
        self.write(path, {"schema_version": 1, "records": rows})

    def claim(self, **updates):
        return dict({"id": "C001", "statement": "synthetic fixture",
                     "status": "supported", "experiment_ids": [], "literature_ids": [],
                     "note": "fixture only", "source_note": {"path": "result.txt", "sha256": self.hash}},
                    **updates)

    def test_empty_new_project(self):
        self.assertEqual(validate(self.root)["claims"], 0)

    def test_source_note_claim(self):
        self.index("paper/CLAIMS.json", [self.claim()])
        self.state["accepted_new_scientific_claims"] = ["C001"]
        self.write("research_context/STATE.json", self.state)
        self.assertEqual(validate(self.root)["claims"], 1)

    def test_reviewed_run_chain(self):
        self.index("data/INDEX.json", [{"id": "D001", "kind": "synthetic", "source": "fixture",
                   "license": "fixture", "status": "verified", "limitations": "fixture only",
                   "files": [{"path": "result.txt", "sha256": self.hash}]}])
        self.index("experiments/INDEX.json", [{"id": "R001", "status": "reviewed", "note": "fixture",
                   "data_ids": ["D001"], "source_commit": "a" * 40, "config_path": "README.md",
                   "environment": "fixture", "seeds": [], "review": "fixture only",
                   "outputs": [{"path": "result.txt", "sha256": self.hash}]}])
        c = self.claim(experiment_ids=["R001"])
        del c["source_note"]
        self.index("paper/CLAIMS.json", [c])
        self.assertEqual(validate(self.root)["experiments"], 1)

    def test_hash_mismatch(self):
        self.index("paper/CLAIMS.json", [self.claim()])
        self.file("result.txt", "changed")
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            validate(self.root)

    def test_duplicate_id(self):
        self.index("paper/CLAIMS.json", [self.claim(), self.claim()])
        with self.assertRaisesRegex(ValueError, "duplicate ID"):
            validate(self.root)

    def test_dangling_run(self):
        self.index("paper/CLAIMS.json", [self.claim(experiment_ids=["R999"])])
        with self.assertRaisesRegex(ValueError, "unresolved experiment_ids"):
            validate(self.root)

    def test_unreviewed_run(self):
        self.index("experiments/INDEX.json", [{"id": "R001", "status": "proposed", "note": "fixture"}])
        self.index("paper/CLAIMS.json", [self.claim(experiment_ids=["R001"])])
        with self.assertRaisesRegex(ValueError, "unsupported claim"):
            validate(self.root)

    def test_missing_path(self):
        self.state["active_task"]["read"] = ["absent.md"]
        self.write("research_context/STATE.json", self.state)
        with self.assertRaisesRegex(ValueError, "missing or unsafe"):
            validate(self.root)

    def test_unreviewed_state_claim(self):
        self.index("paper/CLAIMS.json", [self.claim(status="proposed")])
        self.state["accepted_new_scientific_claims"] = ["C001"]
        self.write("research_context/STATE.json", self.state)
        with self.assertRaisesRegex(ValueError, "invalid accepted claim"):
            validate(self.root)


if __name__ == "__main__":
    unittest.main()
