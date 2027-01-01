# Public roadmap | 公开路线图

[Guide](exhibit-label.md) · [Evidence map](evidence-map.md) · [Research program](research-program.md) · [How to contribute](../CONTRIBUTING.md)

## v0.2.0 · Reproducible checks | 可复核的判断

- The [exhibit example](exhibit-label.md) shows how a local reader distinguishes a positive trigger from a preserved earlier state. 展签示例按步骤区分本步确认与继承结果。
- The [command-line guide](rule-path-validator.md) separates omitted and empty expected-file paths. 命令行区分省略预期文件和传入空路径。
- The [rule](public-rule-cases.md) and [calendar](calendar-boundary.md) comparisons expose the input, expected value and observed result. 规则与历算对照保留输入、预期及实际结果。

## Proposed work | 待验证方向

| Question | Evidence needed before closing it |
| --- | --- |
| Can another reader reproduce a stopped path? 他人能否复现首个停止位置？ | A public minimal example, commit, Python version, command and observed trace from an independent reader. 记录公开输入、版本、命令及独立复现的轨迹。 |
| Are two editions using the same reference? 两版资料能否直接比较？ | A redistributable source pair with edition, units, date range, transcription notes and a counterexample. 需可再分发的双版依据、单位、适用期、校勘记录及反例。 |
| Does an evening observation improve a next-day forecast? 夜间观测能否改善次日判断？ | A [predefined study](temporal-evaluation.md#3-first-planned-study) with a site, time cutoff, observations, independent outcomes and two baselines. 需预先确定地点、时间截止点、观测、独立结果和两项基线。 |

The last study is a proposal. It has no measured result. Public software checks establish what these examples do on supplied inputs. They do not establish adoption or predictive accuracy.

最后一项尚处研究设计阶段。通过公开测试只能说明程序在指定输入下的行为。实际采用与预测效果仍需独立证据。
