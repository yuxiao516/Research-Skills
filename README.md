# Research-Skills

科研通用技能库 V1.3（2026-12-01，RS-S15-00R）。面向工程科学研究和学术写作。继承 V1.2 十项通用技能，新增四项学术表达技能，共十四项；科学真实性优先，按任务规模减负。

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

## 调用
先读取[共用契约与分级工作流](docs/workflow-v1.2.md)，按任务加载相关 SKILL，按需使用[记录模板](templates/records.md)。
- L1 快速：局部文本、单一问题，直接给结果及必要依据。
- L2 标准：章节或专项研究，记录主要发现、重要变更及证据缺口。
- L3 深度：全文、核心模型、投稿终审或正式交接，完成必要的证据基线及回归验收。
深度由任务范围和风险决定；与 REVIEW/VERIFY/EDIT/RELEASE 权限独立。只读审查不改原稿；批量授权内可修改副本并集中报告；实质科学变更另行标记确认。

学术表达专项：再读取 [V1.3 学术表达共用流程](docs/academic-expression-workflow-v1.3.md)，按问题选择 RS-11–14；RS-04 主责跨段冗余，RS-05 负责授权重构，RS-02/10 负责证据及一致性回归。一次综合修订，不作四遍全文重写。防御性写作、去模板化、内部语言和专业术语均优先使用此入口。冻结内容及作者授权范围不得自动扩大。

## 科研质量
MUST 保护真实性、科学逻辑、必要证据限定、授权和保密；SHOULD/MAY 按范围与风险使用。锁定已核证据而不是原稿观点。允许删除独有但低价值的内容，也鼓励有证据的新综合。不要把台账完整度等同科研质量。
L3 综述：G0 固定版本 → G1 核心证据 → G2 内容价值及冗余 → G3 授权重构 → G4 回归核验 → G5 复审归档。L1/L2 只做必要子步骤。RS-02 主责实质核证，RS-10 主责一致性，复用记录，不重复造表。

## 版本与验证
[变更日志](docs/changelog.md) · [来源审查](docs/source-audit.md) · [合成验收用例](tests/acceptance-cases.md)。V1.1 的[历史工作流](docs/workflow-v1.1.md)仅用于历史参考；配套旧版文件可在 Git 历史恢复。V1.3 专项：[来源与采用边界](docs/academic-expression-sources.md) · [术语校准卡](docs/civil-style-reference.md) · [合成验收用例](tests/academic-expression-cases.md) · [发布验收](docs/release-v1.3.md)。此前真实稿件已进行试改及执行者回归核查，未进行独立盲评；真实记录不公开。规则走查不等于自动测试或正式同行评审。本仓库不自动安装为 ChatGPT 原生技能。

## 保密
公开仓库仅存通用规程、模板、公开来源、合成用例。不上传未发表的论文、专利、数据、私有文献及凭证。科研作者负责复核并批准提交。
