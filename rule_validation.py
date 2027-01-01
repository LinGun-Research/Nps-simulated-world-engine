#!/usr/bin/env python3
"""Evaluate bounded, caller-supplied rule paths without committing world state."""
import argparse
import json
from pathlib import Path
from examples.rule_validation_demo import ALLOWED, LABELS, evaluate

MAX_STEPS = 128
MAX_BYTES = 256 * 1024
STEP_FIELDS = {"id", "evidence_ref", "relation", "source", "condition", "information"}


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError("non-finite JSON value: " + value)


def read_json(path):
    with Path(path).open("rb") as handle:
        data = handle.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("JSON file exceeds size limit")
    return json.loads(data.decode("utf-8"), object_pairs_hook=_unique_object,
                      parse_constant=_reject_constant)


def _label(value):
    return type(value) is str and 0 < len(value) <= 256 and bool(value.strip())


def evaluate_path(document):
    """Return candidate-only results. Evidence references are unverified labels."""
    if (type(document) is not dict or set(document) !=
            {"schema_version", "initial_state", "steps"}):
        raise ValueError("expected schema_version, initial_state and steps")
    if type(document["schema_version"]) is not int or document["schema_version"] != 1:
        raise ValueError("unsupported schema_version")
    initial = document["initial_state"]
    if type(initial) is not str or initial not in {"BASELINE", "SUPPORTED"}:
        raise ValueError("initial_state must be BASELINE or SUPPORTED")
    steps = document["steps"]
    if type(steps) is not list or not 1 <= len(steps) <= MAX_STEPS:
        raise ValueError("steps must contain 1 to 128 entries")
    seen = set()
    # Validate the entire document before producing any partial trace.
    for step in steps:
        if type(step) is not dict or set(step) != STEP_FIELDS:
            raise ValueError("unexpected or missing step fields")
        ident, ref = step["id"], step["evidence_ref"]
        if not _label(ident) or ident in seen:
            raise ValueError("step IDs must be nonempty and unique")
        seen.add(ident)
        if ref is not None and not _label(ref):
            raise ValueError("evidence_ref must be a nonempty label or null")
        for field in ("relation", "source", "condition", "information"):
            if type(step[field]) is not str or step[field] not in ALLOWED[field]:
                raise ValueError("invalid " + field + " in " + ident)

    trace, state, outcome = [], initial, "COMPLETE"
    for step in steps:
        fields = {field: step[field] for field in ("relation", "source", "condition", "information")}
        previous = state
        fields["target"] = previous
        values = evaluate(fields, provenance_present=step["evidence_ref"] is not None)
        result = dict(zip(LABELS, values))
        status = result["execution_status"]
        if status == "SUCCESS":
            state = result["result_state"]
        else:
            outcome = status
        trace.append({"id": step["id"], "evidence_ref": step["evidence_ref"],
                      "inputs": fields, "candidate_result": result,
                      "last_candidate_state": state})
        if status != "SUCCESS":
            break
    return {"schema_version": 1, "scope": "LOCAL_CANDIDATE_ONLY",
            "initial_state": initial, "outcome": outcome,
            "trace": trace, "unvisited_step_ids": [s["id"] for s in steps[len(trace):]],
            "final_candidate_state": state if outcome == "COMPLETE" else None,
            "state_written": False, "external_provenance_verified": False}


def compare_expected(actual, expected):
    """Exact typed JSON comparison, not an assertion of independent authority."""
    canonical = lambda value: json.dumps(value, sort_keys=True, allow_nan=False)
    return canonical(actual) == canonical(expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON path definition")
    parser.add_argument("--expected", help="separate expected-result JSON file")
    args = parser.parse_args()
    try:
        result = evaluate_path(read_json(args.input))
        output = {"evaluation": result, "comparison": "NOT_REQUESTED"}
        if args.expected is not None:
            if args.expected == "":
                raise ValueError("--expected requires a non-empty file path")
            output["comparison"] = ("MATCH" if compare_expected(result, read_json(args.expected))
                                    else "MISMATCH")
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        print(json.dumps({"outcome": "INPUT_ERROR", "error": str(exc),
                          "state_written": False, "external_provenance_verified": False}))
        return 2
    print(json.dumps(output, indent=2))
    return 1 if output["comparison"] == "MISMATCH" else 0


if __name__ == "__main__":
    raise SystemExit(main())
