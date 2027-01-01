# NPS Research Program | NPS研究总览

**Start with a reproducible scenario.** [Compare three versions of a ferry crossing](../README.md#try-a-four-step-river-crossing) with one changed condition, or [bring your own JSON path](rule-path-validator.md). The [comparison tests](../tests/test_compare_conditions.py) include a case where an earlier conflict prevents the changed step from being reached.

[See the evidence for each capability](evidence-map.md) · [Replay ten rule decisions](public-rule-cases.md) · [Check midnight by hand](calendar-boundary.md)

[Public milestones and open questions](roadmap.md) · [Follow a decision from trace to display](exhibit-label.md)

## 1. Research purpose

NPS is an independent research project centered on observation, regularity and computational inference. It investigates how historical observations, traditional Chinese calendrical and cosmological rules, and explicit relationships can be translated into auditable computation, then used to analyze possible developments and risks.

A forecast in this framework is a conditional judgment about a future state based on available evidence and applicable rules. Given defined initial conditions and validated rules, the approach supports reasoning about possible future pathways and comparing alternative outcomes. The released prototypes already demonstrate bounded rule-driven transitions, including calendrical boundary changes and simulated information-state changes. Some outcomes are directly calculable from well-defined rules; others depend on incomplete observations, competing influences or uncertain conditions. The value lies in identifying those conditions, calculating alternatives, updating judgments when evidence changes and measuring outcomes against the appropriate reference.

## 2. Functional research scope

The project is designed for functions including, but not limited to, conditional prediction, multidimensional inference, scenario simulation, rule-based computation, strategy analysis, risk identification, historical comparison and evidence-aware information management.

A useful analogy is chess: possible continuations of a position depend on its observed state, legal moves, the choices available to both players and evidence about their likely responses. By calculating branches and evaluating alternatives, a player can prepare for what may happen without knowing every future move. The same general approach can be applied to a constructed world with explicit rules and initial conditions, where different decisions lead to different possible timelines.

### Application domains

These are research directions. The first planned empirical question concerns [evening star visibility and next-day cloud cover](temporal-evaluation.md#3-first-planned-study). It has no measured result yet.

| Domain | Intended research uses |
|---|---|
| Historical time and astronomy | Calendar systems, solar-term boundaries, traditional astronomical arithmetic, and historical observations of celestial objects and star systems |
| Environmental history and geography | Selected historical weather, climate, seasons and natural-disaster records; chronological comparison of human geography (settlement, land use, population and cultural context) and physical geography (landforms, rivers, coastlines and environmental conditions), where records support it |
| Conditional prediction and risk analysis | Evaluate rules against independent outcomes; compare alternatives and baselines; identify applicable conditions and uncertainty |
| Creative simulation | Games, scripted narratives, traditional storytelling, novels and worldbuilding; rule-driven plots, alternative futures and multiple simulated timelines |
| Reproducible computation | Evidence-aware agent composition, source lineage, versioned calculations and actual result receipt |

The historical environmental and astronomical subjects are framed as observation, record organization and comparison. Forecasting within a real-world domain requires independent empirical qualification; within a constructed world the rules can instead define the simulated outcomes. Both uses share the same evidence-aware approach, while their validation standards differ.

## 3. Research architecture

The research separates the following layers so that evidence, calculations and downstream use are not conflated:

| Layer | Main function | Present public evidence |
|---|---|---|
| Sources and observations | Identify the record, origin, version, date and uncertainty | Named synthetic source identities and selected reference vectors |
| Temporal and spatial context | Resolve calendar, timestamp, geographic frame, edition and boundary policy | Bounded calendrical arithmetic and supplied term instants |
| Rule representation | Define inputs, applicability, transformation, version and rejection behavior | Deterministic composition and calendrical functions |
| Calculation and composition | Produce and transfer a traceable result to a named consumer | Synthetic A → Formula Kernel → B path |
| Information lifecycle | Preserve revisions, prior observations, access rules, disclosure and replay | Separate in-memory simulator and 12 historical cases |
| Scenario and outcome evaluation | Compare conditional predictions with independent outcomes and ordinary baselines | Proposed temporal evaluation protocol; empirical qualification pending |

These layers organize the current research questions. The [earlier H003 design](rule-inference-validation.md#purpose) grouped responsibilities differently, including a narrative layer. The [connection diagram](evidence-map.md#what-connects-today) shows the actual calls in the public preview.

## 4. Evidence and evaluation

Alongside the [rule-path evaluator](../rule_validation.py), the public MIT preview contains three historically exercised Python prototypes, associated tests, selected reference vectors and source digests. Historical validation records show 9/9 composition tests, 12/12 lifecycle cases, and 14/14 calendrical REV02 tests in each normal and optimized mode. The first calendrical failure remains documented.

- [Validation history](validation.md)
- [35-case catalog](case-catalog.csv)
- [Trace a calendar reference through the tests](reference-sources.md) · [Machine-readable inventory](reference-inventory.json)
- [Source manifest](../SOURCE_MANIFEST.json)

The [temporal evaluation protocol](temporal-evaluation.md) describes separating information available at a defined time from outcomes revealed later. Independent reference data, frozen expectations, counterexamples, suitable baselines and explicit uncertainty are central to evaluation. Arithmetic correctness, fidelity to a historical source, empirical prediction performance and operational consumption are distinct questions.

Current evidence is bounded to the released components and their respective fixtures. Broader modules and data remain in the owner's independently maintained research archive. Further releases require source rights and scope review.

---

# 中文研究总览

[能力与证据对照](evidence-map.md) · [复核十项规则判定](public-rule-cases.md) · [手算零点换日](calendar-boundary.md) · [追溯历算参考数据](reference-sources.md)

[公开路线图与待验证方向](roadmap.md) · [从逐步记录到展签判断](exhibit-label.md)

### 先复现一次条件推演

一支商队计划渡河赶集。只改变第三步的渡口通行条件，看看第四步是否还会执行。在完整仓库根目录下运行以下命令，需要 Python 3.10 或更高版本。

```sh
python3 -B -m examples.compare_conditions examples/fixtures/crossing.json ferry-clearance
```

| 通行条件 | 结果 | 已计算步数 | 最终候选 |
| --- | --- | --- | --- |
| 已批准 | COMPLETE | 4/4 | SUPPORTED |
| 缺少条件 | BLOCKED | 3/4 | 无 |
| 记录冲突 | CONFLICT | 3/4 | 无 |

第二步没有绕行报告，按规则保留原路线。第三步若缺少必要条件或出现冲突，推演就会停止。先前的路线仍可在轨迹中查看，系统不会据此认定商队已经到达集市。若输出中的 `step_visited` 为 `no`，说明路径更早就停止了，不能把结果归因于渡口条件。

可替换[合成输入](../examples/fixtures/crossing.json)和步骤 ID 来比较自己的路径。[接口说明](rule-path-validator.md)列出了允许的字段、返回值与退出码。[回归测试](../tests/test_compare_conditions.py)可核对上述三种结果和更早停止的情形。

[另一组回归样例](../examples/fixtures/path.expected.json)会同时得到 `MATCH` 和 `BLOCKED`。前者表示实际输出符合预期，后者表示路径按规则停止。调用方要分别检查两项，避免把测试通过当成行动许可。

## 一、研究定位

NPS是一项以事实观察、规律归纳和计算推演为基础的独立研究。它将传统中国历法、天文与宇宙观中的历史记录、规则及事物之间的关系转化为可计算、可追溯、可检验的模型，以已掌握的信息推演未来可能发生的情况，并为风险识别和策略分析提供参考。

这一理念类似下棋：根据当前局面、行棋规则、对手可能的选择以及已观察到的行为，推演不同路径及其后续影响。在明确初始条件与已验证规则的范围内，可计算尚未发生的可能路径，并比较不同发展结果。公开原型已经在历算边界变化、模拟信息状态转换等限定案例中验证了规则驱动的计算能力。世界数据具有多样性，有些结果可直接按规则推导，有些则受信息缺失、多重因素和不确定条件影响，需要按具体领域验证。

## 二、功能与应用范围

以下领域按研究方向列示。首个拟开展的现实评估聚焦[夜间可见星数与次日正午云量](temporal-evaluation.md#3-first-planned-study)，尚无实测预测结果。

NPS的研究功能包括但不限于条件性预测、多维度推演、规则计算、策略分析、风险识别、历史对照及证据化信息管理。未来推演不限于现实世界，也可用于依据设定规则运行的虚构世界。

| 应用领域 | 研究内容 |
|---|---|
| 古代天文与历算 | 历法、节气、传统天文算术、天体及星系的历史观察记录 |
| 环境历史与地理演化 | 部分历史天气、季节、气候、自然灾害记录；人文地理中的聚落、土地利用、人口和文化环境变化；自然地理中的地貌、水系、海岸线等演化 |
| 预测与风险分析 | 基于已知事实和规律形成条件性判断，对照实际结果，分析风险和不同可能路径 |
| 游戏与创作模拟 | 游戏规则、话本剧情、小说、虚构世界构建及多重世界线模拟，根据初始状态和不同选择推演后续发展 |
| 计算与信息系统 | 规则组合、历算接口、数据版本、信息生命周期、来源追溯及结果接收与验证 |

历史天文、天气、气候、自然灾害和地理变化以可核验的观察记录、时序整理及历史对照为研究材料；现实世界的预测价值应通过独立观测验证。虚构世界的推演则依据预先设定的规则和初始条件，两者使用不同的评价依据。

## 三、研究结构

NPS将研究分为来源与观察、时间与空间基准、规则表示、计算组合、信息生命周期、场景推演与结果评价六个层次。各层应分别记录输入、约束、版本、结果和接收证据。[早期 H003 设计](rule-inference-validation.md#purpose)按另一组职责分层，包含叙事设计。当前公开代码的连接情况见[组件图](evidence-map.md#what-connects-today)。

## 四、公开成果与验证

除[规则路径校验器](../rule_validation.py)外，MIT 开放预览还提供组合计算引擎、信息生命周期模拟系统和传统天文历算三个独立原型。已有历史测试记录分别为9/9、12/12以及历算REV02普通与优化模式各14/14；首轮失败保留。[历史 H003 的 35 个规则案例](rule-inference-validation.md)与上述三个公开原型合计的 35 项分别计量。公开的[35项测试目录](case-catalog.csv)、[参考数据索引](reference-inventory.json)和[源件摘要](../SOURCE_MANIFEST.json)支持复查具体证据，而不以工程案例数量替代现实预测准确率。

拟议的[时间隔离与独立验证方案](temporal-evaluation.md)将用于后续研究，区分当前公开代码已覆盖的功能、待验证能力和各自适用范围。完整研究资料由所有者独立保管，公开范围遵循原件权利和授权。
