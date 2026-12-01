# V1.4 方法及开源来源审查
查阅日期2026-12-01；均为只读来源。以下规则由本库重新编写，未复制第三方脚本、模板、依赖或大段规则。未对上游所有子文件/安全/运行测试进行审计。开源许可不是科研准确性证明。外部网页访问为当前可见main/文档，不声称已锁定其上游提交；本库变更基线另行锁定。

|来源（实际阅读范围）|提取的适用方法|取舍与边界|
|---|---|---|
|[K-Dense hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md)，元数据及观察/候选/竞争解释/检索范围段|科学问题从证据出发、竞争解释、探索与确认分离|MIT；不照搬临床PICO及人群因果术语，转为工程状态、工况、物理机制|
|[K-Dense scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-brainstorming/SKILL.md)，元数据及范围、生成和筛选段|先分开生成和评估、避免锚定、真实约束及多解释|MIT；不模拟虚构多位独立专家，不用评分代替科学证据|
|[K-Dense experimental-design](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/experimental-design/SKILL.md)，元数据及设计选择段|预先设计、配对/分组、因素交互、实验单位|MIT；不搬用生物实验布局脚本；根据确定性/实体试验区别使用|
|[K-Dense LICENSE](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/LICENSE.md)|仓库MIT，个别技能许可需分别确认|三项元数据均已查；本次独立编写，不分发上游文件|
|[Research-Equality RE-idea-generation](https://github.com/Research-Equality/RE-idea-generation) 与 [RE-experiment](https://github.com/Research-Equality/RE-experiment)，README流程/产物与路由|发现另一类研究执行架构|仅作候选比较，未读取全部技能及许可，未引入规则或代码；较多必经节点不符合本次减负目标|
|[NASA 4.4 Design Solution Definition](https://www.nasa.gov/reference/4-4-design-solution-definition/)，功能/备选设计及trade study段|先功能、替代实现、工程资源及风险、逐级设计|仅借通用方法，不将NASA航空航天要求作为建筑结构规范或认证|
|[NASA M&S Definitions](https://public.ksc.nasa.gov/mns/ms-definitions/)；[NASA-STD-7009B标准目录](https://standards.nasa.gov/standard/nasa/nasa-std-7009)|模型正确性核查与实体适用性验证分离、使用边界、数据来源|阅读网页定义和标准目录，未审标准PDF全文，不称满足该标准|
|[NIST DOE objectives](https://itl.nist.gov/div898/handbook/pri/section3/pri31.htm)；[DOE overview](https://www.itl.nist.gov/div898/handbook/pmd/section3/pmd31.htm)|目标驱动比较、筛选、优化|不把全部DOE方法强制用于小规模解析和确定性仿真|
|[NIST measurement characterization](https://www.itl.nist.gov/div898/handbook/mpc/section1/mpc11.htm)；[uncertainty budget](https://itl.nist.gov/div898/handbook/mpc/section5/mpc56.htm)|校准、重复性和测量误差|方法参考，不取代具体传感器/实验室安全与计量规范|
|[SciPy solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html)，events/max_step/tolerances段|事件可能漏检、步长/输出采样分离、容差|不直接套用示例程序，实际环境版本另记|
|[pymoo Feasibility First](https://pymoo.org/constraints/feas_first.html)|先判约束再比较推荐|不安装pymoo，不宣称任何算法全局最优；可保留不可行点的诊断价值|
|[Agent Skills specification](https://agentskills.io/specification)，目录与metadata段|目录与name/description基础格式|结构本地检查不等于宿主安装或跨客户端兼容测试|

DR-SK01R继承上述来源阅读与许可记录，未逐项重新审计上游；本轮修订独立编写。本次未引入任何上游执行工具、自动科研代理、爬虫或代码。公开部分不含私人研究、导师信息、模型参数或试算数据。
