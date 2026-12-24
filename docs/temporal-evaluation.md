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

## 3. Example of a bounded research question

A traditional observation rule might associate visible stars on a particular evening with clear conditions the following day. Define the observing site, season, fixed observation time, measured cloud cover and next-day outcome. Compare a rule to climatological prevalence and simple persistence, and document false positives, cloud cover and precipitation separately. This illustrates a conditional signal and a testable hypothesis, not a measured NPS weather result.

For a categorical forecast, report raw counts, coverage, error among accepted cases, and acceptance outside the valid domain when labels permit. For a probability forecast use a stated scoring rule (e.g. Brier score). Report both prediction and abstention. A rule that abstains on everything cannot demonstrate accepted-case accuracy.

## 4. External method comparison

[Epochal Time Portal (November 24, 2026)](https://epochal.com/blog/introducing-time-portal) is a relevant reference for historical, point-in-time external information access. Its [documentation](https://docs.epochal.com/docs/time-portal/how-the-instant-works) explicitly separates external tool gating from a model's existing knowledge and notes archive coverage limitations. It is a comparison and optional future method, not an NPS dependency, partnership, verified integration, or evidence of NPS forecasting performance.

A local sealed dataset, independently maintained outcome labels or prospective public records can also support the proof properties above. Institutional involvement is not assumed to be necessary merely to separate input and outcome. Independence and source authority must still be established.

## 5. Evidence labels

- Historical test result: an archived run of the specified software and fixtures.
- Static/design: a source or protocol inspection, not execution.
- Empirical: a comparison against independent observations within a defined domain.
- Unknown/hold: missing authority, source identity, applicability, outcome or consumption proof.

These labels distinguish the evidence available for each function. Historical observation records, computation checks and independently measured forecasting results remain separate.
