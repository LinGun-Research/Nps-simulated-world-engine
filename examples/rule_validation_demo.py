#!/usr/bin/env python3
"""Minimal synthetic rule-validation demonstration, not the frozen H003 engine.

Models the behavior of seven selected historical regression cases using generic
state labels. No proprietary rule bindings, external services, or writes.
"""
import argparse
import json

ALLOWED = {
    "relation": {"PRESENT", "ABSENT", "UNKNOWN", "CONFLICT"},
    "source": {"PRESENT", "ABSENT", "UNKNOWN", "CONFLICT"},
    "target": {"BASELINE", "SUPPORTED", "UNKNOWN", "CONFLICT"},
    "condition": {"APPROVED", "MISSING", "UNKNOWN", "CONFLICT"},
    "information": {"SUFFICIENT", "INSUFFICIENT", "UNKNOWN"},
}
BLOCKED = ("UNKNOWN", "UNKNOWN", "STOP_AND_RETURN_UNKNOWN", "BLOCKED")
CONFLICT = ("CONFLICT", "CONFLICT", "ESCALATE_CONFLICT", "CONFLICT")
TRIGGER = ("SUPPORTED", "TRIGGER", "APPLY_STATE", "SUCCESS")

def evaluate(fields, provenance_present=True):
    """Return a candidate decision, never commit state or verify real authority."""
    if (provenance_present is not True or set(fields) != set(ALLOWED)
            or any(type(fields[k]) is not str or fields[k] not in allowed
                   for k, allowed in ALLOWED.items())):
        return BLOCKED
    if "CONFLICT" in fields.values():
        return CONFLICT
    if ("UNKNOWN" in fields.values() or fields["condition"] == "MISSING"
            or fields["information"] == "INSUFFICIENT"):
        return BLOCKED
    if fields["source"] == "ABSENT" or fields["relation"] == "ABSENT":
        return fields["target"], "NON_TRIGGER", "PRESERVE_STATE", "SUCCESS"
    return TRIGGER

DEFAULT = dict(relation="PRESENT", source="PRESENT", target="BASELINE",
               condition="APPROVED", information="SUFFICIENT")

# Projections of selected archived H003 examples. Identifiers and rule content
# are intentionally omitted; expected four-field results are preserved.
CASES = (
    ("trigger", {}, True, ("SUPPORTED", "TRIGGER", "APPLY_STATE", "SUCCESS")),
    ("missing condition", {"condition": "MISSING"}, True,
     ("UNKNOWN", "UNKNOWN", "STOP_AND_RETURN_UNKNOWN", "BLOCKED")),
    ("relation conflict", {"relation": "CONFLICT"}, True,
     ("CONFLICT", "CONFLICT", "ESCALATE_CONFLICT", "CONFLICT")),
    ("absent source", {"source": "ABSENT", "target": "SUPPORTED"}, True,
     ("SUPPORTED", "NON_TRIGGER", "PRESERVE_STATE", "SUCCESS")),
    ("conflict before unknown", {"relation": "UNKNOWN", "condition": "CONFLICT"}, True,
     ("CONFLICT", "CONFLICT", "ESCALATE_CONFLICT", "CONFLICT")),
    ("invalid information", {"information": "INVALID"}, True,
     ("UNKNOWN", "UNKNOWN", "STOP_AND_RETURN_UNKNOWN", "BLOCKED")),
    ("missing provenance", {}, False,
     ("UNKNOWN", "UNKNOWN", "STOP_AND_RETURN_UNKNOWN", "BLOCKED")),
)
LABELS = ("result_state", "evaluation_result", "propagation_action", "execution_status")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field, value in DEFAULT.items():
        parser.add_argument("--" + field, default=value)
    parser.add_argument("--missing-provenance", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        outcomes = []
        for name, change, provenance, expected in CASES:
            actual = evaluate({**DEFAULT, **change}, provenance)
            outcomes.append(dict(case=name, expected=expected, actual=actual, passed=actual == expected))
        passed = sum(row["passed"] for row in outcomes)
        print(json.dumps(dict(scope="SYNTHETIC_DEMO", passed=passed,
                              total=len(outcomes), cases=outcomes), indent=2))
        return 0 if passed == len(outcomes) else 1
    inputs = {field: getattr(args, field) for field in DEFAULT}
    result = evaluate(inputs, not args.missing_provenance)
    print(json.dumps(dict(scope="SYNTHETIC_DEMO", inputs=inputs,
                          fixture_provenance_present=not args.missing_provenance,
                          candidate_result=dict(zip(LABELS, result)),
                          state_written=False), indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
