"""Checks for the public calendar example and its failure signal."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from examples import calendar_boundary as example


class CalendarBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.run_cli = subprocess.run(
            [sys.executable, "-B", "-m", "examples.calendar_boundary"],
            cwd=example.ROOT, capture_output=True, text=True, timeout=10,
        )

    def test_cli_checks_both_sides_and_an_equivalent_utc_instant(self):
        self.assertEqual(self.run_cli.returncode, 0, self.run_cli.stderr)
        report = json.loads(self.run_cli.stdout)
        saved = json.loads((example.ROOT / "docs/replays/calendar-boundary.json").read_bytes())
        self.assertEqual(report, saved)
        self.assertEqual(report["policy"], "UTC8_JIE_00_DAY_23_RAT_SAME_DAY")
        vectors = json.loads(example.VECTORS.read_bytes())["wp05"]
        self.assertEqual(report["jie"], vectors["m01_jie"])
        self.assertEqual(vectors["m01_day_anchor"], ["2000-01-07", "甲子"])
        rows = report["cases"]
        self.assertEqual([(r["id"], r["input"], r["actual"]) for r in rows], [
            ("CAL-BEFORE", "2000-02-04T23:59:59+08:00", {"day": "壬辰"}),
            ("CAL-24", "2000-02-04T24:00:00+08:00", {"ValueError": example.CLOCK_ERROR}),
            ("CAL-NEXT", "2000-02-05T00:00:00+08:00", {"day": "癸巳"}),
            ("CAL-UTC", "2000-02-04T16:00:00+00:00", {"day": "癸巳"}),
        ])
        for row in rows:
            self.assertEqual(row["expected"], row["actual"])
            self.assertIs(row["match"], True)

    def test_reported_hashes_match_public_files_and_manifest(self):
        hashes = json.loads(self.run_cli.stdout)["sha256"]
        manifest = json.loads((example.ROOT / "SOURCE_MANIFEST.json").read_bytes())
        recorded = {row["file"]: row["staged_sha256"] for row in manifest}
        self.assertEqual(set(hashes), {
            "examples/calendar_boundary.py",
            "calendrical/02_candidate/d_calendar_candidate_rev02.py",
            "calendrical/03_reference/d_calendar_vectors.json",
        })
        for name, digest in hashes.items():
            self.assertEqual(digest, sha256((example.ROOT / name).read_bytes()).hexdigest())
            if name != "examples/calendar_boundary.py":
                self.assertEqual(digest, recorded[name])

    def test_silent_rollover_or_unrelated_rejection_fails(self):
        original = example.run_path(str(example.CANDIDATE))["pillars"]

        def substitute(instant, jie, *, policy):
            if "T24:" in instant:
                if wrong_error:
                    raise ValueError("missing jie table")
                instant = "2000-02-05T00:00:00+08:00"
            return original(instant, jie, policy=policy)

        for wrong_error in (False, True):
            output = StringIO()
            with self.subTest(wrong_error=wrong_error), redirect_stdout(output), \
                    patch.object(example, "run_path", return_value={"pillars": substitute}):
                self.assertEqual(example.main(), 1)
                rows = json.loads(output.getvalue())["cases"]
                self.assertEqual([r["id"] for r in rows if not r["match"]], ["CAL-24"])


if __name__ == "__main__":
    unittest.main()
