import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from rule_validation import compare_expected, evaluate_path, read_json

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "examples" / "fixtures"


class PathTests(unittest.TestCase):
    def setUp(self):
        self.doc = read_json(FIX / "path.json")

    def test_full_fixture(self):
        self.assertEqual(evaluate_path(self.doc), read_json(FIX / "path.expected.json"))

    def test_complete_and_preserve(self):
        self.doc["steps"] = self.doc["steps"][:2]
        result = evaluate_path(self.doc)
        self.assertEqual(result["outcome"], "COMPLETE")
        self.assertEqual(result["final_candidate_state"], "SUPPORTED")
        self.assertEqual(result["unvisited_step_ids"], [])
        self.assertIs(result["state_written"], False)

    def test_conflict_precedes_unknown(self):
        self.doc["steps"][0].update(relation="UNKNOWN", condition="CONFLICT")
        result = evaluate_path(self.doc)
        self.assertEqual(result["outcome"], "CONFLICT")
        self.assertEqual(len(result["trace"]), 1)
        self.assertIsNone(result["final_candidate_state"])

    def test_missing_evidence(self):
        self.doc["steps"][0]["evidence_ref"] = None
        result = evaluate_path(self.doc)
        self.assertEqual(result["outcome"], "BLOCKED")
        self.assertIs(result["external_provenance_verified"], False)

    def test_duplicate_step_id(self):
        self.doc["steps"][3]["id"] = self.doc["steps"][0]["id"]
        with self.assertRaises(ValueError):
            evaluate_path(self.doc)

    def test_invalid_fields_even_after_block(self):
        self.doc["steps"][3]["source"] = "INVALID"
        with self.assertRaises(ValueError):
            evaluate_path(self.doc)

    def test_unknown_additional_field(self):
        self.doc["steps"][0]["target"] = "SUPPORTED"
        with self.assertRaises(ValueError):
            evaluate_path(self.doc)

    def test_wrong_version_type(self):
        self.doc["schema_version"] = True
        with self.assertRaises(ValueError):
            evaluate_path(self.doc)

    def test_empty_or_oversized_path(self):
        for steps in ([], self.doc["steps"] * 33):
            with self.subTest(size=len(steps)), self.assertRaises(ValueError):
                evaluate_path({**self.doc, "steps": steps})

    def test_comparison_type_strict(self):
        self.assertFalse(compare_expected({"a": True}, {"a": 1}))
        self.assertTrue(compare_expected({"a": 1, "b": 2}, {"b": 2, "a": 1}))

    def test_determinism_and_no_input_mutation(self):
        before = copy.deepcopy(self.doc)
        self.assertEqual(evaluate_path(self.doc), evaluate_path(self.doc))
        self.assertEqual(self.doc, before)

    def run_cli(self, *args):
        return subprocess.run([sys.executable, "-B", str(ROOT / "rule_validation.py"), *map(str, args)],
                              capture_output=True, text=True, check=False, timeout=10)

    def test_cli_no_expected_file(self):
        proc = self.run_cli(FIX / "path.json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(proc.stdout)["comparison"], "NOT_REQUESTED")

    def test_cli_rejects_empty_expected_path(self):
        proc = self.run_cli(FIX / "path.json", "--expected", "")
        self.assertEqual(proc.returncode, 2, proc.stderr)
        error = json.loads(proc.stdout)
        self.assertEqual(error["outcome"], "INPUT_ERROR")
        self.assertIn("--expected", error["error"])
        self.assertIs(error["state_written"], False)

    def test_cli_positive_match_even_for_expected_block(self):
        proc = self.run_cli(FIX / "path.json", "--expected", FIX / "path.expected.json")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(proc.stdout)["comparison"], "MATCH")

    def test_cli_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "expected.json"
            path.write_text("{}")
            proc = self.run_cli(FIX / "path.json", "--expected", path)
            self.assertEqual(proc.returncode, 1)
            self.assertEqual(json.loads(proc.stdout)["comparison"], "MISMATCH")

    def test_cli_rejects_invalid_json(self):
        for bad in ('{"schema_version": 1, "schema_version": 1}', '{"version": NaN}', '['):
            with self.subTest(bad=bad), tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "input.json"
                path.write_text(bad)
                proc = self.run_cli(path)
                self.assertEqual(proc.returncode, 2)
                self.assertEqual(json.loads(proc.stdout)["outcome"], "INPUT_ERROR")


if __name__ == "__main__":
    unittest.main()
