# NPS | Simulated-World Rules and Evidence Engine

**Independent research project · Open research preview · MIT**

NPS studies how observed facts, historical records and traditional Chinese calendrical and cosmological knowledge can be represented as explicit computational rules. Its central purpose is to use known information to reason about possible futures: identify regularities, calculate alternative developments, compare likely outcomes and assess risk within defined conditions.

The approach is comparable to chess. A player uses the current position, legal moves and possible responses to reason about future developments. Given defined initial conditions and validated rules, NPS's rule-based approach supports the calculation of possible future pathways and comparison of alternative outcomes. The released prototypes already demonstrate bounded rule-driven transitions, including calendrical boundary changes and simulated information-state changes. The diversity of world data makes some outcomes directly calculable and others dependent on incomplete observations or uncertain conditions; the evaluation method is matched to the nature of the question.

[Research program / 中文研究总览](docs/research-program.md) · [Validation history](docs/validation.md) · [Temporal evaluation design](docs/temporal-evaluation.md) · [Rule inference and validation framework](docs/rule-inference-validation.md)

## Featured research result: Evidence-Aware Rule Inference and Validation Framework

An earlier NPS research framework separates evidence, rule applicability, inference, conflict handling, state candidates and downstream use. The archived October 15, 2026 H003 rule-propagation regression matched 35/35 expected results: 4 successful outcomes, 25 correct refusals and 6 correctly detected conflicts. The corresponding integration-design review recorded 31/31 traceability items. These are separate from the three public-preview components below. The [limited public example](examples/rule_validation_demo.py) reproduces seven selected behaviors using synthetic conditions; its fresh verification matched 7/7. The [validation report](docs/rule-inference-validation.md) gives the historical evidence, commands, scope and limitations. The framework is intended to provide a common verification approach for NPS and other rule-driven research, while each domain retains its own applicability and acceptance criteria.

### Use the public rule-path validator (v0.1.0 preview)

No package installation or API key needed. Python 3.10+:

```sh
git clone https://github.com/LinGun-Research/Nps-simulated-world-engine.git
cd Nps-simulated-world-engine
python3 -B rule_validation.py examples/fixtures/path.json --expected examples/fixtures/path.expected.json
python3 -B -m unittest discover -s tests -v
```

The new [standalone validator](rule_validation.py) takes caller-defined JSON rule steps and produces an ordered candidate trace, stops on missing evidence or conflict, and optionally compares the result against a separately supplied expected JSON file. The included example triggers a candidate, preserves it when a source is absent, then stops on a missing condition. The last step is not evaluated; the final candidate is unset. This is a reproducible example of a bounded future path, not an authoritative state change or an empirical forecast.

[Usage and input contract](docs/rule-path-validator.md) · [Public validation workflow](.github/workflows/public-validation.yml) · [Version history](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

## Research and application areas

- **Prediction and simulation:** conditional forecasting, multidimensional scenario analysis, strategy comparison, risk identification, and branching future-timeline analysis.
- **Historical and environmental research:** calendrical computation and the organization and comparison of selected historical astronomical and star-system observations, seasonal and weather records, climate history, natural disasters, and changes in human and physical geography.
- **Creative worldbuilding:** games, scripted narratives, traditional storytelling, novels and simulations in which rules and initial conditions determine how alternative choices develop across multiple timelines.
- **Evidence-aware computation:** versioned sources, rule provenance, information lifecycle, reproducible calculations, and explicit transfer of results to named consumers.

These are the broader research functions and intended applications, including but not limited to the areas listed above. The public release provides a reproducible foundation for that work.

## Public research preview

| Component | What it implements | Historical validation |
|---|---|---|
| [Composition engine](engine/) | Agent A → Formula Kernel → Agent B: schema and version checking, synthetic provenance, deterministic normalization, SHA-256 trace and consumer gating | 9/9 tests |
| [Information lifecycle](system/) | Separate in-memory model of facts, revisions, observations, role-based access, controlled disclosure, invalidation and duplicate-request replay | 12/12 cases |
| [Calendrical arithmetic](calendrical/) | Gregorian JDN, legacy mean lunar longitude, mean-noon meridian, seven-heng rational arithmetic, sexagenary cycle, edition-specific Na Yin, supplied solar-term and clock-boundary rules | REV02: 14/14 normal; 14/14 optimized |

The three components are isolated research prototypes. The calendrical timestamp profile is UTC+08, 1900–2100; its legacy arithmetic and supplied reference fixtures are not a precision ephemeris or a reconstruction of historical calendars across dynasties.

### Evidence and reproducibility

The [35-case catalog](docs/case-catalog.csv) identifies published test methods and cases. The [reference inventory](docs/reference-inventory.json) indexes the already released fixture arrays, including 60 edition-comparison rows. The [source manifest](SOURCE_MANIFEST.json) records the provenance and SHA-256 identities of the initial source release.

The validation counts above come from documented historical executions. The first calendrical revision's 13/14 result in each mode is retained in the validation history; REV02 corrected the clock-input boundary. These historical results establish reproducible behavior within the tested rules and fixtures, including calendar boundary transitions, revision handling and rejection of invalid requests. Forecast accuracy for observational domains requires separate comparison against independent outcomes. The figures in the table are historical records; a separate fresh local replay and any public CI results are tracked in [Validation history](docs/validation.md).

## Try locally

Python 3.10+; standard library only. From the repository root:

```sh
(cd engine && python3 -B -m unittest discover -s . -p test_engine.py -v)
(cd system && python3 -IB 03_TEST_CASES/run_cases.py)
python3 -IBS calendrical/04_tests/test_d_calendar_candidate_rev02.py
python3 -IBSO calendrical/04_tests/test_d_calendar_candidate_rev02.py
```

The information-lifecycle runner adapts the original fixed path for this checkout; its case assertions are retained.

## Research qualification and maintenance

Computational correctness, source fidelity, empirical prediction performance and operational integration are assessed separately. Historical astronomy, weather, climate, natural disasters and geographic change are research material for observation records and evidence-based comparison. Broader forecasting performance is to be measured within its stated domain against independent outcomes and baselines. The [temporal evaluation design](docs/temporal-evaluation.md) explains the proposed controls.

The current prototypes use synthetic or supplied reference inputs. In-process seals and simulated audit hooks are demonstrations rather than adversarial security boundaries; production authorization, persistence, concurrency, enterprise authentication and external service integration are outside this preview's demonstrated scope.

Maintenance focuses on source provenance, reproducible examples, regression tests, counterexamples and measured evaluation. The full research archive, private source material and formal databases are maintained separately from this public release.

## License

[MIT](LICENSE) applies to the released software and original documentation to the extent of the maintainer's rights. Identified historical source editions and reference evidence retain their provenance and applicable third-party rights.
