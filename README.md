# NPS — Ancient-World Rules and Evidence Engine (research preview)

**Open research preview (MIT). Not production-ready.**

NPS is an experimental framework for representing traditional Chinese cosmological and calendrical rules as explicit, reproducible computation. Intended applications include historically informed game worlds, fiction worldbuilding, experimental rule comparison and organizing historical observations of astronomy, star systems, seasonal and climate records. This preview extracts actual historically exercised code, not a complete engine or a scientific model of physical reality. It does not contain formal databases, private corpora or production credentials.

## Components

- `engine/`: a standard-library Python proof of an Agent A → Formula Kernel → Agent B pipeline: schema and version checks, synthetic source provenance, deterministic normalization, SHA-256 trace and fail-closed consumer gate for the tested inputs.
- `system/`: a separate synthetic information lifecycle simulator: versioned facts, role-based reads, bounded disclosure, invalidation, and in-memory duplicate-request handling. It is not integrated with the composition prototype.

- `calendrical/`: an isolated calendrical and traditional astronomy arithmetic candidate: Gregorian JDN, legacy mean lunar longitude (not a precision ephemeris), mean-noon meridian, exact traditional seven-heng model, sexagenary cycle, edition-specific Na Yin and explicit supplied solar-term and civil/solar-clock rules. Timestamp consumer scope is UTC+08 years 1900–2100, not historical calendar reconstruction across dynasties.

## Try locally

Python 3.10+; standard library only. From the repository root:

```sh
(cd engine && python3 -B -m unittest discover -s . -p test_engine.py -v)
(cd system && python3 -IB 03_TEST_CASES/run_cases.py)
python3 -IBS calendrical/04_tests/test_d_calendar_candidate_rev02.py
python3 -IBSO calendrical/04_tests/test_d_calendar_candidate_rev02.py
```

Historical results are described in [docs/validation.md](docs/validation.md). The second runner changes only the original fixed machine path to the checkout-relative root; it retains its case assertions. This preview is not a claim that external users have validated it or that professional rules are scientifically validated.

## Limitations

The in-process seal and simulated audit hook are demonstrations, not adversarial security boundaries. No production authorization, persistent transactions, concurrency, enterprise authentication or external service integration is established. The engineering and lifecycle fixtures are synthetic. Calendrical fixtures include legacy arithmetic, named transcription-derived tables, previously recorded term seconds and explicitly synthetic cross-year examples; they are not astronomical ground truth. Astronomy/star-system and climate observation-record collection is an intended research use, not a module demonstrated by this preview. No prediction capability is claimed. See the integrity manifest for the exact source relationship.

## Maintenance

This is the owner-approved, narrowly scoped initial open release. The project aims to support reproducible examples, issue triage, regression tests and clear evidence boundaries. No third-party adoption or approved grant is claimed.

## License

[MIT](LICENSE) for the released software and original documentation, to the extent of the maintainer's rights. Identified historical source editions and reference evidence retain their provenance and any applicable third-party rights.
