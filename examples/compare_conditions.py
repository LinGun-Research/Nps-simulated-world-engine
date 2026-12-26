"""Compare three alternatives for one step of a public NPS rule path.

From the repository root, run
python3 -B -m examples.compare_conditions examples/fixtures/crossing.json ferry-clearance
"""
import argparse
from copy import deepcopy
import json
import sys

from rule_validation import evaluate_path, read_json


def compare_conditions(document, step_id):
    """Vary one condition, preserving every other input and the original path."""
    # Validate *before* varying anything. A change must not mask invalid input.
    original = evaluate_path(document)
    index = next((i for i, step in enumerate(document["steps"])
                  if step["id"] == step_id), None)
    if index is None:
        raise ValueError("step ID not found in path")

    rows = []
    for condition in ("APPROVED", "MISSING", "CONFLICT"):
        if document["steps"][index]["condition"] == condition:
            result = original
        else:
            variant = deepcopy(document)
            variant["steps"][index]["condition"] = condition
            result = evaluate_path(variant)
        # An earlier stop can make all three alternatives look alike.
        rows.append({
            "condition": condition,
            "step_visited": index < len(result["trace"]),
            "outcome": result["outcome"],
            "visited": len(result["trace"]),
            "total": len(document["steps"]),
            "final_candidate_state": result["final_candidate_state"],
        })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="path to a schema version 1 JSON file")
    parser.add_argument("step_id", help="exact ID of the step to vary")
    args = parser.parse_args()
    try:
        rows = compare_conditions(read_json(args.input), args.step_id)
    except (OSError, ValueError, RecursionError) as exc:
        print(json.dumps({"outcome": "INPUT_ERROR", "error": str(exc)}), file=sys.stderr)
        return 2

    print("condition  step_visited  outcome   steps  final_candidate")
    for row in rows:
        reached = "yes" if row["step_visited"] else "no"
        count = f'{row["visited"]}/{row["total"]}'
        print(f'{row["condition"]:<10} {reached:<13} {row["outcome"]:<9} '
              f'{count:<6} {row["final_candidate_state"] or "-"}')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
