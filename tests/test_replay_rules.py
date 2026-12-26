"""Check the public ledger against the original demo and controlled contrasts."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from examples import replay_rules as runner
from examples import rule_validation_demo as demo

ROOT = Path(__file__).resolve().parents[1]
DATA = runner.DEFAULT_CASES.read_bytes()


def cli(*args):
    return subprocess.run(
        [sys.executable, "-B", "-m", "examples.replay_rules", *args],
        cwd=ROOT, capture_output=True, text=True, timeout=15,
    )


class ReplayTests(unittest.TestCase):
    def test_seven_projections_match_the_published_inputs_and_expectations(self):
        cases = {r["id"]: r for r in runner.replay(DATA)["cases"]}
        self.assertEqual(len(demo.CASES), 7)
        self.assertEqual(runner.OUTPUTS, demo.LABELS)
        for i, (name, change, flag, expected) in enumerate(demo.CASES, 1):
            with self.subTest(behavior=name):
                record = cases[f"DEMO-{i:02d}"]
                self.assertEqual(record["inputs"], {**demo.DEFAULT, **change})
                self.assertIs(record["provenance_present"], flag)
                self.assertEqual(tuple(record["expected"].values()), expected)

    def test_conflict_priority_depends_on_provenance(self):
        matrix = {}
        for row in runner.replay(DATA)["cases"]:
            inputs = row["inputs"]
            if inputs["relation"] == "UNKNOWN":
                self.assertEqual(inputs, {**demo.DEFAULT, "relation": "UNKNOWN",
                                          "condition": inputs["condition"]})
                matrix[inputs["condition"], row["provenance_present"]] = (
                    row["actual"]["execution_status"])
        self.assertEqual(matrix, {("APPROVED", True): "BLOCKED", ("APPROVED", False): "BLOCKED",
                                  ("CONFLICT", True): "CONFLICT", ("CONFLICT", False): "BLOCKED"})

    def test_cli_reproduces_all_cases(self):
        result = cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        saved = json.loads((ROOT / "docs/replays/public-rules.json").read_bytes())
        self.assertEqual(report, saved)
        self.assertEqual((report["matched"], report["total"]), (10, 10))
        self.assertTrue(all(r["expected"] == r["actual"] for r in report["cases"]))

    def test_wrong_expected_action_exits_one(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "altered.csv"
            path.write_bytes(DATA.replace(b"APPLY_STATE", b"PRESERVE_STATE", 1))
            result = cli("--cases", str(path))
        self.assertEqual(result.returncode, 1, result.stderr)
        failed = [r["id"] for r in json.loads(result.stdout)["cases"] if not r["match"]]
        self.assertEqual(failed, ["DEMO-01"])

    def test_incomplete_or_ambiguous_ledgers_fail(self):
        for data in (DATA.replace(b"CTRL-01", b"CTRL-02"),
                     DATA.rsplit(b"\n", 2)[0],
                     DATA.replace(b",true,", b",yes,", 1),
                     DATA.replace(b",true,", b",", 1),
                     DATA.replace(b"case_id", b"case_name")):
            with self.assertRaises(ValueError):
                runner.replay(data)
