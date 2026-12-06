# Research-Skills

科研通用技能库 V1.5（2026-12-06，RS-S20R-F正式版）。继承V1.4十九项技能，新增RS-20，共二十项；科学真实性优先，按任务规模减负。

## 技能目录
| ID | SKILL | 功能 |
|---|---|---|
| RS-01 | [literature-review](skills/literature-review/SKILL.md) | 文献综述与证据综合 |
| RS-02 | [citation-verification](skills/citation-verification/SKILL.md) | 引证核验与科学证据保护 |
| RS-03 | [manuscript-review](skills/manuscript-review/SKILL.md) | 模拟审稿与贡献判断 |
| RS-04 | [redundancy-check](skills/redundancy-check/SKILL.md) | 去冗余与内容价值判断 |
| RS-05 | [academic-writing](skills/academic-writing/SKILL.md) | 学术写作及新综合 |
| RS-06 | [research-handover](skills/research-handover/SKILL.md) | 分级科研记录及交接 |
| RS-07 | [scientific-figure-review](skills/scientific-figure-review/SKILL.md) | 科研图件与版面信息密度 |
| RS-08 | [journal-selection](skills/journal-selection/SKILL.md) | 期刊筛选及投稿适配 |
| RS-09 | [mathematical-verification](skills/mathematical-verification/SKILL.md) | 分级数学与动力学核查 |
| RS-10 | [manuscript-consistency](skills/manuscript-consistency/SKILL.md) | 全文一致性与回归 |
| RS-11 | [anti-defensive-academic-writing](skills/anti-defensive-academic-writing/SKILL.md) | 防御性表达及科学限定 |
| RS-12 | [academic-prose-humanizer](skills/academic-prose-humanizer/SKILL.md) | 学术表达自然化 |
| RS-13 | [manuscript-register-cleanup](skills/manuscript-register-cleanup/SKILL.md) | 正式论文语体与内部记录分离 |
| RS-14 | [civil-engineering-academic-style](skills/civil-engineering-academic-style/SKILL.md) | 土木工程与结构动力学术语文风 |
| RS-15 | [scientific-inquiry-and-theory](skills/scientific-inquiry-and-theory/SKILL.md) | 科学问题发现与原创理论发展 |
| RS-16 | [mechanism-configuration-design](skills/mechanism-configuration-design/SKILL.md) | 机构与构型设计 |
| RS-17 | [causal-computational-experiments](skills/causal-computational-experiments/SKILL.md) | 机制辨识与计算实验 |
| RS-18 | [constrained-engineering-optimization](skills/constrained-engineering-optimization/SKILL.md) | 工程约束优化 |
| RS-19 | [experimental-design-and-identification](skills/experimental-design-and-identification/SKILL.md) | 实体试验与系统辨识 |
| RS-20 | [high-quality-paper-benchmarking](skills/high-quality-paper-benchmarking/SKILL.md) | 高质量同类论文前置对标与标准校准 |

## 调用
先读取[共用契约与分级工作流](docs/workflow-v1.2.md)，按任务加载相关 SKILL，按需使用[记录模板](templates/records.md)。
- L1 快速：局部文本、单一问题，直接给结果及必要依据。
- L2 标准：章节或专项研究，记录主要发现、重要变更及证据缺口。
- L3 深度：全文、核心模型、投稿终审或正式交接，完成必要的证据基线及回归验收。
深度由任务范围和风险决定；与 REVIEW/VERIFY/EDIT/RELEASE 权限独立。只读审查不改原稿；批量授权内可修改副本并集中报告；实质科学变更另行标记确认。

论文任务默认前置：[V1.5论文对标及质量控制流程](docs/manuscript-benchmark-workflow-v1.5.md)，先RS-20选取或复用高质量同类论文，实际查阅相关内容，提取适用规则，再写作、修订、精简或审稿。纯机械修复、局部回归、非论文原创探索不强制新检索；缺访问如实披露。参照样文不替代原始证据和官方要求。按任务逐目标核对参考集覆盖及出版状态；B0可与科学基线核证交叉。参见[合成用例](tests/manuscript-benchmark-cases.md)与[发布验收](docs/manuscript-benchmark-validation-v1.5.md)。

学术表达专项：再读取 [V1.3 学术表达共用流程](docs/academic-expression-workflow-v1.3.md)，按问题选择 RS-11–14；RS-04 主责跨段冗余，RS-05 负责授权重构，RS-02/10 负责证据及一致性回归。一次综合修订，不作四遍全文重写。防御性写作、去模板化、内部语言和专业术语均优先使用此入口。冻结内容及作者授权范围不得自动扩大。

原创科研专项：读取 [V1.4 原创研究共用流程](docs/original-research-workflow-v1.4.md)，RS-15负责科学问题与理论发展，RS-16负责构型，RS-17负责机制辨识与计算，RS-18负责工程优化，RS-19负责试验。一个任务一个主责，按需要协同；RS-09核数学与动力学，RS-03只复用重大科学判断相关子模块，RS-10只复用版本和一致性子模块。探索性设计、初步优化与最终工程准入分层。不得强制五关全走或套用论文流程。

## 科研质量
MUST 保护真实性、科学逻辑、必要证据限定、授权和保密；SHOULD/MAY 按范围与风险使用。锁定已核证据而不是原稿观点。允许删除独有但低价值的内容，也鼓励有证据的新综合。不要把台账完整度等同科研质量。
L3 综述：G0 固定版本 → G1 核心证据 → G2 内容价值及冗余 → G3 授权重构 → G4 回归核验 → G5 复审归档。L1/L2 只做必要子步骤。RS-02 主责实质核证，RS-10 主责一致性，复用记录，不重复造表。

## 版本与验证
[变更日志](docs/changelog.md) · [来源审查](docs/source-audit.md) · [合成验收用例](tests/acceptance-cases.md)。V1.1 的[历史工作流](docs/workflow-v1.1.md)仅用于历史参考；配套旧版文件可在 Git 历史恢复。V1.3 专项：[来源与采用边界](docs/academic-expression-sources.md) · [术语校准卡](docs/civil-style-reference.md) · [合成验收用例](tests/academic-expression-cases.md) · [发布验收](docs/release-v1.3.md)。此前真实稿件已进行试改及执行者回归核查，未进行独立盲评；真实记录不公开。规则走查不等于自动测试或正式同行评审。本仓库不自动安装为 ChatGPT 原生技能。

V1.4 专项：[方法与来源](docs/original-research-sources.md) · [28项合成规则用例](tests/original-research-cases.md) · [验证范围](docs/original-research-validation.md)。既有私有试算与检查器故障注入已执行；完整工程优化、实体试验及独立盲评未完成，不以规则覆盖代替实战。私有模型及数据不公开。

## 保密
公开仓库仅存通用规程、模板、公开来源、合成用例。不上传未发表的论文、专利、数据、私有文献及凭证。科研作者负责复核并批准提交。
