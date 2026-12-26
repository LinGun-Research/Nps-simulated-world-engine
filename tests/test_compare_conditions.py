"""Public examples double as regression cases for downstream scenario authors."""
from copy import deepcopy
from pathlib import Path
import subprocess
import sys
import unittest

from examples.compare_conditions import compare_conditions
from rule_validation import evaluate_path, read_json

ROOT = Path(__file__).resolve().parents[1]
CROSSING = "examples/fixtures/crossing.json"


class ConditionComparisonTests(unittest.TestCase):
    def setUp(self):
        self.path = read_json(ROOT / CROSSING)

    def test_crossing_three_outcomes_and_immutable_input(self):
        before = deepcopy(self.path)
        rows = compare_conditions(self.path, "ferry-clearance")
        self.assertEqual(self.path, before)
        self.assertEqual(rows, [
            dict(condition="APPROVED", step_visited=True, outcome="COMPLETE",
                 visited=4, total=4, final_candidate_state="SUPPORTED"),
            dict(condition="MISSING", step_visited=True, outcome="BLOCKED",
                 visited=3, total=4, final_candidate_state=None),
            dict(condition="CONFLICT", step_visited=True, outcome="CONFLICT",
                 visited=3, total=4, final_candidate_state=None),
        ])
        result = evaluate_path(self.path)
        self.assertEqual(result["unvisited_step_ids"], ["enter-market"])
        self.assertEqual(result["trace"][1]["candidate_result"]["propagation_action"],
                         "PRESERVE_STATE")
        self.assertEqual(result["trace"][-1]["last_candidate_state"], "SUPPORTED")
        self.assertIsNone(result["final_candidate_state"])
        self.assertIs(result["state_written"], False)

    def test_early_stop_cannot_be_attributed_to_later_step(self):
        self.path["steps"][0]["relation"] = "CONFLICT"
        rows = compare_conditions(self.path, "ferry-clearance")
        self.assertEqual([(r["step_visited"], r["outcome"], r["visited"]) for r in rows],
                         [(False, "CONFLICT", 1)] * 3)

    def test_missing_evidence_blocks_even_a_conflicting_condition(self):
        self.path["steps"][2]["evidence_ref"] = None
        rows = compare_conditions(self.path, "ferry-clearance")
        self.assertEqual([(r["step_visited"], r["outcome"]) for r in rows],
                         [(True, "BLOCKED")] * 3)

    def test_unknown_step_and_invalid_original_condition_are_rejected(self):
        with self.assertRaises(ValueError):
            compare_conditions(self.path, "unknown-step")
        self.path["steps"][2]["condition"] = "TYPO"
        with self.assertRaises(ValueError):
            compare_conditions(self.path, "ferry-clearance")

    def test_comparison_accepts_a_different_path_and_step(self):
        path = read_json(ROOT / "examples/fixtures/path.json")
        path["steps"][0]["condition"] = "UNKNOWN"
        rows = compare_conditions(path, "observation-1")
        self.assertEqual([(r["outcome"], r["visited"]) for r in rows],
                         [("BLOCKED", 3), ("BLOCKED", 1), ("CONFLICT", 1)])

    def test_documented_module_invocation(self):
        result = subprocess.run(
            [sys.executable, "-B", "-m", "examples.compare_conditions",
             CROSSING, "ferry-clearance"],
            capture_output=True, text=True, timeout=10, cwd=ROOT,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([line.split() for line in result.stdout.splitlines()[1:]], [
            ["APPROVED", "yes", "COMPLETE", "4/4", "SUPPORTED"],
            ["MISSING", "yes", "BLOCKED", "3/4", "-"],
            ["CONFLICT", "yes", "CONFLICT", "3/4", "-"],
        ])


if __name__ == "__main__":
    unittest.main()
