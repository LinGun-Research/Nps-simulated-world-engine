# NPS | Simulated-World Rules and Evidence Engine

[![Public validation](https://github.com/LinGun-Research/Nps-simulated-world-engine/actions/workflows/public-validation.yml/badge.svg?branch=main)](https://github.com/LinGun-Research/Nps-simulated-world-engine/actions/workflows/public-validation.yml)
[MIT](LICENSE) · Python 3.10+ · Standard library · [中文实操](docs/exhibit-label.md) · [Roadmap · 路线图](docs/roadmap.md) · [中文研究总览](docs/research-program.md#中文研究总览)

**Which futures are still possible when one condition changes?** NPS studies conditional prediction and simulation. The public preview lets you run an ordered set of rules, see which evidence label each step received and identify exactly where a path stopped.

Use the [Python API or JSON command line](docs/rule-path-validator.md) to test a game quest, compare branches in a story or check a research workflow before passing a result downstream. Every valid path returns a trace, including paths that stop early. The caller decides what to do with the candidate state.

**Current evidence.** Four public components have runnable engineering tests. The six-layer architecture is a research design. Performance on real-world forecasts remains unmeasured.

[Capability map · 能力与证据](docs/evidence-map.md) · [Rule cases · 规则案例](docs/public-rule-cases.md) · [Calendar replay · 历算复核](docs/calendar-boundary.md) · [Research plan · 研究计划](docs/temporal-evaluation.md#3-first-planned-study)

## Try a four-step river crossing

A caravan has a route to a market. There is no detour report. Can it reach the market step if ferry clearance is missing or disputed?

From a full checkout, run the [comparison example](examples/compare_conditions.py). It varies only the `condition` on the third step of [crossing.json](examples/fixtures/crossing.json). No installation, API key or private data is required.

```sh
git clone https://github.com/LinGun-Research/Nps-simulated-world-engine.git
cd Nps-simulated-world-engine
python3 -B -m examples.compare_conditions examples/fixtures/crossing.json ferry-clearance
```

| Ferry clearance | Outcome | Steps visited | Final candidate |
| --- | --- | --- | --- |
| `APPROVED` | `COMPLETE` | 4/4 | `SUPPORTED` |
| `MISSING` | `BLOCKED` | 3/4 | unset |
| `CONFLICT` | `CONFLICT` | 3/4 | unset |

The second step preserves the route because the detour source is absent. A missing **required condition** at the ferry stops evaluation. The earlier supported route stays visible in the trace, but neither stopped path produces a final candidate. If an earlier step stops the path, `step_visited=no` tells you that changing ferry clearance could not affect that run.

### Inspect a trace or check for a regression

```sh
python3 -B rule_validation.py examples/fixtures/crossing.json
python3 -B rule_validation.py examples/fixtures/path.json --expected examples/fixtures/path.expected.json
python3 -B -m unittest discover -s tests -v
```

The second command deliberately checks a refusal. It returns `comparison=MATCH` and `evaluation.outcome=BLOCKED`. A CI job can pass because the evaluator stopped exactly where expected. A downstream caller should check the outcome and final candidate separately. Evidence references are labels supplied by the caller. The evaluator never writes world state.

[Input contract and integration example](docs/rule-path-validator.md) · [Regression tests](tests/) · [Contributing](CONTRIBUTING.md)

## When two completed paths mean different things

A museum wants to preview a label. The catalog and image credit must each have their own confirmation. Try the [five synthetic cases · 展签五例](docs/exhibit-label.md).

```sh
python3 -B -m examples.exhibit_label
```

The first three cases all finish with `COMPLETE` and `SUPPORTED`. Only the first shows the preview. The other two carry support from one step without confirming both. Look at `unconfirmed_steps` to find out which step is missing support.

同样的终态可能来自不同步骤。展签示例检查藏品登记和图片署名各自是否得到确认，区分未确认与未执行。

## Reproduce two boundary cases

| Experiment | What to look for | Inspect |
| --- | --- | --- |
| Change `provenance_present` from `true` to `false` on DEMO-05 | `CONFLICT` becomes `BLOCKED` even though the conflict is unchanged | [Ten synthetic cases](docs/public-rule-cases.md) · [Actual results](docs/replays/public-rules.json) |
| Enter midnight as `24:00:00` | The clock rejects it. The next day's `00:00:00` works and agrees with UTC. | [Four clock checks](docs/calendar-boundary.md) · [Actual results](docs/replays/calendar-boundary.json) |

```sh
python3 -B -m examples.replay_rules
python3 -B -m examples.calendar_boundary
```

Each command prints inputs, expected and observed values, match flags and file hashes. A mismatch returns a nonzero exit code.

## What you can reproduce

| Public component | Question you can test | Inspect |
| --- | --- | --- |
| [Rule paths](rule_validation.py) | Does changing one condition change the result, and which steps were skipped? | [Comparison tests](tests/test_compare_conditions.py) |
| [Composition](engine/) | Does a versioned calculation reach the intended consumer exactly once in the supplied example? | [Engine tests](engine/test_engine.py) |
| [Information lifecycle](system/) | What happens to an observation after revision, revocation or replay? | [Synthetic cases](system/03_TEST_CASES/run_cases.py) |
| [Calendrical arithmetic](calendrical/) | How do supplied solar terms and clock boundaries affect a calendar calculation? | [Reference vectors](calendrical/03_reference/d_calendar_vectors.json) |

The [connection diagram](docs/evidence-map.md#what-connects-today) shows which programs share code. The four components run independently. The calendar prototype includes Gregorian day numbers, legacy mean lunar longitude and edition-specific rules. Its timestamp profile covers 1900–2100 at UTC+08. Precision ephemerides and reconstruction across historical dynasties remain outside that profile.

### Run the other public checks

```sh
python3 -B examples/rule_validation_demo.py --self-test
(cd engine && python3 -B -m unittest discover -s . -p test_engine.py -v)
(cd system && python3 -IB 03_TEST_CASES/run_cases.py)
python3 -IBS calendrical/04_tests/test_d_calendar_candidate_rev02.py
python3 -IBSO calendrical/04_tests/test_d_calendar_candidate_rev02.py
```

[Public CI](.github/workflows/public-validation.yml) runs on Python 3.10 and 3.12. [Validation history](docs/validation.md) records the earlier clock-boundary failure and the corrected revision.

### Which 35 cases?

| Collection | What you can check |
| --- | --- |
| [35 public cases](docs/case-catalog.csv) | Run 9 composition, 12 lifecycle and 14 calendar checks. Normal and optimized modes use the same calendar cases. |
| [35 archived H003 cases](docs/rule-inference-validation.md) | Inspect the historical summary and hashes. The original inputs and engine remain private. |
| [10 public rule examples](examples/fixtures/public_rules.csv) | Replay the seven synthetic behaviors from the demo and three new controls. They leave both sets of 35 unchanged. |

[Trace a reference](docs/reference-sources.md) · [Reference inventory](docs/reference-inventory.json) · [Initial source identities](SOURCE_MANIFEST.json) · [Change history](CHANGELOG.md)

## Where the research is going

NPS explores how historical observations and traditional Chinese calendrical and cosmological rules can inform calculations about possible futures. In a constructed world, the author sets the rules. For a forecast about the observed world, we also need a time cutoff, independent outcomes and meaningful baselines. The [first proposed study](docs/temporal-evaluation.md#3-first-planned-study) asks whether evening star visibility helps predict next-day cloud cover beyond seasonal and persistence baselines. Passing the examples above establishes behavior on specified inputs. Empirical forecast accuracy remains open.

The [bilingual research program](docs/research-program.md) covers historical astronomy, weather, climate, natural disasters, changes in human and physical geography, strategy, games and fiction. The public preview uses synthetic or supplied reference inputs. The private archive, production authorization and persistent services are outside its scope.

## Contribute

A small counterexample is useful. Share a [minimal synthetic path](CONTRIBUTING.md), the step you expected to change and the trace you actually saw. The [MIT license](LICENSE) covers the released software and original documentation to the extent of the maintainer's rights. Historical sources and third-party evidence retain their own rights.
