# Research-Skills

科研通用技能库 V1.6-RC1 第三阶段候选（2026-12-18）。继承V1.5正式基线，保留20项技能名称、编号和科学内容版本，仅统一治理、路由、授权和验收。尚未正式发布；第二阶段实现独立打包与部署，第三阶段完成合成科研实战及部分人工协同验收，实际原生模型调用仍未完成验收。各技能 metadata.version 保留原模块科学内容版本；suite_version 表示本次治理适配版本。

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

## 现行调用入口
1. 读取唯一[现行共用契约](docs/contract-v1.6.md)与[任务路由](docs/routing-v1.6.md)，确定任务目标、权限、执行范围、L1/L2/L3深度及一个主责技能。
2. 读取所需 SKILL，按实际需要调用协同技能及[记录模板](templates/records.md)，不得为简单任务加载全库或重复审查。
3. 专项流程按任务加载：[论文对标及质量控制](docs/manuscript-workflow-v1.6.md) · [学术表达](docs/academic-expression-workflow-v1.6.md) · [原创研究](docs/original-research-workflow-v1.6.md)。沿U0–U5按需执行；既有G/B编号仅用于追溯。
4. 科学真实性、必要证据边界、授权与保密优先。实际计算与对外操作权限分开；单项验收用PASS/FAIL/BLOCKED/NOT_RUN/NA，PARTIAL仅汇总。无资源时明确范围限制；不假称自动安装或完整调用。

## 独立部署与跨平台调用
[第二阶段部署指南](docs/compatibility-v1.6-stage2.md) · [实际兼容性验证](docs/validation-v1.6-rc1-stage2.md)。

## 第三阶段科研实战
[实际科研实战及协同验证记录](docs/validation-v1.6-rc1-stage3.md) · [预设数值协议](tests/stage3/protocol.md)。合成计算与公开来源读取不等于独立同行盲评或实体试验。

## 版本与验证
[第一阶段候选验收](docs/validation-v1.6-rc1.md) · [新增规则验收情境](tests/governance-v1.6-cases.md)。V1.1–V1.5流程和旧验收记录仅作历史证据，不作为当前治理入口。
[变更日志](docs/changelog.md) · [来源审查](docs/source-audit.md) · [合成验收用例](tests/acceptance-cases.md)。V1.1 的[历史工作流](docs/workflow-v1.1.md)仅用于历史参考；配套旧版文件可在 Git 历史恢复。V1.3 专项：[来源与采用边界](docs/academic-expression-sources.md) · [术语校准卡](docs/civil-style-reference.md) · [合成验收用例](tests/academic-expression-cases.md) · [发布验收](docs/release-v1.3.md)。此前真实稿件已进行试改及执行者回归核查，未进行独立盲评；真实记录不公开。规则走查不等于自动测试或正式同行评审。本仓库不自动安装为 ChatGPT 原生技能。

V1.4 专项：[方法与来源](docs/original-research-sources.md) · [28项合成规则用例](tests/original-research-cases.md) · [验证范围](docs/original-research-validation.md)。既有私有试算与检查器故障注入已执行；完整工程优化、实体试验及独立盲评未完成，不以规则覆盖代替实战。私有模型及数据不公开。

## 保密
公开仓库仅存通用规程、模板、公开来源、合成用例。不上传未发表的论文、专利、数据、私有文献及凭证。科研作者负责复核并批准提交。
