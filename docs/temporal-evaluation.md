# Proposed temporal evaluation protocol

**Status: proposed evaluation design, not an executed or integrated benchmark.** This protocol describes how to evaluate forecasts and scenario reasoning against independent evidence while preserving the information boundary.

## 1. Separate observation and judgment

A research case should declare the question, observation time, applicable domain, geographic scope, rule version, available sources and the time horizon. Keep separate timestamps for the observed event, publication of a record, the specific document version/capture, the evidence cutoff and the outcome. The cutoff itself is not proof that a version existed then.

The following is an illustrative data contract, not a record of a real event:

| Field | Meaning |
|---|---|
| case_id | Unique evaluation case |
| as_of_utc | Exact information cutoff, with timezone |
| observed_at / published_at / captured_at | Distinct observation, publication and archived-version timestamps; unknown if unsupported |
| source_ref / source_version / content_digest | Identifiable record and bytes |
| rule_id / rule_version / domain | Frozen transform and applicability |
| permitted_inputs | Explicit input manifest, not inferred from the result |
| prediction / confidence / abstention_reason | Conditional prediction or refusal, recorded before revealing truth |
| outcome_ref / outcome_timestamp | Independent outcome reference, disclosed after sealing prediction |
| baseline_prediction | Predefined ordinary comparison |
| evaluation_status | Not run, correct, incorrect, abstain, or evidence unknown |

## 2. Guard against hindsight

1. Freeze the question, applicable rule, evidence cutoff, permitted input manifest, independent expectation or outcome source, metric and baseline.
2. Prevent the solver from accessing later evidence and the independent outcome. A historical record must have verifiable version evidence or remain unknown.
3. Seal the actual input and result before revealing the outcome; preserve failures, contradictory observations and missing evidence.
4. Compare to the frozen truth. Separate forecast correctness, data freshness, applicability and actual downstream use.
5. For a learning system, use new rule families or new time windows for evaluation; historical failures used to adjust a rule are regression tests, not fresh evidence of generalization.

If an outcome is already encoded in a pretrained language model's knowledge, time-gating its tools alone does not establish a blind prediction. A prospective observation/outcome, or a suitable independently established training cutoff, is a stronger control.

## 3. First planned study

**Planning only.** No site, evaluation window or outcome dataset has been selected. Data collection and forecasting have not started. The choices below are draft definitions for a later study. Freeze them before observing the evaluation period.

**Question.** At one fixed site and season, does a rule based on evening star visibility predict clear sky at noon the next day more accurately than both local climatology and persistence?

| Decision | Proposed definition | What to fix before launch |
| --- | --- | --- |
| Input | At 21:00 local time count visible stars in a predefined field. Record obscuration and observing conditions. | Site, timezone, season, field, instrument, detection threshold and quality exclusions including moonlight and local lighting |
| Prediction | Predict clear if the count reaches the frozen threshold. Otherwise predict non-clear. Abstain on unusable observations. | Threshold chosen on earlier data only, missing-input policy and cutoff for publishing a dated prediction |
| Outcome | Next local noon at the same site, clear if independently recorded total cloud cover is at most 2 oktas out of 8 | Station ID, recording method, release time, timezone, data version, quality flags and missing-label policy |
| Comparisons | Seasonal majority class from prior years and the current day's observed noon class | Reference years, tie rule and confirmation that both baseline inputs were available by the cutoff |
| Decision | Lower paired classification error than **both** baselines on the same dates | Sample size, fixed stop date, minimum coverage and uncertainty method accounting for consecutive days |

Archive the prediction, baselines, rule version and available inputs before the next noon. Withhold the outcome from rule adjustment. Publish eligible dates, missing outcomes, abstentions, paired counts, coverage, false positives and false negatives. Report how often each baseline can be scored outside the paired set.

For each baseline, compute the rule's error rate minus the baseline error rate. Report uncertainty intervals for both differences under the frozen analysis plan. A nonnegative difference against either baseline fails the improvement criterion. If coverage is too low or an interval includes zero, the study cannot establish improvement. Restrict any conclusion to the chosen site, season and target. Precipitation, climate trends and disasters need separate questions.

### 后续研究计划

拟在单一地点和季节，检验夜间可见星数能否改善次日正午晴空判断。草案以当地 21 时的观测为输入，次日正午由独立记录给出总云量，暂以不超过 2/8 为晴空。使用往年同期多数类别及当天正午天气作为两项基线。先确定地点、观测质量要求、阈值、样本量、最低覆盖率和评估方法，再开始记录。每次在结果公开前固定预测和基线。

在同一组可评日期上分别比较误判率，报告漏报、误报、弃答、结果缺失和不确定性。任一基线未被超过，改善条件即未满足。覆盖不足或差值区间包含零时，无法确认改善。尚未确定站点、日期或数据集，未采集数据或发出预测。

## 4. External method comparison

[Epochal Time Portal (November 24, 2026)](https://epochal.com/blog/introducing-time-portal) is a relevant reference for historical, point-in-time external information access. Its [documentation](https://docs.epochal.com/docs/time-portal/how-the-instant-works) explicitly separates external tool gating from a model's existing knowledge and notes archive coverage limitations. It is a comparison and optional future method, not an NPS dependency, partnership, verified integration, or evidence of NPS forecasting performance.

A local sealed dataset, independently maintained outcome labels or prospective public records can also support the proof properties above. Institutional involvement is not assumed to be necessary merely to separate input and outcome. Independence and source authority must still be established.

## 5. Evidence labels

- Historical test result: an archived run of the specified software and fixtures.
- Static/design: a source or protocol inspection, not execution.
- Empirical: a comparison against independent observations within a defined domain.
- Unknown/hold: missing authority, source identity, applicability, outcome or consumption proof.

These labels distinguish the evidence available for each function. Historical observation records, computation checks and independently measured forecasting results remain separate.
