# RS-S01 来源审查与选择记录
日期：2026-11-30。范围：学术综述、引证核验、科学审稿、精简和写作。仅存公开通用方法，不存未发表稿件。
## 已核查的上游文件
以下 SHA 是读取时的文件 blob SHA，而非提交 SHA；main 链接随上游变化。许可证已读取原文。V1.0 为独立撰写的中文操作规程，借鉴公开工作方法，不复制上游文件或脚本。
| 来源及文件 | 版本/文件 SHA | 许可证 | 取舍 |
|---|---|---|---|
| [K-Dense literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) | 1.11 / 5178dce6419cee412155e7b9dd523d5b2ef703f5 | MIT | 借鉴检索日志、证据综合；不强制 PRISMA 或外部服务 |
| [K-Dense scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-writing/SKILL.md) | 2.3 / 446993fcd4716ae54ab74bc2a91e3bc5af5235c7 | MIT | 保留科学语义与引证约束 |
| [K-Dense peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) | 2.4 / d4f3c3e3b5c19fec2518d569ded7e37ac96a964b | MIT | 借鉴证据审查与授权边界，不冒充正式审稿 |
| [K-Dense citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) | 2.3 / b63b589d4d423969a63e032e62c2b74969147c1c | MIT | 元数据与实质证据分开，不假定 API 可用 |
| [DELONG-L over-defensive-writing](https://github.com/DELONG-L/Academic-Paper-Skills/blob/main/paper-writing/references/over-defensive-writing.md) | 58c2338f6f40962baa3e1db8eb9389967a2a00e9 | MIT | 区分必要限制和重复防御 |
| [WenyuChiou paper-review](https://github.com/WenyuChiou/academic-writing-skills/blob/main/skills/paper-review/SKILL.md) | 1e529e177e7db79a02ffbd07ba94425dfeda0551 | MIT | 借鉴阶段审查、禁止未授权改稿 |
## 许可证链接
- [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/LICENSE.md) blob eb246475fd5a66b9bb56176f3a718984632dd98d
- [DELONG-L](https://github.com/DELONG-L/Academic-Paper-Skills/blob/main/LICENSE) blob 868268e4005c31e0734fc705bd98e3a607e76123
- [WenyuChiou](https://github.com/WenyuChiou/academic-writing-skills/blob/main/LICENSE) blob c71119323e8397ed3307004e4ecce4f0dca92908
- [CaseCoding](https://github.com/CaseCoding/academic-writing-skill/blob/main/LICENSE) blob c3a76ca82407fdded46560f15d84be5da71e7928
## 候选和排除
CaseCoding：许可证已读取，references/prose-quality.md 在预期路径返回404，暂不采纳该模块。felixschrimpff、cLin-c、2XUID：搜索发现，未完成源文件和许可证复核，候选。重复镜像不计作独立方法；临床专用流程、强制 AI 图、需要额外密钥的工具及未经审计的脚本不纳入。
## 审查限制
本轮核查入口文件及相关规则，不等于全部依赖、脚本、许可证兼容性或科学性能的全面审计。未做独立盲测。后续复制上游代码或实质文本时须保留原许可证、署名并复核依赖。更新须记录来源、版本和变更原因。
