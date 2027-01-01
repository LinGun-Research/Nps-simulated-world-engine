# What can a reader verify? | 公开能力与证据

Start with a question. The links lead to runnable code, expected results and the limits of each claim. The [validation history](validation.md) records specific runs. [GitHub Actions](https://github.com/LinGun-Research/Nps-simulated-world-engine/actions/workflows/public-validation.yml) shows the commit and environment for automated checks.

## Capability map | 能力对照

| Claim and scope | Evidence available | Inspect or reproduce | What remains open |
| --- | --- | --- | --- |
| Rule decisions and paths · 规则推演 | L3 · tested | [10 synthetic comparisons](public-rule-cases.md), [ferry scenario](../README.md#try-a-four-step-river-crossing), [exhibit preview](exhibit-label.md), [trace contract](rule-path-validator.md) | Source authenticity, real state changes |
| Composition · 组合计算 | L3 · tested | [9 checks](../engine/test_engine.py) for a versioned synthetic input and a consumer in the same process | External receipt and effects |
| Information lifecycle · 信息生命周期 | L3 · tested | [12 cases](../system/03_TEST_CASES/run_cases.py) with [synthetic records](../system/01_SYNTHETIC_DATA/SYNTHETIC_DATA.json) | Persistent storage and live authorization |
| Calendar arithmetic · 历算 | L3 · tested | [14 tests](../calendrical/04_tests/test_d_calendar_candidate_rev02.py), [midnight replay](calendar-boundary.md), [13 reference groups](reference-sources.md) | Original leaves, physical accuracy and historical reconstruction |
| Six-layer architecture · 六层研究架构 | L1 · documented design | [Layer responsibilities](research-program.md#3-research-architecture) | Integrated execution across the layers |
| Night sky and next-day weather · 夜间星象与次日天气 | L1 · proposed protocol | [Planned comparison](temporal-evaluation.md#3-first-planned-study) | Site, data, frozen forecast and independent outcome comparison |
| Wider domains · 其他应用方向 | L0 · research questions | [Climate, disasters, geography and fictional worlds](research-program.md#application-domains) | A defined task and evidence for each domain |

**No public claim here reaches L4, L5 or L6.** An independently prepared fixture can help test code. An independent assessment of the resulting claim requires its own evidence. Historical H003 has a [separate archived record](rule-inference-validation.md#historical-evidence) and no public replay of its original 35 cases.

表中等级只适用于该行限定的主张。读者可以本地复跑四类工程检查。六层架构仍属设计，天气研究仍在规划。参考数据可以独立编制，外部复核结论、真实业务使用和实测预测效果仍各需证据。历史 H003 仅披露档案摘要与受限结果。

### How to read the labels | 等级说明

These labels describe the evidence attached to a claim in this public preview. They carry no numerical weight and do not change any archived acceptance decision.

| Label | Minimum evidence | 中文口径 |
| --- | --- | --- |
| L0 | A research question or intended application | 研究设想 |
| L1 | A documented rule, source or study design | 有可定位的规则、依据或方案 |
| L2 | An inspectable implementation | 有可查阅的计算实现 |
| L3 | Reproducible tests with inputs, expected results and observed results | 有可复跑的工程检查 |
| L4 | An independent check of the same claim with identifiable inputs, method and results | 同一主张有可核对的独立复核记录 |
| L5 | A real recipient and evidence of how it used the output | 有真实接收方及使用记录 |
| L6 | Empirical evaluation against independent outcomes and predefined baselines | 有预设基线与独立结果的实证评估 |

Each label addresses a different question. A consumer can use an inaccurate forecast. An empirical evaluation can find no predictive value. State the measured result separately.

### What connects today

Arrows show calls within the published examples. Composition, lifecycle and calendar each run separately.

```mermaid
flowchart TD
    C[Scenario comparison] --> P[JSON path validator]
    L[Exhibit label preview] --> P
    P --> R[Single-step evaluator]
    T[CSV replay] --> R
    E[Composition prototype]
    S[Lifecycle simulator]
    K[Calendar example] --> D[Calendar REV02]
```

[Scenario comparison](../examples/compare_conditions.py) calls [the path validator](../rule_validation.py), which uses the [single-step evaluator](../examples/rule_validation_demo.py). The [CSV replay](../examples/replay_rules.py) calls that evaluator directly. The [calendar example](../examples/calendar_boundary.py) calls REV02 using supplied term times. No published pipeline connects calendar outputs to the path validator, composition engine or lifecycle simulator.

图中箭头表示公开代码的调用关系。渡口比较经路径校验器调用单步规则，CSV 复核直接调用同一规则。历算示例单独调用 REV02。组合计算与信息生命周期也各自运行。尚无将这些原型串联起来的端到端流程。

### Two sets of 35 | 两组 35 项

| Collection | What the number counts | Access |
| --- | --- | --- |
| [Public catalog](case-catalog.csv) | 9 composition + 12 lifecycle + 14 calendar tests | Source, fixture and runner available. Optimized mode repeats the same calendar cases. |
| [Historical H003](rule-inference-validation.md) | 4 successes + 25 expected refusals + 6 conflicts | Owner-reported archive comparison. Private engine and original cases unavailable here. |
| [Public rule replay](public-rule-cases.md) | 7 synthetic projections + 3 new controls | Public IDs, expected and actual values. The 7 overlap the existing demo. |

The [original manifest](../SOURCE_MANIFEST.json) identifies the initial three prototypes and selected inputs. The [calendar inventory](reference-inventory.json) links arrays to the tests that use them. The [rule report](replays/public-rules.json) and [calendar report](replays/calendar-boundary.json) identify the public replay files by SHA-256. A digest helps compare copies when both are available. It cannot supply a missing source.

### Terms | 术语

| English | 中文 | How to interpret it |
| --- | --- | --- |
| Scenario inference | 条件推演 | Derive consequences within specified rules. 依规则计算给定条件下的可能结果。 |
| Projection | 行为转译 | Recreate a chosen behavior with generic inputs. 用合成输入重现选定行为。 |
| Replay | 复跑 | Run identified code and inputs again. 按指定版本与输入重新执行。 |
| Match | 符合预期 | Compare observed and expected fields. A refusal can match. 拒止也可能符合预期。 |
| Forecast | 现实预测 | Record a judgment before the outcome is known. 在结果揭晓前固定判断。 |
| Forecast skill | 预测效果 | Compare predictions with independent outcomes and baselines. 以独立结果和对照基线检验效果。 |
