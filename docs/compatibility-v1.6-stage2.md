# V1.6-RC1 第二阶段：独立部署与跨平台兼容

候选版本，不是正式发行。第一阶段的共同契约、路由、20项技能定义仍是唯一源文件；第二阶段只处理分发与加载，不修改科学职责及验收规则。

## 1. 构建与验证

在仓库根目录执行（需 Python 3.9+，无额外 Python 包）：

```bash
python scripts/build_skill_packages.py build --out dist/rs-stage2
python scripts/build_skill_packages.py verify --out dist/rs-stage2
python tests/test_skill_packages.py
python tests/test_codex_discovery.py
```

构建输出 `skills/<name>/SKILL.md`、本地 `references/`、`manifest.json`、独立 `zip/<name>.zip` 及总清单 `manifest.json`。每个 ZIP 只有一个技能根目录；非入口技能仅作参考文档，不嵌套注册。依赖按当前文档链接及路径引用传递收集；历史验收链接保留为第一阶段固定提交的远程追溯链接，不是运行必需资源。共用契约/路由按包复制，不能独立改动副本；升级须从同一源版本重建。当前包不含付费文献、私有数据、计算软件或外部检索权限。缺少必要资料时遵循契约的降级和 BLOCKED/NOT_RUN 规则。

## 2. Codex

在实际研究项目根目录安装，或明确选择用户级路径（不要在两个作用域重复安装同名技能）。

```bash
python scripts/build_skill_packages.py deploy --out dist/rs-stage2 --target .agents/skills
# 可选：只部署单个技能
python scripts/build_skill_packages.py deploy --out dist/rs-stage2 --target .agents/skills --skill citation-verification
# 可选：用户级安装
python scripts/build_skill_packages.py deploy --out dist/rs-stage2 --target "$HOME/.agents/skills"
```

以上示例假设在技能仓库根目录执行；若部署到其他科研项目，将 --target 指定为该项目的绝对路径。Windows PowerShell 可使用 python 和 "$HOME/.agents/skills"。目标存在且内容不同则拒绝覆盖；相同内容可重复部署。更新前由用户备份/迁移旧技能，再部署新版本。CLI/IDE 启动后确认技能列表，显式输入 `$citation-verification` 并给出研究任务；可通过自然语言触发匹配，但不能保证隐式调用。安装/真实调用是不同测试层。

## 3. ChatGPT

- 若账号/工作区支持原生 Skills，打开该功能并尝试上传单技能 ZIP（若界面不接受 ZIP，按界面支持格式处理）。确认显示的名称、说明、资源和版本，再显式选择技能。当前未验证实际上传格式、安装权限、自动触发或原生运行，不承诺所有账号支持。
- 不支持原生技能时：将单包解压，提供入口 SKILL.md、references 内实际需要的契约、路由、模板/专项文档；要求助手逐项读取后执行。手工读取不等于原生注册，不能假定上传 ZIP 后自动解压或所有文件自动进入上下文。
- GitHub 已连接时也可明确指定仓库、候选分支、主责技能及现行契约/路由路径，要求先读再执行。GitHub 连接不是技能安装器，也不保证主动触发。
- 同一会话不要同时加载不同 suite_version；引用其他技能只代表路由建议，若未安装/不可读，应提示而非伪造协同执行。

## 4. 平台官方依据与验收

- [Codex Agent Skills](https://developers.openai.com/codex/skills)
- [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Agent Skills specification](https://agentskills.io/specification)
- [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

实际结果和未执行项目见 [第二阶段验证记录](validation-v1.6-rc1-stage2.md)。不以 Markdown 规则走查、文件可访问、CLI 枚举或人工读取替代原生模型执行。
