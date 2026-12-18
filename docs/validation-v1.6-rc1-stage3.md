# V1.6-RC1 第三阶段：科研实战与协同验收

基线：第二阶段候选提交 64f37f3d32c4b0bc3a817908146ee2ffa7bd827a；日期2026-12-18。20项技能定义、共同契约、路由与打包脚本不改；本阶段新增可复现科研验收包，不将结果变成新科研定理，不合并主分支。

## 1. 验收边界与证据
[预设协议](../tests/stage3/protocol.md) · [实际计算脚本](../tests/stage3/run_benchmark.py) · [全部70行参数/工况结果](../tests/stage3/results/runs.csv) · [实际数值检查JSON](../tests/stage3/results/summary.json) · [能量补充核查](../tests/stage3/results/energy_supplement.json) · [手工协同记录](../tests/stage3/manual_cases.md) · [图件绘制代码](../tests/stage3/plot_results.py)。所有算例、文本均为合成或公共文献的有限阅读记录；同一实施助手自检，不是独立盲评/原生技能执行。

## 2. 逐技能限定任务（不是全能力或平台原生验收）
| ID | 有限验收对象 | 状态 | 证据/限制 |
|---|---|---|---|
| RS-01 | 定向检索与两来源条件综合 | PASS | A；实际网页检索与读取，不是系统综述 |
| RS-02 | 访问/支持区别、科学边界、回归 | PASS | A/C；合成DOI身份BLOCKED，不伪造 |
| RS-03 | 合成片段审查及反例 | PASS | C/I01，源稿不覆盖，非同行评审 |
| RS-04 | 跨句重复信息删除 | PASS | C/I03 |
| RS-05 | 一次修订合成段落 | PASS | C/S1；不是实质论文全文 |
| RS-06 | 合成记录归档与恢复 | PASS | D及[复现记录](../tests/stage3/results/replay.txt)；同机新目录，CSV/JSON逐字节一致，不是跨机器 |
| RS-07 | 12行原始数据实际绘图和目视核查 | PASS | C、绘图代码；非工程绘图/期刊版面 |
| RS-08 | 官方单刊范围与政策初筛 | PASS | A；费用/作者指南/学校门槛未核 |
| RS-09 | 模型推导、解析/数值交叉核验 | PASS | B、N01–04，模型有效性未实测 |
| RS-10 | 合成稿实体与数值回归 | PASS | C/I08；全文排版未执行 |
| RS-11 | 删除假想防御，保留真实边界 | PASS | C/I05 |
| RS-12 | 无信息表达治理 | PASS | C/I06；非AI检测规避 |
| RS-13 | 分离内部记录与科学方法 | PASS | C/I04 |
| RS-14 | 行程、元件力、单位及术语 | PASS | C/I07；非完整专业词库或标准核查 |
| RS-15 | 提出可否证问题及替代解释 | PASS | B/Q1，原创性未知 |
| RS-16 | 参数化概念与传力、资源边界 | PASS | B；真实装配和器件能力BLOCKED |
| RS-17 | 机制对照、运行及故障注入 | PASS | N01–05/07，实际计算 |
| RS-18 | 有限代理约束、独立基准重调和留出验证 | PASS | N06；不是全局最优/整机可行 |
| RS-19 | 试验设计与可辨识性方案 | PASS | B；设备与许可缺失，实体实测BLOCKED |
| RS-20 | 完整相关样文参考集/出版状态准入 | BLOCKED | A；方法组织校准已实际执行；完整质量证据、出版状态未充分复核 |

有限任务汇总：20项中19 PASS、1 BLOCKED、0 FAIL、0 NOT_RUN（注意以上仅手工/计算限定任务，不是原生技能测试，不能充当20项全能力通过率）。RS-02/08/16/19的未核实子任务另列；涉及实际研究成果的准入仍BLOCKED。文本案例为探索性实施者自检，未预注册盲评；数值协议在运行前写定。

## 3. 数值实测结果
Python 3.12.16、NumPy 2.3.5、SciPy 1.17.0，DOP853、独立RK4、线性矩阵指数；实际70行（12对照、54训练、4留出）。全部七项程序检查通过；另运行[独立结果表实现](../tests/stage3/audit_results.py)，检查70个工况键、约束状态、训练最优与留出绑定、三项交互，实际输出见[审计日志](../tests/stage3/results/table_audit.txt)。同一作者独立代码，不是独立评估者。N03初版程序归一化以净输入能量（外力功减耗散）的最大绝对值为分母，和协议要求的外力做功分母不完全一致；保留原始3.9077371e-12，另用增广外力功积分补测5.2425492e-13，通过同一阈值1e-7。补测不能冒称原程序没有差异。
| 检查 | 数值 | 状态 |
|---|---|---|
| N01 坐标表示等价最大相对误差 | 3.777e-15 | PASS |
| N02 线性矩阵指数对照 | 6.299e-13 | PASS |
| N03 能量平衡（外力功补测） | 5.243e-13 | PASS |
| N04 独立RK4细步长 RMS误差 | 1.159e-7 | PASS |
| N05 2x2交互，各频点4组 | 12/12实际完备 | PASS |
| N06 两类独立网格优化与留出 | 54+4行 | PASS |
| N07 缺失、重复、NaN、伪可行性 | 4/4拦截 | PASS |

线性训练最好最坏RMS 6.382 mm；硬化7.776 mm（较线性高21.85%），留出10.799 vs 10.528 mm（较线性低2.51%）。留出同时改变频率与激励幅值，不能把差值仅归于某一因素；代理行程/元件力满足不代表整机安全。研究假设仅获有限数值观察；不存在非线性普遍优势证明。

## 4. 回归与平台实测
| 验收项 | 状态 | 实际范围 |
|---|---|---|
| 第一阶段治理回归 | PASS | 20技能元数据与历史文件保留；旧116情境仅计数/规则覆盖，不是行为测试 |
| 第二阶段独立打包回归 | PASS | 20/20、437处包内本地链接、重复/单项部署；5/5故障拦截 |
| Codex app-server真实发现 | PASS | 0.172.0-alpha.2；项目、子目录继承、隔离用户各20/20 |
| Codex 显式模型调用 | BLOCKED | 真实命令 codex exec --ephemeral --sandbox read-only --json；单包部署后合成DOI提示；退出1，初始化报 Read-only file system (os error 30)，事件0行；没有模型输出 |
| Codex 隐式触发/跨平台同题行为对照 | NOT_RUN | 未建立模型会话 |
| ChatGPT 手动读取/科研协同 | PASS | 此页有限实战记录；同一实施者，不是自动原生调用 |
| ChatGPT 原生安装/显式/隐式触发 | NOT_RUN | 未取得原生技能界面与安装权限验证；未改账号设置 |
| 完整真实论文/真实样机/实验加载/独立盲评 | NOT_RUN | 没有获授权数据、设备或者独立评估者 |
| 工程应用准入 | BLOCKED | 具体包络、BOM、导向反力、设备负载、寿命、安全批准未知 |

总判定 PARTIAL。继续完善真实原生调用、实际研究/论文盲评及实体可行性（如适用）；不得用候选分支提交替代发布批准。第三阶段没有修改规则文本；当前缺项主要是平台环境和样本覆盖，避免无证据修改科研技能。

## 5. 复现
安装依赖 NumPy、SciPy；图件需 Matplotlib。不要覆盖已归档结果。
```bash
python tests/stage3/run_benchmark.py --out /tmp/rs-stage3-new
python tests/stage3/check_input_energy.py
python tests/stage3/audit_results.py /tmp/rs-stage3-new
python tests/stage3/plot_results.py --csv /tmp/rs-stage3-new/runs.csv --out /tmp/rs-stage3-plot.png
python tests/test_skill_packages.py
python tests/test_codex_discovery.py
```
Windows 路径使用自选新目录。测试只用公开合成参数，不包含原稿、科研原始数据或凭证。
