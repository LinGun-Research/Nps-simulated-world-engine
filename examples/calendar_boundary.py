"""Replay the public REV02 midnight boundary with fixed UTC+08 controls."""
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE = ROOT / "calendrical/02_candidate/d_calendar_candidate_rev02.py"
VECTORS = ROOT / "calendrical/03_reference/d_calendar_vectors.json"
POLICY = "UTC8_JIE_00_DAY_23_RAT_SAME_DAY"
CLOCK_ERROR = "expected ISO YYYY-MM-DDTHH:MM:SS with ordinary clock and explicit offset"

# See docs/calendar-boundary.md for the hand calculation from the 甲子 anchor.
CASES = (
    ("CAL-BEFORE", "2000-02-04T23:59:59+08:00", {"day": "壬辰"}),
    ("CAL-24", "2000-02-04T24:00:00+08:00", {"ValueError": CLOCK_ERROR}),
    ("CAL-NEXT", "2000-02-05T00:00:00+08:00", {"day": "癸巳"}),
    ("CAL-UTC", "2000-02-04T16:00:00+00:00", {"day": "癸巳"}),
)


def main():
    hashes = {
        path.relative_to(ROOT).as_posix(): sha256(path.read_bytes()).hexdigest()
        for path in (CANDIDATE, VECTORS, Path(__file__).resolve())
    }
    pillars = run_path(str(CANDIDATE))["pillars"]
    jie = json.loads(VECTORS.read_bytes())["wp05"]["m01_jie"]
    results = []
    for case_id, instant, expected in CASES:
        try:
            actual = {"day": pillars(instant, jie, policy=POLICY)[2]}
        except ValueError as exc:
            actual = {"ValueError": str(exc)}
        results.append({
            "id": case_id, "input": instant, "expected": expected,
            "actual": actual, "match": actual == expected,
        })

    print(json.dumps({
        "sha256": hashes, "policy": POLICY, "jie": jie, "cases": results,
    }, ensure_ascii=False, indent=2))
    return 0 if all(row["match"] for row in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
