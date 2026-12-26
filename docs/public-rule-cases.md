# When does a conflict take priority? | 冲突何时优先？

If the relation is unknown and a condition conflicts, the public evaluator escalates the conflict **only when the input passes its initial checks**. Changing `provenance_present` from `true` to `false` changes the outcome to `BLOCKED`. You can inspect every input and compare the four returned fields.

[Inputs and expected results](../examples/fixtures/public_rules.csv) · [Observed results](replays/public-rules.json) · [Evaluator](../examples/rule_validation_demo.py) · [Tests](../tests/test_replay_rules.py)

## Reproduce the comparison

Run in a full checkout with Python 3.10+ and the standard library.

```sh
python3 -B -m examples.replay_rules
python3 -B -m unittest discover -s tests -p test_replay_rules.py -v
```

The [runner](../examples/replay_rules.py) reads the five input fields and a boolean flag from each CSV row. The last four columns specify the expected state, evaluation, action and status. It calls `evaluate` with the inputs alone, then compares each returned field. The JSON report includes the SHA-256 of the CSV, evaluator and runner. The tests compare a fresh report with the saved JSON.

## Inspect the four combinations

Keep `relation=UNKNOWN`, `source=PRESENT`, `target=BASELINE` and `information=SUFFICIENT`. Move across a row to vary only provenance. Move down a column to vary only the condition.

| Condition | Flag set to `true` | Flag set to `false` |
| --- | --- | --- |
| `APPROVED` | CTRL-01 · BLOCKED | CTRL-02 · BLOCKED |
| `CONFLICT` | DEMO-05 · CONFLICT | CTRL-03 · BLOCKED |

For DEMO-05 the actual action is `ESCALATE_CONFLICT`. For CTRL-03 it is `STOP_AND_RETURN_UNKNOWN`. A false flag or an invalid input stops the evaluator before it inspects conflict or uncertainty. Both flag values are synthetic. A blank cell fails CSV validation. The demonstration has no way to authenticate a source.

## Check what a match means

| IDs | Behavior under test | Expected status | Observed status |
| --- | --- | --- | --- |
| DEMO-01 | Trigger a new state | SUCCESS | SUCCESS |
| DEMO-02 | Required condition missing | BLOCKED | BLOCKED |
| DEMO-03 | Relation in conflict | CONFLICT | CONFLICT |
| DEMO-04 | Absent source preserves the supported target | SUCCESS | SUCCESS |
| DEMO-05 | Conflict alongside an unknown relation | CONFLICT | CONFLICT |
| DEMO-06 | Invalid information label | BLOCKED | BLOCKED |
| DEMO-07 | Provenance missing | BLOCKED | BLOCKED |
| CTRL-01 to CTRL-03 | Other three cells above | BLOCKED | BLOCKED |

All ten comparisons matched. Two cases returned success, six blocked and two reported conflict. DEMO-06 calls the single-step function directly. The [JSON path validator](rule-path-validator.md) rejects that invalid label during input validation.

To observe a failure, copy the CSV outside the checkout, change only the DEMO-01 expected action from `APPLY_STATE` to `PRESERVE_STATE` and pass the copy with `--cases PATH`. The report should show one mismatch and return 1. A malformed header, repeated ID or missing row returns 2. The test suite makes the one-field change in a temporary copy.

## Origin and limits | 来源与边界

DEMO-01 through DEMO-07 give public IDs to the seven generic examples already in the demo. Their expectations were transcribed from its `CASES` table. The three CTRL rows complete the comparison above. The four cells reuse DEMO-05. These are engineering regressions with known expectations. The [historical H003 record](rule-inference-validation.md) covers 35 private cases whose IDs, bindings and original engine remain outside the release. The [35-case public catalog](case-catalog.csv) covers three other prototypes.

当来源标记为 `true` 时，关系未知且条件冲突会触发冲突处理。只将来源标记改为 `false`，同一输入会先因缺证停止。留空则无法通过 CSV 格式校验。对照 DEMO-05 和 CTRL-03 即可复核。标记仅模拟来源是否存在，未验证来源真实性。

前七行沿用公开演示的合成输入与预期，后三行为新增对照，四格比较复用 DEMO-05。十行均符合预期，其中两项成功、六项拒止、两项冲突。复制 CSV 后只改 DEMO-01 的预期动作，即可观察程序报告一项差异并返回 1。公开编号与历史 H003 私有编号没有逐案对应关系。另一个 35 项目录只统计组合计算、信息生命周期和历算。
