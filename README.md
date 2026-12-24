# NPS — Ancient-World Rules and Evidence Engine (research preview)

**Open research preview (MIT). Not production-ready.**

NPS is an independent experimental framework for transforming historically recorded observations, traditional Chinese calendrical and cosmological rules, and explicit relationships into reproducible computation. The founding research idea is that forecasting is a conditional inference from known observations and regularities, with clear applicability and later verification, not supernatural foresight or a claim to determine personal destiny.

The broader research functions include, but are not limited to, conditional forecasting, multi-dimensional scenario analysis, rule-based inference, strategy comparison, risk identification, historical comparison and evidence-aware information management. The underlying approach is analogous to chess: use the observed state, applicable rules, possible paths and changing evidence to anticipate likely developments and evaluate alternatives. NPS is designed to support forecasting and reasoning about possible futures in both real-world and constructed rule systems. Applications include, but are not limited to, games, scripted narratives and traditional storytelling, fiction worldbuilding, branching scenario and multiple-timeline simulations, experimental rule comparison, and organizing selected historical observations of astronomy, star systems, seasons, weather, climate, natural disasters, and the evolution of human and physical geography. Historical observations may support chronological comparison and research into changing environmental and human conditions, with source and coverage limits retained.

This public MIT preview provides three historically exercised computational components and their bounded validation evidence. Broader empirical capabilities are evaluated separately within their applicable domains. The full research archive, formal databases and private corpora remain separate.

[Research program / 中文研究总览](docs/research-program.md) · [Validation and evidence](docs/validation.md) · [Temporal evaluation design](docs/temporal-evaluation.md)

## Components

- `engine/`: a standard-library Python proof of an Agent A → Formula Kernel → Agent B pipeline: schema and version checks, synthetic source provenance, deterministic normalization, SHA-256 trace and fail-closed consumer gate for the tested inputs.
- `system/`: a separate synthetic information lifecycle simulator: versioned facts, role-based reads, bounded disclosure, invalidation, and in-memory duplicate-request handling. It is not integrated with the composition prototype.

- `calendrical/`: an isolated calendrical and traditional astronomy arithmetic candidate: Gregorian JDN, legacy mean lunar longitude (not a precision ephemeris), mean-noon meridian, exact traditional seven-heng model, sexagenary cycle, edition-specific Na Yin and explicit supplied solar-term and civil/solar-clock rules. Timestamp consumer scope is UTC+08 years 1900–2100, not historical calendar reconstruction across dynasties.

## Evidence and reproducibility

| Public prototype | Historical execution | Evidence scope |
|---|---|---|
| Composition | 9/9 tests | Synthetic schema, provenance, version checks, deterministic computation and consumer gating |
| Information lifecycle | 12/12 cases | Synthetic observations, revision, access/disclosure, invalidation and in-memory replay |
| Calendrical REV02 | 14/14 normal; 14/14 optimized | Arithmetic and supplied reference fixtures; first revision 13/14 in each mode retained |

The [35-case catalog](docs/case-catalog.csv) enumerates the published test methods and cases, and the [reference inventory](docs/reference-inventory.json) records the sizes of the already released fixture arrays (including 60 edition comparison rows). These are not 35 independent real-world observations, a forecast accuracy figure, or a new execution result. The [source manifest](SOURCE_MANIFEST.json) records source lineage for the initial preview. All reported execution counts are historical, not a fresh run of this documentation update.

## Try locally

Python 3.10+; standard library only. From the repository root:

```sh
(cd engine && python3 -B -m unittest discover -s . -p test_engine.py -v)
(cd system && python3 -IB 03_TEST_CASES/run_cases.py)
python3 -IBS calendrical/04_tests/test_d_calendar_candidate_rev02.py
python3 -IBSO calendrical/04_tests/test_d_calendar_candidate_rev02.py
```

Historical results are described in [docs/validation.md](docs/validation.md). The second runner changes only the original fixed machine path to the checkout-relative root; it retains its case assertions. This preview is not a claim that external users have validated it or that professional rules are scientifically validated.

## Validation scope

The in-process seal and simulated audit hook are demonstrations, not adversarial security boundaries. No production authorization, persistent transactions, concurrency, enterprise authentication or external service integration is established. The engineering and lifecycle fixtures are synthetic. Calendrical fixtures include legacy arithmetic, named transcription-derived tables, previously recorded term seconds and explicitly synthetic cross-year examples; they are not astronomical ground truth. Historical astronomy, star-system, weather, climate, natural-disaster, human-geography and physical-geography records are treated as observation and comparison material. The current evidence covers the three published components; empirical forecasting skill is a separate qualification measured against independent outcomes and appropriate baselines. See the integrity manifest for the exact source relationship.

## Maintenance

This is the owner-approved, narrowly scoped initial open release. The project aims to support reproducible examples, issue triage, regression tests and clear evidence boundaries. No third-party adoption or approved grant is claimed. Planned maintenance includes documented regression cases, source and edition provenance, counterexample preservation and bounded temporal evaluation. Unreleased research assets remain separate and are not needed to reproduce the public examples.

## License

[MIT](LICENSE) for the released software and original documentation, to the extent of the maintainer's rights. Identified historical source editions and reference evidence retain their provenance and any applicable third-party rights.
