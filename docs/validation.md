# Validation history

## Reproduce the public checks

[Commands in the README](../README.md#try-a-four-step-river-crossing) · [Workflow definition](../.github/workflows/public-validation.yml) · [Live results by commit](https://github.com/LinGun-Research/Nps-simulated-world-engine/actions/workflows/public-validation.yml)

### 2027-01-01 · v0.2.0 local validation

Local checks on macOS used Python 3.12.14 and 3.14.7. The same 39 tests under [tests/](../tests/) passed on both versions. This includes the preceding 31 tests, two CLI regression checks and six [exhibit checks](../tests/test_exhibit_label.py). The five scenarios in the exhibit example overlap with those six tests.

- On the parent [9712099c](https://github.com/LinGun-Research/Nps-simulated-world-engine/commit/9712099c940b7f5c33ce860fc77a787e9e64ab42), the new empty-path check reproduced the problem. A valid input with `--expected ""` returned 0 and `NOT_REQUESTED`. The corrected CLI returns 2 and `INPUT_ERROR`. Omitting the option still returns 0 for a valid input.
- In the [exhibit tutorial](exhibit-label.md), three scenarios reach the same final state. Only one has both required triggers. Both Python versions produced identical example output.
- Each version also passed the public demo (7), composition (9), information lifecycle (12) and calendar (14 in each mode). The rule and calendar replays matched their stored JSON byte for byte.

The example is an in-memory display decision using synthetic labels. No exhibit was published. These checks leave the historical case totals unchanged.

### 2026-12-26 · Public case replay and source checks

Local runs on macOS used Python 3.12.14 and 3.14.7 in a clean copy of the public files. Both versions reproduced the saved rule and calendar JSON byte for byte. The [workflow](../.github/workflows/public-validation.yml) also discovers the new tests under `tests/`. Use the Actions link above to check hosted results for the specific commit.

| Public check | Result on each local version | How to inspect |
| --- | --- | --- |
| Single-step rule comparisons | 10/10 matched, including six refusals and two conflicts | [Input CSV](../examples/fixtures/public_rules.csv) · [Output JSON](replays/public-rules.json) |
| REV02 midnight controls | 4/4 matched, including one expected clock error | [Manual calculation](calendar-boundary.md) · [Output JSON](replays/calendar-boundary.json) |
| Reference inventory | 13 groups mapped to 12 consuming test methods | [Trace one record](reference-sources.md) |
| Tests discovered under `tests/` | 31/31, including 5 rule replay, 3 midnight and 3 inventory tests added here | [Test files](../tests/) |
| Earlier checks | Demo 7/7, composition 9/9, lifecycle 12/12, calendar 14/14 per mode | [Commands](../README.md#run-the-other-public-checks) |

The new checks include deliberately changing an expected action in a temporary copy of the CSV. The runner identified only DEMO-01 and returned 1. Separate calendar tests detected both silent rollover and a rejection for the wrong reason. These negative controls exercise the comparison itself.

The figures overlap. Seven rows reuse the original demo, the calendar example shares REV02 inputs with the existing suite, and the discovery run checks both reports. The [public catalog](case-catalog.csv) still contains 35 cases. No private H003 cases ran.

### 2026-12-26 · Scenario comparison

Local verification used Python 3.14.7 on macOS and only the public checkout. The [six comparison tests](../tests/test_compare_conditions.py) and [14 validator tests](../tests/test_rule_validation.py) passed in one discovery run. The comparison tests check a changed condition, a prior stop, a missing evidence reference, invalid inputs, reuse with another path and the documented command.

| Check | Observed result |
| --- | --- |
| River crossing at `ferry-clearance` | APPROVED → COMPLETE, MISSING → BLOCKED, CONFLICT → CONFLICT |
| Original crossing trace | Stops at step 3, skips `enter-market`, leaves the final candidate unset |
| Separate `path.expected.json` comparison | MATCH with a BLOCKED outcome |
| Rule demonstration | 7/7 |
| Composition and information lifecycle | 9/9 and 12/12 |
| Calendrical REV02 | 14/14 in each mode on the same vectors |

All commands exited 0. This local record is separate from Actions. The [previous CI run](https://github.com/LinGun-Research/Nps-simulated-world-engine/actions/runs/51788418896) predates the new comparison tests. The existing workflow discovers new tests under `tests/` on pushes to main and pull requests targeting main.

The [35 entries in the public catalog](case-catalog.csv) are the 9 composition, 12 lifecycle and 14 calendar cases. The [35 historical H003 cases](rule-inference-validation.md) have separate inputs and a separate scope. Neither count measures adoption or forecast accuracy.

## Composition prototype
2026-10-23 historical local record: 9/9 unittest cases passed on Python 3.14.7, exit 0; success produced normalized text and one consumer call. Rejections covered missing source, malformed payload, version mismatch, empty text, direct consumer bypass, integrity mismatch and non-synthetic evidence. Repeatability was tested. The engine and test source hashes in this preview match the recorded hashes. The original README digest differs from the historical receipt; that README is deliberately not imported. The current preview README is new documentation.

## Information lifecycle prototype
Historical isolated record: 12/12 cases passed, exit 0, POC_PASS_WITH_SCOPE. The model, fixture and original test runner each match their delivery receipt SHA-256. Cases cover observation, unauthorized reads, bounded disclosure, typed execution requests, revocation, duplicate-request handling and invalidating old references. The portable runner is a derived version, not the original historical bytes. It is separate from real authorization or deployment.

## Calendrical candidate
Historical 2026-12-17 record, Python 3.14.7: first executed revision 13/14 in each normal and optimized mode; REV02 14/14 in each mode, exit 0, candidate/test/reference hashes match the recorded REV02 identifiers. Revision rejected 24:00:00 rather than silently advancing the date. These are bounded checks against arithmetic and independently supplied fixtures; not independently measured physical precision, true historical calendar reconstruction, or formal professional acceptance. The archived first failures are retained at source and not rewritten.

## 2026-12-25 · Earlier public checkout
The initial staging did not rerun the original tests. On 2026-12-25 the public checkout was replayed locally under Python 3.12.16, without executing the private archive:

| Public check | Local result |
| --- | --- |
| Composition engine | 9/9 |
| Information lifecycle | 12/12 |
| Calendrical arithmetic (normal) | 14/14 |
| Calendrical arithmetic (optimized) | 14/14 (same cases, different mode) |
| Seven-behavior rule-validation demo | 7/7 |
| New standalone rule-path validator API/CLI | 14/14 |
| Separate expected JSON comparison | MATCH |

All commands exited 0. The public workflow repeats these commands on Python 3.10 and 3.12; its actual results appear in GitHub Actions and are separate from the local results. Python 3.10 was not exercised during the above local replay. The seven-behavior demo and new path tests do not increase the historical H003 denominator. None of these results constitute production acceptance, physical forecast validation, or third-party adoption. The source originals and sealed receipts were not modified.
