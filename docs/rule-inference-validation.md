# Evidence-Aware Rule Inference and Validation Framework

**证据驱动的规则推演与验证框架 · Historical research results and public reproducibility example · 2026-12-25**

**Public replay.** [Compare ten synthetic inputs](public-rule-cases.md) with [observed outputs](replays/public-rules.json). Seven reuse this page's demonstration and three add controls. The private H003 cases remain available here only as a historical summary. The [35-case public catalog](case-catalog.csv) covers other software.

可复跑的十项合成判定包括原有七项公开演示与三项新增对照。H003 的 35 项沿用历史记录，另一个公开 35 项目录属于其他原型。下文日期和摘要保留原核对时点。

## Purpose

This NPS framework separates observed or defined facts, rule applicability, deterministic inference, conflict resolution, world-state candidates and narrative design. It evaluates whether the available information is sufficient to derive a result under specified rules, whether competing evidence requires arbitration, and whether the proposed result can be passed onward without silently changing authoritative state.

The architecture was documented in October 2026. Its six research responsibilities are foundation and definitions, symbolic projection, deterministic inference, rule coordination and conflict resolution, world-state management, and narrative design. Source identity, architectural responsibility and coordinates are distinct. A calculated candidate is not automatically an authoritative fact, and creative outputs do not change lower-level facts. The same verification principles are applicable to rule engines, simulated worlds, reproducible computation and future work on learning or inheritance in Digital DNA; results from those research tracks are not combined here.

## Historical evidence

The following figures refer to NPS's original H003 Formula V2 isolated rule-propagation work and integration-design review, not to later CORE-006 arithmetic-contract tests. The archived result was dated October 15, 2026.

| Evidence | Result | Scope |
| --- | --- | --- |
| H003 contract regression (FV2E-01) | 35/35 cases matched their expected behavior | Isolated Formula V2 sandbox only |
| Successful outcomes | 4/35 | Trigger or preserve-state behavior |
| Correctly blocked outcomes | 25/35 | Missing, invalid or insufficient inputs return UNKNOWN |
| Correctly detected conflicts | 6/35 | Conflict routed to arbitration |
| Integration design decisions | 28/28 | Recorded IR-09 design-contract review |
| Design traceability items | 31/31 | Includes three interpretive constraints; not runtime tests |

The 35 archived records were read and their unique case IDs, recorded pass flags, per-case check flags, and four-field expected/actual tuples were compared on December 25, 2026. All 35 matched; the four successful outcomes, 25 blocked outcomes and six conflicts are a partition of those same 35 cases, not additional tests. The intact historical implementation SHA-256 matched the implementation digest in the archival result. The original engine was not rerun or modified.

The October 15 H003 acceptance explicitly covers only the sandbox. IR-09 records acceptance of design consistency and traceability, not deployment. Early six-layer compatibility audit V2 additionally records partial foundation evidence, insufficient symbolic-layer evidence, sandbox-only deterministic inference, approved conflict-coordination design without a production runtime, unresolved state ownership/consumer identity and a sandbox narrative boundary. The October 23 applicability review confirms the design relevance and retains unresolved approval-chain and integration evidence. These boundaries remain distinct from any present public demo.

### Historical source identity

Original artifacts are held in the owner-managed archive; only identifiers and scoped results are disclosed here. Digests below were recomputed from the records on December 25, 2026; they identify the private source bytes rather than a public download.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Formula V2 FV2E-01 regression result V1 (JSON) | 143421 | `f53c27959cfb71ea8449ff7d40c5a54ab26221a2ff1ac50b2c86878f66395e14` |
| H003 frozen sandbox implementation | 5849 | `a07d7c18e3d6c7b8085fc0c24bd5201523e09274c460322eb238bf30a5f7da6d` |
| H003 acceptance record V1 | 942 | `03f2f33d9b01ca5b774b7657b25d3368eda73090030243af5c02102432f0d79b` |
| IR-09 acceptance record V1 | 4982 | `0e5f2e204043f1fa976f191210a770f327cc7788b78aa85a390f69217d2fab49` |
| Original layer and source mapping standard V1 | 2774 | `597eaa972ee439699e18040d07fcbab497756307776c0fea8ec6f7a6d56013fb` |
| Baseline compatibility audit V2 | 3029 | `6784713cb139bafecff3aaaba72a3d7b2227dd932ae3de9f820c0ac644da2a92` |

## Reproducible public example

The [minimal demonstration](../examples/rule_validation_demo.py) is a new, limited implementation projected from seven selected archived H003 behaviors. It uses generic synthetic state labels, exposes no original domain-specific rule bindings or private data, and does not import or execute the frozen engine. It illustrates the distinction between a candidate state transition, preservation of a prior state, unknown conditions and conflict.

From the repository root with Python 3.10+ (standard library only):

```sh
python3 -B examples/rule_validation_demo.py --self-test
python3 -B examples/rule_validation_demo.py
python3 -B examples/rule_validation_demo.py --condition MISSING
python3 -B examples/rule_validation_demo.py --relation CONFLICT
python3 -B examples/rule_validation_demo.py --source ABSENT --target SUPPORTED
python3 -B examples/rule_validation_demo.py --missing-provenance
```

| Example input | Expected candidate outcome |
| --- | --- |
| Present source and relation, approved condition, sufficient information | SUPPORTED / TRIGGER |
| Missing condition | UNKNOWN / BLOCKED |
| Competing input | CONFLICT / ESCALATE_CONFLICT |
| Absent source, previously supported target | SUPPORTED / PRESERVE_STATE |
| Explicit conflict alongside unknown | CONFLICT / ESCALATE_CONFLICT |
| Invalid information field | UNKNOWN / BLOCKED |
| Missing fixture provenance | UNKNOWN / BLOCKED |

**Public demo verification:** December 25, 2026, Python 3.12.16, 7/7 selected examples matched expected outputs, process exit 0; separate missing-condition and absent-source CLI examples returned the expected candidate actions. Demo SHA-256: `6e53d586331139ac70e2ebe09c0a76d4cd3fad8214a028160f6bc117bae4985d`. The demo does not verify external provenance, grant authority, perform state writes, execute the full H003 engine, or demonstrate completed six-layer integration. The new 7-case demo is not an additional seven independent historical validations.

## 中文摘要

该框架以事实来源、规则适用条件和可复算推演为基础，用于区分规则触发、状态保留、缺证拒止和冲突处理。其六项架构职责覆盖基础定义、符号投影、确定性推演、规则协调与冲突仲裁、世界状态及叙事设计；已验证的计算能力与尚待完成的工程接入分别登记。

2026年10月15日 H003 隔离公式回归的35项原始记录，经本次只读重核，35项预期与实际一致：4项正常结果、25项符合预期的拒止、6项正确识别冲突。IR-09另记录28项设计决定、31项追溯条目的限定核收，它们不是生产运行测试。公开示例仅转译其中7个行为，使用通用合成输入，本次实际复测7/7；不公开私有原始源码、规则绑定、完整研究档案或其他研究项目的测试数据。

该方法可用于NPS及其他依赖明确规则、状态变化与证据验证的研究工程，包括数字DNA后续的计算、学习、继承与失效判断研究。跨项目的实际集成与有效性仍须分别验证。
