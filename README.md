# Research-Skills

科研通用技能库 V1.0（2026-11-30，RS-S01）。面向工程科学研究及论文写作。

## 技能目录
| ID | 技能 | 主要用途 |
|---|---|---|
| RS-01 | [literature-review](skills/literature-review/SKILL.md) | 文献检索、综述及证据综合 |
| RS-02 | [citation-verification](skills/citation-verification/SKILL.md) | 题录及实质引证核验 |
| RS-03 | [manuscript-review](skills/manuscript-review/SKILL.md) | 模拟审稿 |
| RS-04 | [redundancy-check](skills/redundancy-check/SKILL.md) | 全文去冗余 |
| RS-05 | [academic-writing](skills/academic-writing/SKILL.md) | 中文精简及英文重构 |
| RS-06 | [research-handover](skills/research-handover/SKILL.md) | 科研交接 |

## 使用方法
在有权读取本仓库的助手中，明确要求先读取对应 SKILL.md，再按其流程处理授权材料。必要时组合多个技能。GitHub 中的文件不等于 ChatGPT 已安装的原生技能。无需运行上游脚本或提供 API 密钥。

综述修改顺序：manuscript-review → redundancy-check → academic-writing → citation-verification → manuscript-review（复核）→ research-handover。需要补检文献时调用 literature-review。

## 来源与验证
[来源审查与版本登记](docs/source-audit.md)；[最小验收样例](tests/acceptance-cases.md)。本库为独立编写的通用操作规程，不是上游代码镜像；不宣称已通过真实稿件盲测。使用者须复核科研结论。

## 保密
本仓库为公开仓库。不得存放未发表论文、专利交底、试验数据、私有文献或账号密钥。第三方脚本和依赖须另行审查后方可使用。

