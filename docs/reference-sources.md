# Tracing the calendar fixtures | 历算参考数据溯源

The [inventory](reference-inventory.json) maps 13 named arrays in the [reference-r1 fixture](../calendrical/03_reference/d_calendar_vectors.json) to the [REV02 tests](../calendrical/04_tests/test_d_calendar_candidate_rev02.py). The fixture describes its expectations as independent of the [candidate implementation](../calendrical/02_candidate/d_calendar_candidate_rev02.py). Agreement checks a calculation or transcription against those expectations. It cannot establish observational accuracy or forecast skill.

[参考索引](reference-inventory.json)列出 13 组数据及直接读取它们的测试。参考文件注明期望值独立于候选实现。比对结果可用于核查计算与录文，无法证明观测精度或预测能力。

## Trace one row | 核对一行纳音

From the repository root, print the fields of [row 16](../calendrical/03_reference/d_calendar_vectors.json#L501-L510). Look up `edition_comparison_rows` in `groups`. Its `pointer` locates the array, `check` describes the comparison, and `tests` lists the methods that read it. Append the zero-based index to obtain `/wp06/rows/16`.

在 `groups` 的 `edition_comparison_rows` 项下可查数组位置、核对方法与测试名称。在仓库根目录运行以下命令，按字段名读取索引 16（第 17 行）的庚辰记录。

```sh
python3 -B - <<'PY'
import json
from pathlib import Path

inventory = json.loads(Path("docs/reference-inventory.json").read_bytes())
table = json.loads(Path(inventory["source"]).read_bytes())["wp06"]
for field, value in zip(table["fields"], table["rows"][16], strict=True):
    print(field, value)
PY
```

| Source / 来源 | Locator / 录文位置 | Field / 字段 | Text / 原字 |
| --- | --- | --- | --- |
| L1 · `ZAO_MING_L4647` | L4647 | `zao_ming_text` | 白蠟金 |
| L2 · `MING_LI_L65_183` | L97 (`ming_li_line`) | `ming_li_text` | 白腊金 |

The [test](../calendrical/04_tests/test_d_calendar_candidate_rev02.py#L119-L126) listed in the [case catalog](case-catalog.csv) as `test_sixty_rows_and_both_absolute_edition_names` checks 庚辰 and the two literal names with their shared element 金. The test skips the normalized 白蜡金 and the historical error example 山下火. The line numbers refer to transcriptions. The public files do not include original leaves or establish which spelling is authoritative.

上述测试分别核对两版原字与共同五行“金”。有限规范化值“白蜡金”和旧错例“山下火”均不作期望名称。行号指向录文，公开文件不含原叶，无法据此裁定正字。

## Evidence limits | 证据范围

- **WP04** compares arithmetic for mean angles, mean noon and seven-heng diameters. 月球平黄经、地方平正午对应的经度与七衡直径用于核对算术，不能代替天文观测。
- **WP05** separates M01 program timestamps from synthetic noon boundaries. The UTC+08 profile covers 1900–2100. M01's program version and timing uncertainty are unspecified. M01 三个交节时刻来自封存程序，跨年正午表为合成数据。时间范围按东八区的 1900 至 2100 年限定，程序版本及误差未知。
- **WP06** preserves both transcriptions and tests index handling. 两份录文分别保留原字，另测索引越界和循环移位。

The inventory copies five provenance entries verbatim. The upstream files cannot be rehashed here. T01 and T06 have no documented array mapping. [MIT](../LICENSE) covers the released software and original documentation within the maintainer's rights. See [publication scope](../RELEASE_REVIEW.md) for historical and third-party rights.

索引照录五项来源标记。公开仓库无法复算上游文件摘要，也未说明 T01、T06 对应哪些数组。MIT 授权限于维护者有权许可的软件与原创文档，史料及第三方权利另计。

## Verify locally | 本地复核

```sh
python3 -B -m unittest discover -s tests -p test_reference_inventory.py -v
```

The [inventory checks](../tests/test_reference_inventory.py) compare file hashes with the [release manifest](../SOURCE_MANIFEST.json), recount the arrays and check direct reads against the test source and catalog. Twelve of the 14 test methods read these arrays. Two use inline controls only. Rows can be reused, so counts cannot be added as independent samples. See [validation history](validation.md) for suite results.

上述命令核验公开文件摘要、数组位置、行数与测试引用。14 个历算测试中有 12 个直接读取数组，另两个只用代码内的对照值。多项测试可能复用同一行，各组行数不能相加作为独立样本量。历次运行结果见[验证记录](validation.md)。
