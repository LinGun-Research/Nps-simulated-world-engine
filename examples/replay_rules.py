"""Compare a fixed set of public synthetic cases with the single-step evaluator."""
import argparse
import csv
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path

from examples import rule_validation_demo as demo

DEFAULT_CASES = Path(__file__).with_name("fixtures") / "public_rules.csv"
INPUTS = ("relation", "source", "target", "condition", "information")
OUTPUTS = ("result_state", "evaluation_result", "propagation_action", "execution_status")
HEADER = ("case_id", *INPUTS, "provenance_present", *OUTPUTS)
IDS = {f"DEMO-{i:02d}" for i in range(1, 8)} | {f"CTRL-{i:02d}" for i in range(1, 4)}


def replay(data):
    rows = csv.DictReader(StringIO(data.decode("utf-8"), newline=""), strict=True)
    if rows.fieldnames != list(HEADER):
        raise ValueError("unexpected CSV header")
    results, seen = [], set()
    for row in rows:
        if None in row or not all(row.values()):
            raise ValueError(f"missing or extra cells on line {rows.line_num}")
        case_id = row["case_id"]
        if case_id not in IDS or case_id in seen:
            raise ValueError(f"unknown or duplicate case ID on line {rows.line_num}")
        seen.add(case_id)
        if row["provenance_present"] not in ("true", "false"):
            raise ValueError(f"expected true or false in {case_id}")
        flag = row["provenance_present"] == "true"
        fields = {k: row[k] for k in INPUTS}
        expected = {k: row[k] for k in OUTPUTS}
        actual = dict(zip(OUTPUTS, demo.evaluate(fields, flag), strict=True))
        results.append({
            "id": case_id, "inputs": fields, "provenance_present": flag,
            "expected": expected, "actual": actual, "match": expected == actual,
        })
    if seen != IDS:
        raise ValueError("missing IDs: " + ", ".join(sorted(IDS - seen)))
    return {
        "scope": "PUBLIC_SYNTHETIC_RULES",
        "sha256": {
            "cases": sha256(data).hexdigest(),
            "evaluator": sha256(Path(demo.__file__).read_bytes()).hexdigest(),
            "runner": sha256(Path(__file__).read_bytes()).hexdigest(),
        },
        "matched": sum(r["match"] for r in results),
        "total": len(results),
        "cases": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=DEFAULT_CASES,
                        help="CSV with the same ten public IDs and column names")
    args = parser.parse_args()
    try:
        report = replay(args.cases.read_bytes())
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2))
    return 0 if report["matched"] == report["total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
