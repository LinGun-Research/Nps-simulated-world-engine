# Validation history

## Composition prototype
2026-10-23 historical local record: 9/9 unittest cases passed on Python 3.14.7, exit 0; success produced normalized text and one consumer call. Rejections covered missing source, malformed payload, version mismatch, empty text, direct consumer bypass, integrity mismatch and non-synthetic evidence. Repeatability was tested. The engine and test source hashes in this preview match the recorded hashes. The original README digest differs from the historical receipt; that README is deliberately not imported. The current preview README is new documentation.

## Information lifecycle prototype
Historical isolated record: 12/12 cases passed, exit 0, POC_PASS_WITH_SCOPE. The model, fixture and original test runner each match their delivery receipt SHA-256. Cases cover observation, unauthorized reads, bounded disclosure, typed execution requests, revocation, duplicate-request handling and invalidating old references. The portable runner is a derived version, not the original historical bytes. It is separate from real authorization or deployment.

## Calendrical candidate
Historical 2026-12-17 record, Python 3.14.7: first executed revision 13/14 in each normal and optimized mode; REV02 14/14 in each mode, exit 0, candidate/test/reference hashes match the recorded REV02 identifiers. Revision rejected 24:00:00 rather than silently advancing the date. These are bounded checks against arithmetic and independently supplied fixtures; not independently measured physical precision, true historical calendar reconstruction, or formal professional acceptance. The archived first failures are retained at source and not rewritten.

## Current checkout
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
