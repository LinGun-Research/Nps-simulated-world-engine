# Can the museum show the label? | 这张展签能展示吗？

[Quick start](../README.md) · [Public input](../examples/fixtures/exhibit.json) · [Example](../examples/exhibit_label.py) · [Regression tests](../tests/test_exhibit_label.py)

A fictional museum needs a catalog record and an image credit before it shows a label preview. One record can support the item without confirming the credit. The museum therefore checks what happened at **each** step.

虚构展馆要求藏品登记和图片署名两步都得到确认，才显示展签预览。藏品登记通过后，即使署名来源缺失，通用规则仍可能保留上一项的支持状态。展馆需要查看每一步的记录。

## 1. Run the public example | 复现实例

From a full checkout, use Python 3.10 or newer. The example uses the standard library, reads one synthetic fixture and prints JSON. It makes no network requests and saves no state.

在仓库根目录用 Python 3.10 或更高版本运行。只需标准库，不需要密钥或真实数据。

```sh
python3 -B -m examples.exhibit_label
```

Each row starts from the same [two steps](../examples/fixtures/exhibit.json). The first row uses the fixture unchanged. Every other row changes exactly one field.

| Case | Change · 唯一改动 | Outcome | Final candidate | Preview · 展示 |
| --- | --- | --- | --- | --- |
| both-confirmed | None · 两项齐全 | COMPLETE | SUPPORTED | Yes |
| credit-absent | Credit source ABSENT · 缺署名来源 | COMPLETE | SUPPORTED | No |
| item-absent | Item source ABSENT · 缺登记来源 | COMPLETE | SUPPORTED | No |
| credit-pending | Credit condition MISSING · 署名条件未齐 | BLOCKED | null | No |
| item-disputed | Item condition CONFLICT · 登记有冲突 | CONFLICT | null | No |

## 2. Follow the trace | 找到决定结果的那一步

Compare the first two rows. Both end at `SUPPORTED`. In the second, the credit step returns `NON_TRIGGER` and `PRESERVE_STATE`. The support came from the catalog record. Only the first row has two positive triggers. In the third row the credit step triggers, but the catalog step did not. Checking only the last step would also give the wrong answer.

前两行的终态相同。第二行的署名步骤沿用登记结果，自己没有产生确认。第三行正好相反，最后一步确认了署名，第一步却缺少登记来源。因此，只读终态或只读最后一步都可能错放展签。

```python
from examples.exhibit_label import FIXTURE, preview_label
from rule_validation import evaluate_path, read_json

item = read_json(FIXTURE)
item["steps"][1]["source"] = "ABSENT"
result = evaluate_path(item)
print(result["trace"][1]["candidate_result"]["propagation_action"])
print(preview_label(item))
```

The first line prints `PRESERVE_STATE`. The second reports `unconfirmed_steps=["verify-credit"]` and `show_preview=False`. Change the first condition to `CONFLICT` in a **fresh** fixture to see the distinction between an unconfirmed step and an unvisited one.

第一行输出 `PRESERVE_STATE`。第二行显示署名未确认，预览关闭。重新读取原始样例，把第一步的条件改成 `CONFLICT`。这时登记已检查但未确认，署名根本没有执行，分别出现在 `unconfirmed_steps` 和 `unvisited_steps`。

## 3. Check your integration | 接入检查

The display policy is local to the example. It requires the two named steps in order, a complete path and a trigger at each step. The [generic path contract](rule-path-validator.md) stays unchanged. A source marked `ABSENT` has a label in these examples. Setting `evidence_ref` to `null` instead stops the path. Try the tests and compare the two cases.

```sh
python3 -B -m unittest discover -s tests -p test_exhibit_label.py -v
```

展签规则只适用于这个示例。标有来源缺失的记录仍带有合成标签，直接把 `evidence_ref` 设为 `null` 会提前停止。示例只验证本地判断，不核实真实署名或授予发布权。

The output is an in-memory preview decision. It authenticates no source, grants no rights and publishes nothing. To report a difference, submit a [minimal synthetic example](../CONTRIBUTING.md).
