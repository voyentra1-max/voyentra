import importlib.util
import unittest
import uuid
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "tools/validate_kanban_transition.py"

S = importlib.util.spec_from_file_location("transition_validator", P)
M = importlib.util.module_from_spec(S)
S.loader.exec_module(M)
SCHEMA = {
    "type": "object",
    "required": [
        "event_id",
        "schema_version",
        "occurred_at",
        "event_type",
        "record_type",
        "record_id",
        "field",
        "previous_value",
        "new_value",
        "reason",
        "actor",
        "evidence",
        "git_reference",
    ],
    "properties": {
        "event_id": {"type": "string", "format": "uuid"},
        "schema_version": {"const": "1.0"},
        "occurred_at": {"type": "string"},
        "event_type": {
            "enum": ["FIELD_UPDATED", "STATUS_CHANGED", "AUTHORITY_CHANGED", "CORRECTION_RECORDED"]
        },
        "record_type": {"enum": ["TASK", "MILESTONE"]},
        "record_id": {"type": "string"},
        "field": {"type": "string"},
        "previous_value": {},
        "new_value": {},
        "reason": {"type": "string"},
        "actor": {"type": "string"},
        "evidence": {"type": "array"},
        "git_reference": {"type": ["string", "null"]},
    },
    "additionalProperties": False,
}


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.snapshot = {
            "TASK": {"M3.BA.01": {"id": "M3.BA.01", "status": "NOT_STARTED", "title": "Baseline"}},
            "MILESTONE": {"M3": {"id": "M3", "status": "NOT_STARTED", "name": "Discovery"}},
        }

    def ev(self, typ, rid, field, old, new, kind="FIELD_UPDATED"):
        return {
            "event_id": str(uuid.uuid4()),
            "schema_version": "1.0",
            "occurred_at": "2026-12-05T00:00:00Z",
            "event_type": kind,
            "record_type": typ,
            "record_id": rid,
            "field": field,
            "previous_value": old,
            "new_value": new,
            "reason": "test",
            "actor": "test",
            "evidence": ["fixture"],
            "git_reference": None,
        }

    def replay(self, events):
        return M.replay_events(
            self.snapshot, [__import__("json").dumps(e) for e in events], SCHEMA
        )[0]

    def test_first_event_baseline_anchor(self):
        e = self.ev("TASK", "M3.BA.01", "status", "NOT_STARTED", "IN_PROGRESS", "STATUS_CHANGED")
        self.assertEqual(self.replay([e])["TASK"]["M3.BA.01"]["status"], "IN_PROGRESS")

    def test_repeated_changes_same_field(self):
        a = self.ev("TASK", "M3.BA.01", "status", "NOT_STARTED", "IN_PROGRESS", "STATUS_CHANGED")
        b = self.ev("TASK", "M3.BA.01", "status", "IN_PROGRESS", "COMPLETE", "STATUS_CHANGED")
        self.assertEqual(self.replay([a, b])["TASK"]["M3.BA.01"]["status"], "COMPLETE")

    def test_multiple_records(self):
        a = self.ev("TASK", "M3.BA.01", "title", "Baseline", "Updated")
        b = self.ev("MILESTONE", "M3", "name", "Discovery", "Business Discovery")
        r = self.replay([a, b])
        self.assertEqual(r["MILESTONE"]["M3"]["name"], "Business Discovery")

    def test_invalid_prior_rejected(self):
        e = self.ev("TASK", "M3.BA.01", "status", "IN_PROGRESS", "COMPLETE", "STATUS_CHANGED")
        with self.assertRaisesRegex(ValueError, "previous_value mismatch"):
            self.replay([e])

    def test_duplicate_event_rejected(self):
        e = self.ev("TASK", "M3.BA.01", "title", "Baseline", "Updated")
        with self.assertRaisesRegex(ValueError, "duplicate event UUID"):
            self.replay([e, e])

    def test_missing_record_rejected(self):
        e = self.ev("TASK", "M3.BA.99", "status", "NOT_STARTED", "COMPLETE", "STATUS_CHANGED")
        with self.assertRaisesRegex(ValueError, "unknown record"):
            self.replay([e])

    def test_noop_rejected(self):
        e = self.ev("TASK", "M3.BA.01", "status", "NOT_STARTED", "NOT_STARTED", "STATUS_CHANGED")
        with self.assertRaisesRegex(ValueError, "no-op"):
            self.replay([e])


if __name__ == "__main__":
    unittest.main()
