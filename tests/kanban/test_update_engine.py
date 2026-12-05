from __future__ import annotations

import base64
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import uuid
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


class UpdateEngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        for n in ("docs", "tools"):
            shutil.copytree(REPO / n, self.root / n)
        shutil.copy2(REPO / "pyproject.toml", self.root / "pyproject.toml")
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        subprocess.run(
            [
                "git",
                "-C",
                str(self.root),
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.invalid",
                "commit",
                "--allow-empty",
                "-qm",
                "test",
            ],
            check=True,
        )

    def tearDown(self):
        self.tmp.cleanup()

    def run_update(self, *args):
        return subprocess.run(
            [sys.executable, str(self.root / "tools/kanban_update.py"), "update", *args],
            cwd=self.root,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )

    def hashes(self):
        names = [
            "docs/kanban/tasks.json",
            "docs/kanban/milestones.json",
            "docs/kanban/history.jsonl",
            "docs/PROJECT_KANBAN.md",
        ]
        return {n: hashlib.sha256((self.root / n).read_bytes()).hexdigest() for n in names}

    def test_valid_update_and_render(self):
        before = self.hashes()
        r = self.run_update(
            "--record-type",
            "TASK",
            "--record-id",
            "M2.01",
            "--field",
            "notes",
            "--expected-value-json",
            "null",
            "--value-json",
            '"WP9.1 integration test"',
            "--reason",
            "Integration test",
            "--actor",
            "WP9 test",
            "--evidence-json",
            '["test:wp9.1"]',
        )
        self.assertEqual(r.returncode, 0, r.stdout)
        after = self.hashes()
        self.assertNotEqual(before["docs/kanban/tasks.json"], after["docs/kanban/tasks.json"])
        self.assertNotEqual(before["docs/kanban/history.jsonl"], after["docs/kanban/history.jsonl"])
        self.assertNotEqual(before["docs/PROJECT_KANBAN.md"], after["docs/PROJECT_KANBAN.md"])
        e = json.loads((self.root / "docs/kanban/history.jsonl").read_text().splitlines()[-1])
        self.assertEqual(e["record_id"], "M2.01")
        self.assertEqual(e["new_value"], "WP9.1 integration test")
        self.assertIn('"git_commit_created": false', r.stdout)

    def test_stale_expected_value_rejected_without_mutation(self):
        before = self.hashes()
        r = self.run_update(
            "--record-type",
            "TASK",
            "--record-id",
            "M2.01",
            "--field",
            "notes",
            "--expected-value-json",
            '"stale"',
            "--value-json",
            '"new"',
            "--reason",
            "test",
            "--actor",
            "test",
        )
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Optimistic concurrency conflict", r.stdout)
        self.assertEqual(before, self.hashes())

    def test_proposed_task_cannot_advance(self):
        before = self.hashes()
        r = self.run_update(
            "--record-type",
            "TASK",
            "--record-id",
            "M3.BA.01",
            "--field",
            "status",
            "--expected-value-json",
            '"NOT_STARTED"',
            "--value-json",
            '"IN_PROGRESS"',
            "--reason",
            "test",
            "--actor",
            "test",
        )
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Proposed records must remain NOT_STARTED", r.stdout)
        self.assertEqual(before, self.hashes())

    def test_completion_requires_all_criteria(self):
        before = self.hashes()
        r = self.run_update(
            "--record-type",
            "TASK",
            "--record-id",
            "M2.06",
            "--field",
            "status",
            "--expected-value-json",
            '"IN_PROGRESS"',
            "--value-json",
            '"COMPLETE"',
            "--reason",
            "test",
            "--actor",
            "test",
            "--evidence-json",
            '["test:incomplete"]',
            "--verified-criteria-json",
            "[]",
        )
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Completion requires", r.stdout)
        self.assertEqual(before, self.hashes())

    def _recovery_fixture(self, committed):
        spec = importlib.util.spec_from_file_location(
            "kanban_update_recovery", self.root / "tools/kanban_update.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        rels = (
            "docs/kanban/tasks.json",
            "docs/kanban/milestones.json",
            "docs/kanban/history.jsonl",
            "docs/PROJECT_KANBAN.md",
        )
        before = {r: (self.root / r).read_bytes() for r in rels}
        eid = str(uuid.uuid4())
        after = {r: (before[r] + b"\nWP9-AFTER") for r in rels}
        event = (json.dumps({"event_id": eid}) + "\n").encode()
        after["docs/kanban/history.jsonl"] = before["docs/kanban/history.jsonl"] + event
        files = {}
        for r in rels:
            files[r] = {
                "before": base64.b64encode(before[r]).decode(),
                "before_sha256": hashlib.sha256(before[r]).hexdigest(),
                "after": base64.b64encode(after[r]).decode(),
                "after_sha256": hashlib.sha256(after[r]).hexdigest(),
            }
        jr = self.root / ".git" / "voyentra-kanban-state" / "transactions" / eid
        jr.mkdir(parents=True)
        (jr / "transaction.json").write_text(json.dumps({"event_id": eid, "files": files}))
        # Simulate a crash after one pre-commit write, or after history commit.
        (self.root / rels[0]).write_bytes(after[rels[0]])
        if committed:
            (self.root / rels[2]).write_bytes(after[rels[2]])
        result = mod.recover(self.root)
        self.assertFalse(jr.exists())
        return before, after, result

    def test_interrupted_precommit_transaction_rolls_back(self):
        before, after, result = self._recovery_fixture(False)
        self.assertTrue(result[0].startswith("ROLLED_BACK:"))
        self.assertEqual(
            (self.root / "docs/kanban/tasks.json").read_bytes(), before["docs/kanban/tasks.json"]
        )
        self.assertEqual(
            (self.root / "docs/kanban/history.jsonl").read_bytes(),
            before["docs/kanban/history.jsonl"],
        )

    def test_interrupted_postcommit_transaction_rolls_forward(self):
        before, after, result = self._recovery_fixture(True)
        self.assertTrue(result[0].startswith("ROLLED_FORWARD:"))
        self.assertEqual(
            (self.root / "docs/kanban/tasks.json").read_bytes(), after["docs/kanban/tasks.json"]
        )
        self.assertEqual(
            (self.root / "docs/kanban/history.jsonl").read_bytes(),
            after["docs/kanban/history.jsonl"],
        )


if __name__ == "__main__":
    unittest.main()
