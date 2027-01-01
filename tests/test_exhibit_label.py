"""The display policy must inspect both steps of the public trace."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest

from examples.exhibit_label import FIXTURE, examples, preview_label
from rule_validation import evaluate_path, read_json


class ExhibitTests(unittest.TestCase):
    def setUp(self):
        self.doc = read_json(FIXTURE)

    def test_same_final_state_can_require_different_display_decisions(self):
        original = deepcopy(self.doc)
        ok = preview_label(self.doc)
        self.assertEqual(self.doc, original)
        self.doc["steps"][1]["source"] = "ABSENT"
        preserved = preview_label(self.doc)
        for row in (ok, preserved):
            self.assertEqual(row["outcome"], "COMPLETE")
            self.assertEqual(row["final_candidate"], "SUPPORTED")
        self.assertIs(ok["show_preview"], True)
        self.assertIs(preserved["show_preview"], False)
        self.assertEqual(preserved["unconfirmed_steps"], ["verify-credit"])
        self.assertEqual(evaluate_path(self.doc)["trace"][1]["candidate_result"]
                         ["propagation_action"], "PRESERVE_STATE")

    def test_confirmed_credit_cannot_replace_a_missing_item(self):
        self.doc["steps"][0]["source"] = "ABSENT"
        row = preview_label(self.doc)
        self.assertEqual(row["final_candidate"], "SUPPORTED")
        self.assertEqual(row["unconfirmed_steps"], ["record-item"])
        self.assertIs(row["show_preview"], False)

    def test_early_stop_is_distinct_from_an_unconfirmed_visited_step(self):
        self.doc["steps"][0]["condition"] = "CONFLICT"
        self.assertEqual(preview_label(self.doc), {
            "outcome": "CONFLICT", "final_candidate": None,
            "unconfirmed_steps": ["record-item"], "unvisited_steps": ["verify-credit"],
            "show_preview": False,
        })

    def test_no_credit_evidence_stops_the_path(self):
        self.doc["steps"][1]["evidence_ref"] = None
        result = preview_label(self.doc)
        self.assertEqual(result["outcome"], "BLOCKED")
        self.assertIsNone(result["final_candidate"])
        self.assertIs(result["show_preview"], False)

    def test_requires_the_named_steps_in_order(self):
        steps = self.doc["steps"]
        for invalid in (steps[:1], steps[::-1], [steps[0], dict(steps[1], id="other")]):
            with self.subTest(steps=invalid), self.assertRaises(ValueError):
                preview_label(dict(self.doc, steps=invalid))

    def test_documented_command(self):
        result = subprocess.run(
            [sys.executable, "-B", "-m", "examples.exhibit_label"],
            cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True,
            check=True, timeout=10,
        )
        rows = json.loads(result.stdout)
        self.assertEqual(rows, list(examples()))
        self.assertEqual([(r["case"], r["outcome"], r["show_preview"]) for r in rows], [
            ("both-confirmed", "COMPLETE", True),
            ("credit-absent", "COMPLETE", False),
            ("item-absent", "COMPLETE", False),
            ("credit-pending", "BLOCKED", False),
            ("item-disputed", "CONFLICT", False),
        ])
