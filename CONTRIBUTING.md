# Contributing to NPS

The easiest contribution is a small public example where a rule behaves differently from what you expected. [Open an issue](https://github.com/LinGun-Research/Nps-simulated-world-engine/issues/new?template=reproducibility.yml) with a synthetic reproduction. Remove personal data, credentials, private research material and sources you lack permission to share.

Submissions in English or Chinese are welcome. For a calendar report include the timestamp, UTC offset, day-boundary policy and the public reference case. For a rule report include the stopping step and comparison status.

欢迎用中文提交。历算问题请附时间、时区、换日规则与公开样例。规则问题请指出首个差异步骤，区分比对通过和路径完成。请勿上传真实个人信息、凭据或非公开研究材料。

## Report a rule-path discrepancy

Start with [crossing.json](examples/fixtures/crossing.json) or a smaller input following the [schema](docs/rule-path-validator.md). Include the following details.

- Commit or version, operating system and Python version
- Smallest JSON input and exact command
- Step ID and single field you changed, with its old and new values
- Expected and actual outcome, first differing step and any unvisited steps
- Where the expectation came from, such as a written rule or a synthetic test

If a comparison reports `step_visited=no`, inspect the earlier stop first. A matching regression fixture can describe a blocked path. Please include the outcome even when the command exits successfully.

## Review a change

Use the [pull request checklist](.github/pull_request_template.md) for review.

1. Describe the behavior before and after the change. State whether it affects the schema, evidence requirements, stopping order or only presentation.
2. Include a minimal example and a counterexample. For a bug fix, show a regression test that distinguishes the two versions. Keep historical results and their original test counts intact.
3. Run the [public checks](README.md#inspect-a-trace-or-check-for-a-regression) and report failed or unrun checks. The [workflow](.github/workflows/public-validation.yml) also checks the separate prototypes on Python 3.10 and 3.12.
4. For changes to historical data or arithmetic, identify the edition, units, applicable date range, reference origin and redistribution permissions. Describe which fields remain unverified.

The maintainer checks whether the example reproduces, the change preserves unrelated cases and the documentation states the evidence limits. A synthetic trace can demonstrate a rule. Independent observations are needed to assess a real-world forecast.
