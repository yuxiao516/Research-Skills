# 第二阶段兼容性验证记录（2026-12-18）

测试对象：基于第一阶段候选提交 ca3a61d768511b1a20613d8939d9398974f0346c 生成的第二阶段候选。使用真实临时目录、真实生成的 ZIP 与实际 CLI，不是仅规则走查。

| 测试层 | 结果 | 证据与限制 |
|---|---|---|
| 独立构建、解压与入口完整性 | PASS | 20/20，每包独立解压并与构建目录逐字节比较 |
| 依赖路径与哈希 | PASS | 437处本地链接引用验证，无越界或缺失；含必需契约及路由 |
| 重复构建 | PASS | 两次构建结果逐字节一致 |
| 安装与重复安装 | PASS | 20项批量安装、重复安装、单技能安装 |
| 故障注入 | PASS | 5/5：缺失契约、越界链接（重算清单）、内容篡改、目标自定义内容、构建目标已存在，均拒绝 |
| Codex 真实 CLI 技能发现 | PASS | codex-cli 0.172.0-alpha.2，app-server skills/list，仓库级20/20、子目录继承20/20、隔离用户级20/20，检查名称、路径、scope、enabled |
| Codex 显式模型调用 | BLOCKED | 实际尝试 codex exec --ephemeral --sandbox read-only 显式调用 $citation-verification；退出码1，初始化 app-server 时 Read-only file system (os error 30)，未进入模型执行 |
| Codex 隐式模型调用/科学行为 | NOT_RUN | 未建立模型会话，不得以发现成功替代 |
| ChatGPT 手动读取单包并执行合成任务 | PASS（限人工路径） | 实际解压并读取 citation-verification 的入口、契约、路由；用户仅要求核验虚构 DOI、题名未知、禁用联网和改稿：RS-02 主责、L1/VERIFY；来源未访问、支持关系未判断、身份核验 BLOCKED；不调用 RS-20、不编辑、不生成证据。由同一实施助手执行与记录，非独立盲评 |
| ChatGPT 原生技能安装、显式/隐式调用 | NOT_RUN | 当前未访问具备原生 Skills 权限的界面，账号适用性未核实 |
| 科学实战、用户验收及独立复核 | NOT_RUN | 本阶段不声称已完成 |

复现命令：`python tests/test_skill_packages.py`、`python tests/test_codex_discovery.py`。前者执行真实文件/故障测试；后者调用真实 CLI 而非模拟响应。CLI 若不可用或能力不匹配，应报告 BLOCKED 而非 PASS。测试不得泄露科研原始数据或服务凭证。

总判定：PARTIAL。分发结构及真实 Codex 发现已验证；跨平台原生模型调用尚不能验收为通过。不得因此合并主分支。
