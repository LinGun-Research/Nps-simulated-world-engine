# Standalone rule-path validator

This small standard-library tool exposes the released evidence-aware rule behavior through a JSON interface. It is a reusable open research preview, not a replacement for the full NPS engine or an implementation of all six architectural layers.

## Run a complete example

From the checkout root:

```sh
python3 -B rule_validation.py examples/fixtures/path.json --expected examples/fixtures/path.expected.json
```

Input: a starting candidate state and an ordered list of four proposed rule steps. The fixture uses generic synthetic evidence labels. The first step triggers SUPPORTED, the second preserves that candidate because the source is absent, and the third stops because a condition is missing. The fourth is not visited.

Output: JSON containing a trace of inputs and candidate results, the outcome BLOCKED, an unset final candidate, a list of unvisited steps, and comparison MATCH. MATCH means only that the actual output exactly matches the supplied expected JSON. It does not mean the blocked path was authorized, nor that the expectation is independent or the evidence valid in the external world.

## Input contract

The input is a UTF-8 JSON object with exactly these keys:

- `schema_version`: integer 1 (not a boolean).
- `initial_state`: BASELINE or SUPPORTED.
- `steps`: 1–128 ordered step objects. Each has these six keys:

| Field | Allowed values |
| --- | --- |
| id | Nonblank unique string, up to 256 characters |
| evidence_ref | Nonblank caller-supplied label, up to 256 characters, or null |
| relation | PRESENT, ABSENT, UNKNOWN, CONFLICT |
| source | PRESENT, ABSENT, UNKNOWN, CONFLICT |
| condition | APPROVED, MISSING, UNKNOWN, CONFLICT |
| information | SUFFICIENT, INSUFFICIENT, UNKNOWN |

Files are limited to 256 KiB. Malformed JSON, duplicate keys, invalid field values, duplicated IDs or an invalid schema are rejected before evaluation. A null evidence reference is a valid input expressing missing evidence; it stops the path. Evidence labels are not authenticated and must not be treated as proof of authority or source fidelity.

Valid steps are evaluated in order. A non-conflicting, sufficient and approved step with a present source and relation yields a SUPPORTED candidate; an absent source or relation preserves the previous candidate. Missing or unknown evidence/conditions stop with BLOCKED; an explicit conflict takes priority over an unknown status when the evidence reference exists. Evaluation stops at the first non-success, with no final candidate. All earlier states remain trace-only candidates. The result never writes durable state.

## Use from Python

```python
from rule_validation import evaluate_path, read_json, compare_expected

actual = evaluate_path(read_json("examples/fixtures/path.json"))
expected = read_json("examples/fixtures/path.expected.json")
assert compare_expected(actual, expected)
assert actual["outcome"] == "BLOCKED"
assert actual["state_written"] is False
```

CLI exit codes: 0 indicates an evaluation was produced (and if requested, comparison matched), 1 indicates an expectation mismatch, and 2 indicates invalid input. Inspect `evaluation.outcome` before any downstream use. A successful comparison can describe a refusal or conflict, not an executable decision.

## Verification and limitation

The same minimal underlying evaluator is used by the previously published seven-behavior demo. The path interface adds ordered evaluation, schema checks, a candidate trace and separate expectation comparison. Its public tests cover successful progression, preservation, refusal, conflict ordering, malformed data, mismatch, deterministic output and input immutability. See [validation history](validation.md) and [Actions](https://github.com/LinGun-Research/Nps-simulated-world-engine/actions). There are no dependencies, network calls, official rule-source lookups, storage writes, or production bindings in this evaluator. Forecasting accuracy and comparison with actual future outcomes must be evaluated separately for each observational domain.
