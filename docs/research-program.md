# Research program / 研究总览

## Motivation and origin

NPS is an independent research project investigating whether historically recorded observations, traditional Chinese calendrical and cosmological rules, and explicit computational relationships can be represented as a traceable, testable system. Its founding idea is that a forecast is a conditional inference from known facts and regularities, not a claim of supernatural foresight. Observing the environment, recognizing a recurring pattern, defining its applicability, calculating a result, and comparing it against later evidence are distinct steps.

The work studies the historical and computational meaning of traditional rules without assuming that a rule is empirically valid merely because it is old. A traditional mathematical model may accurately reproduce a text and still fail as a physical model. A useful risk signal can be probabilistic and locally applicable; it is not a guarantee or a decision-maker.

## Research layers

| Layer | Question | Present public evidence |
|---|---|---|
| Source and observation | What was observed, by whom, when, and under which source edition? | Named synthetic source identities and selected reference vectors |
| Time and context | Which timestamp, calendar, geographic frame, edition and boundary policy apply? | Bounded calendrical arithmetic and explicit supplied boundary instants |
| Rule representation | What are the exact input domain, transform, version and invalid-input behavior? | Deterministic composition proof and calendrical functions |
| Composition | Can a produced value enter a named computation and reach an intended consumer? | Synthetic A → Formula Kernel → B path with a trace and rejection checks |
| Information lifecycle | Can revision, re-observation, authorization, disclosure and replay remain distinct? | Isolated in-memory simulator and 12 historical cases |
| Historical comparison | Does the rule agree with independent, relevant observations available in the evaluation design? | Protocol proposed; no public forecast experiment yet |
| Risk assessment | Does a rule add useful information compared with ordinary baselines, within a stated domain? | Research objective, empirical qualification pending |

These layers describe the broader research design. The three released prototypes are separate and are not represented as an integrated operational system.

## Scientific and historical use cases

- Historical calendrical reconstruction studies, with explicit distinction between textual arithmetic and physical astronomical measurements.
- Organization of historical astronomy, star-system, seasonal, and climate observations, preserving geography, date, edition, uncertainty and source lineage. The public release does not claim an operational forecasting module for these subjects.
- Conditional risk research: compare historically stated empirical rules with independently measured outcomes, preserve contrary examples, report coverage and abstain outside supported domains.
- Reproducible historical worldbuilding for games, simulations and fiction, where traditional rules may be represented as a cultural model without claiming empirical validity.
- Research tooling for evidence-aware agents: distinguish an observed fact, a derived value, an authorized request, and a consumer's actual receipt.

## What has been released

The initial MIT preview includes three small Python prototypes, their original or explicitly portable test sources, selected reference vectors, and source digests. See [validation history](validation.md), [case catalog](case-catalog.csv), [reference inventory](reference-inventory.json) and the root [source manifest](../SOURCE_MANIFEST.json). The 35 catalog entries identify test methods/cases, not independent real-world observations or a combined production score. Historical execution is documented separately.

## Evaluation plan

The proposed [temporal evaluation protocol](temporal-evaluation.md) keeps evidence available at a historical cutoff separate from later outcomes, compares against ordinary baselines, and distinguishes correctness of arithmetic from empirical validity. It is a design description, not an executed capability or a claim that a vendor was integrated.

## Release and maintenance boundaries

This is a public excerpt of a larger independent research effort. The owner retains the original research archive and unreleased assets separately. No private corpora, internal repositories, production controls, personal records, credentials, or raw restricted-source material are needed to understand or reproduce the public examples. Additional source modules require separate scope and rights review. No institutional affiliation, third-party validation, grant approval, or broad predictive accuracy is asserted. The research does not provide medical diagnosis, financial recommendations, or determinative personal predictions.

## 中文概述

NPS的设计起点是观察事实、记录自然与社会环境中的规律、明确规则适用条件，再据已知信息对后续可能发生的情况形成可验证的判断。这是一种条件性预测与风险规避研究，不是以迷信解释或决定个人命运。历史规则的文字复现、算法计算正确性与现实预测有效性必须分开核验；传统规则并不因年代久远而自动具备科学效力。

研究系统关注原始资料及版本、统一历算与时间边界、规则显式化、计算组合、信息生命周期、独立预期和真实接收的证据链。当前公开的是三个隔离的工程原型，并非完整NPS系统。古代天文、星系、季节与气候的历史材料目前仅定位于观察记录、整理和对照研究，不宣称已实现相关预测能力。经验规则的实际效用需要独立数据、对照基线、反例和后续验证。

完整研究资料由所有者独立保管。公开文档说明研究目标、实际可见代码、历史验证证据与未完成边界，不以资料数量或候选结果冒充正式验收。
