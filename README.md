# Research-Skills

科研通用技能库 V1.1（2026-11-30，RS-S02）。面向工程科学与学术写作。

## 技能目录
| ID | SKILL | 功能 |
|---|---|---|
| RS-01 | [literature-review](skills/literature-review/SKILL.md) | 文献综述 |
| RS-02 | [citation-verification](skills/citation-verification/SKILL.md) | 引证核验与证据锁定 |
| RS-03 | [manuscript-review](skills/manuscript-review/SKILL.md) | 模拟审稿 |
| RS-04 | [redundancy-check](skills/redundancy-check/SKILL.md) | 去冗余 |
| RS-05 | [academic-writing](skills/academic-writing/SKILL.md) | 学术写作 |
| RS-06 | [research-handover](skills/research-handover/SKILL.md) | 科研交接 |
| RS-07 | [scientific-figure-review](skills/scientific-figure-review/SKILL.md) | 科研图件审查 |
| RS-08 | [journal-selection](skills/journal-selection/SKILL.md) | 期刊筛选 |
| RS-09 | [mathematical-verification](skills/mathematical-verification/SKILL.md) | 数学及动力学核查 |
| RS-10 | [manuscript-consistency](skills/manuscript-consistency/SKILL.md) | 全文一致性与回归 |

## 使用方式
先读取[共用工作流与权限契约](docs/workflow-v1.1.md)、[记录模板](templates/records.md)，再按任务加载指定 SKILL.md；默认只读审查，修改需授权并使用副本。不需要原生安装、API 密钥或第三方脚本。GitHub 文件是操作规程，不自动运行。

综述主线：G0 固定版本/RS-03 初审 → G1 RS-02 证据锁定 → G2 RS-04 去冗余台账 → G3 RS-05 授权重构 → G4 RS-02/10 回归 → G5 RS-03 复审、RS-06 归档。RS-01 补检、RS-07 图件、RS-09 数学按需介入；RS-08 选刊可前置。没有修改授权时止于建议。

## 质量与版本
[来源审查 V1.0](docs/source-audit.md) · [变更日志](docs/changelog.md) · [验收样例](tests/acceptance-cases.md)。规则走查不等于真实论文验证；实际执行必须报告覆盖范围和 PASS/FAIL/BLOCKED/NOT_RUN/NA。旧版本由 Git 历史保留。V1.1 是通用规程的独立重构，不代表上游项目背书。

## 保密
公开仓库仅存通用方法、模板、合成样例，不上传未发表研究资料、稿件、专利、私有文献、凭证。使用者负责科研复核与最终提交。
