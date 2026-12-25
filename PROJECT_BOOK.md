# P071 知界 AgentInfoBound｜项目书

**副标题：Agent 推理深度与信息复杂度边界的受控研究实验室**  
**工作论文标题：** *Disentangling Reasoning Depth and Information Complexity in the Capability Boundaries of AI Agents*  
**PROJECT_ID:** `P071`　**SLUG:** `agentinfobound`　**SPEC_VERSION:** `1.0.0`  
**日期：** 2026-11-29　**状态：** `SPEC_READY / R0_PASS / R1_PENDING / NOT_IMPLEMENTED`  
**归档：** `agent project auto/P071-agentinfobound/`　**许可证：** MIT  
**预算：** 0 现金；现有 CPU、本地优先、免费开源依赖  
**人员：** 单人研究负责人；0 名真人参与者  
**运行约束：** 核心实验不依赖 LLM；仅合成数据；无 GPU、收费 API 或云端推理

> **立项裁决：GO（仅授权进入 R1 新颖性审查）。** R0 指定核心论文及相关论文元数据已核对；这不是实验结果，也不代表 R1、R5 或论文发表门已经通过。当前新代码、训练和实验数量均为 0。

---

## 0. 决策摘要与范围

知界 AgentInfoBound 研究：在最大环境交互次数相同的条件下，Agent 面对的信息分支结构、有效信息量和组合依赖深度如何共同决定成功边界；并用有限 POMDP 的精确动态规划 Oracle 计算达到目标成功率所需的最少期望查询成本。

冻结范围：

1. 构造小型、有限、可穷举的部分可观测决策环境。
2. 分别控制任务依赖深度、隐藏状态数量、查询信息量、无关返回信息、查询分支数和最终动作分支数。
3. 用精确 belief-state 动态规划计算最优成功率、最优期望查询成本和成本—成功率 Pareto 前沿。
4. 比较随机策略、贪心信息增益、Oracle 示范 SFT、PPO 强化学习及精确 Oracle。
5. 固定交互预算，报告 PASS@(k,T)，同时单独报告 Token、CPU 时间、内存和查询成本。
6. R5 尝试至少一个本地开放权重语言模型外部验证，首选 Qwen3-0.6B；只用合成任务，不调用托管推理 API。
7. 若本地 LLM 无法在现有 CPU/内存条件下完成可复现验证，论文必须收缩为“受控 POMDP 策略学习”，不再将结论推广为 LLM Agent 能力结论。

非目标：

- 不构建通用 Agent benchmark 或通用 Agent 平台。
- 不注入工具故障、超时、错误返回、权限异常或恶意内容；工具严格遵守已声明观测模型。
- 不重复 Skeptic 的工具故障注入、协议代理或防护评测。
- 不使用真实用户、企业数据或真人参与者。
- 不训练大型语言模型；不依赖 GPU、收费 API、云端推理或运行时 LLM。
- 不提出新的通用 POMDP 求解器；不把信息增益、VOI、Fano 不等式或动态规划包装为原创定理。
- 不声称高预算 pass@k 证明模型全部可能能力。

## 1. 研究动机与问题

PASS@(k,T) 将独立采样次数 \(k\) 与每次执行的环境交互深度 \(T\) 分开，指出仅增加采样并不能替代多轮组合式工具使用。其论文报告部分顺序检索任务上的 RL 结果与简单任务不同；其局限包括单一 7B 基础模型、单一检索工具、10 段文本语料和 200 个训练问题。它为 P071 提供能力边界测量起点，但没有把每次工具调用携带的任务相关信息量与无关信息量作为独立、正交的受控变量。

第二篇核心论文使用 pass@k 边界识别、教师指导和课程强化学习改善推理能力。P071 不重复其课程训练算法，而是研究：当任务交互深度相同、隐藏答案难度相同，而查询返回的信息结构不同，RL 与 SFT 的差距如何变化。

通信工程的信道容量提供类比：相同通信次数或符号数量，不等于相同有效信息量。但 P071 不会把 Shannon channel capacity 直接等同于 Agent 能力；本研究使用任务相关互信息、Bayes 风险和精确查询成本建立操作性测量。

### 1.1 研究问题

- **RQ1：** 固定交互预算 \(T\) 与任务依赖深度 \(D\) 时，Oracle 计算的最优信息获取成本 \(C^*_\epsilon\) 是否能解释 Agent 成功率变化？
- **RQ2：** RL 相对 SFT、随机策略和贪心信息增益策略的优势，是否随 \(C^*_\epsilon\) 与 \(D\) 发生可重复变化？
- **RQ3：** 返回内容的原始熵或 Token 数是否会高估有效信息量？加入与目标答案独立的干扰载荷后，策略是否浪费交互预算？
- **RQ4：** 在未见查询编码结构、依赖组合结构和干扰分支配置上，策略能否保持性能？
- **RQ5：** 受控小策略模型上的规律，能否在至少一个本地开放权重语言模型上得到有限范围的外部验证？

### 1.2 可证伪假设

- **H1：** 固定 \(D,T,k\) 时，随着 \(C^*_\epsilon\) 增加，所有非 Oracle 策略的 PASS@(k,T) 总体下降。
- **H2：** RL 与 SFT 的性能差距不是常数；其与 \(\log(C^*_\epsilon)\) 及 \(D\) 存在可测交互。方向由实验决定；若无稳定交互，报告零结果。
- **H3：** 加入独立 nuisance payload 时，基于任务相关互信息的贪心策略应比仅最大化原始观测熵的策略更少浪费查询。
- **H4：** 控制 \(D\)、隐藏状态数、查询选项数和动作分支数后，\(C^*_\epsilon\) 对策略成功率仍具有额外解释力。
- **H5：** 未见 query codebook 或依赖组合结构会造成性能下降；下降幅度与训练结构覆盖程度及 Oracle 差距相关。
- **H6：** 若本地开放权重 LLM 能稳定执行合成工具任务，其性能也会随有效信息复杂度变化；结论只适用于被测模型、任务族和预算。

## 2. 文献核查与新颖性边界

### 2.1 R0 核心论文

| 编号 | arXiv ID | 官方标题 | 作者 | 首次提交日期 | R0 |
|---|---|---|---|---|---|
| CORE-A | `2604.14877` | Does RL Expand the Capability Boundary of LLM Agents? A PASS@(k,T) Analysis | Zhiyuan Zhai; Wenjing Yan; Xiaodan Shao; Xin Wang | 2026-04-16 | PASS |
| CORE-B | `2606.22317` | Curriculum Reinforcement Learning Can Incentivize Reasoning Capacity in LLMs Beyond the Base Model | Pengxiang Cai; Tianchen Fang; Xiaohan Li; Qingyuan Zeng; Guocong Li; Jintai Chen | 2026-06-21 | PASS |

两篇论文的 arXiv ID、标题、作者顺序和年份均已对照 arXiv 官方摘要页。BibTeX 依据核对后的元数据生成，见 `references.bib` 和 `REFERENCE_MANIFEST.json`。

### 2.2 直接近邻

| 先例 | 已有贡献 | P071 的边界 |
|---|---|---|
| Zhai et al. (2026), arXiv:2604.14877 | PASS@(k,T)，分析采样预算与交互深度；报告 RL 在部分组合式工具使用任务上的边界变化 | 不重新提出 PASS@(k,T)；研究固定 \(T\) 下可正交控制的信息结构与精确 Oracle 成本 |
| Cai et al. (2026), arXiv:2606.22317 | 边界识别、教师指导、课程 RL | 不重复其课程训练算法；研究信息获取成本与任务结构如何影响策略边界 |
| Laouar et al. (2026), arXiv:2604.01434 | POMDP 中自适应 Value of Information、观测分支剪枝、VOIMCP | 不提出新的 VOI 规划器；精确 DP 仅作为测量 Oracle |
| Fang et al. (2026), arXiv:2605.05701 | LLM 搜索 Agent 的工具调用与 Token 双预算控制，使用任务级 VOI | 不声称首次预算控制；本研究固定交互预算并控制隐藏状态、观测通道、无关载荷与依赖深度 |
| Flaspohler et al. (2020), NeurIPS | POMDP 中基于 VOI 的 belief-dependent macro-action | 不复制其 macro-action 算法或 regret 结果 |
| Veiga & Renoux (2023), ACM CSUR | Active sensing / information gathering 综述 | 承认主动感知是成熟领域；研究对象限定为 Agent 能力边界的受控分解 |
| do Carmo Alves et al. (2023), NeurIPS | IB-POMCP 使用信念熵引导部分可观测规划 | 不把熵引导搜索包装为新算法；区分观测熵与任务相关互信息 |

### 2.3 先例代码与借鉴边界

| 项目 | URL | 参考用途 | 可借鉴 | 不应复制/宣称 |
|---|---|---|---|---|
| PASS@(k,T) 作者代码 | https://github.com/zhiyuanZhai20/pass-kt-analysis | 核对原指标与实验组织 | 预算网格、rollout 统计 | 不复制训练代码作为原创；不把原论文结果当作本研究结果 |
| pomdp-py | https://github.com/h2r/pomdp-py | POMDP 数据结构参考 | 状态、动作、观测和 belief 表示 | 核心 Oracle 独立实现 |
| IB-POMCP | https://github.com/lsmcolab/ib-pomcp | 信息引导规划先例 | 理解熵启发式与搜索分支关系 | 不复制 I-UCB 或 MCTS 实现 |
| Gymnasium | https://github.com/Farama-Foundation/Gymnasium | RL 环境接口 | reset/step、seed 规范 | 任务定义由 P071 实现 |
| Stable-Baselines3 | https://github.com/DLR-RM/stable-baselines3 | PPO 参考实现 | PPO 训练接口 | 不宣称 PPO 是原创 |
| llama.cpp | https://github.com/ggml-org/llama.cpp | 可选本地 CPU 推理 | 本地量化推理 | 不作为核心实验依赖，不上传权重 |
| Qwen3-0.6B | https://huggingface.co/Qwen/Qwen3-0.6B | 可选外部 LLM 验证 | Apache-2.0 模型卡与本地推理 | 不把模型权重并入 MIT 项目 |

**预期原创增量：** 一组可独立控制 \(D\)、隐藏答案熵、每次查询有效互信息、无关载荷熵、查询分支数与动作分支数的合成任务族；一个精确有限状态 Oracle 输出成功率—查询成本 Pareto 前沿和 \(C^*_\epsilon\)；在相同 \(T\)、相同任务分布和可核对训练预算下，分析 RL、SFT、贪心信息增益与 Oracle 的性能差距。

**R1 停止条件：** 若已有论文已在固定交互深度下，使用同类正交合成 POMDP 因子、精确 Oracle 最少期望查询成本，并系统比较 RL/SFT/贪心策略的能力边界，则当前增量不足，停止或重新设计。

### 2.4 工厂历史去重

用户提供的 `P035-084_DEDUP` 报告将 P071 判为 `CLEAR`，并说明与 P019/P025/P028/P031 的差异是研究对象和机制不同：P071 研究 RL 能力边界的信息复杂度分解；上述项目是 Agent 基础设施验证工具。报告同时记录历史覆盖缺口：P0003 缺少独立索引条目，P0004/P0005 状态未确认。因此该结论作为本轮去重依据，但 R1 仍须复查可取得的历史资料。

## 3. 数学对象与核心定义

### 3.1 有限部分可观测决策环境

任务定义为有限 POMDP：

\[
\mathcal{M}=(\mathcal{S},\mathcal{A},\mathcal{O},P,R,Z,H,b_0)
\]

其中 \(\mathcal{S}\) 为隐藏状态，\(\mathcal{A}\) 为查询与最终答案动作，\(\mathcal{O}\) 为观察，\(P\) 为状态转移，\(R\) 为奖励/成本，\(Z(o|s,a)\) 为观测通道，\(H\) 为最大交互轮数，\(b_0\) 为初始 belief。

### 3.2 分离的三个维度

- **任务依赖深度 \(D\)：** 顺序子目标链长度；后续子目标的可见查询键依赖前一阶段正确决策。
- **交互预算 \(T\)：** 每条轨迹允许的最大环境交互次数；查询与最终答案动作均计入。
- **信息复杂度 \(C^*_\epsilon\)：** 不施加 Agent 交互上限、但每个查询最多调用一次时，达到任务成功概率至少 \(1-\epsilon\) 所需的最小期望查询成本。

\(C^*_\epsilon\) 不由 \(T\) 定义；它由环境先验、观测通道、查询菜单和终端奖励决定。主分析在同一个 \(T\) 下比较不同 \(C^*_\epsilon\) 的任务。

### 3.3 最优期望查询成本

\[
C^*_\epsilon(\mathcal{M})=
\min_{\pi}\mathbb{E}_{\pi}\left[\sum_{q\in Q_\pi}c(q)\right]
\quad
\text{s.t.}\quad
P_\pi(\text{success})\geq 1-\epsilon.
\]

默认 \(c(q)=1\)，主规格 \(\epsilon=0.10\)。若所有可用查询都无法达到该成功率，标记 `INFEASIBLE_AT_0.90`，同时报告最大可达成功率和其他阈值下的成本，不得伪造有限 \(C^*_{0.10}\)。

精确 DP 为每个 belief 状态维护非支配的（成功概率，期望查询成本）Pareto 点。对每个查询动作，按观察概率组合后继 belief 的 Pareto 前沿；终端动作产生后验最优猜测的成功率和零后续查询成本。仅在声明的有限状态、有限查询和有限 horizon 范围内声称精确。为避免深度增加机械性抬高总成本，除任务总成本外，主回归同时报告每阶段归一化成本 \(\bar C^*_{\epsilon}=C^*_{\epsilon}/D\)，并在每个 D 分层内比较。

### 3.4 任务相关互信息与 Fano 下界

令 \(Y\) 为任务正确答案或答案序列，\(O_q\) 为查询返回：

\[
I_{\mathrm{task}}(q|b)=I(Y;O_q|b).
\]

同时记录原始观测熵 \(H(O_q)\)、无关载荷熵 \(H(O_q|Y)\) 和任务相关互信息。加入与 \(Y\) 独立的 nuisance payload 可以增加返回长度和原始熵，但不增加任务相关互信息。

Fano 不等式给出：

\[
I(Y;\text{transcript})\geq H(Y)-h_2(\epsilon)-\epsilon\log_2(|\mathcal{Y}|-1).
\]

若每次查询的条件任务相关互信息不超过 \(I_{\max}\)，则在有限查询、允许自适应停止的条件下：

\[
\mathbb{E}[N_q]\geq
\frac{\max\{0,H(Y)-h_2(\epsilon)-\epsilon\log_2(|\mathcal{Y}|-1)\}}
{I_{\max}}.
\]

该式是已有信息论工具在本任务族上的下界，不是 P071 新定理。它与精确 DP 成本的差距用于诊断查询菜单和分支结构造成的额外成本。

### 3.5 PASS@(k,T)

若 \(n\) 条独立 rollout 中有 \(c_T\) 条成功：

\[
\operatorname{PASS@}(k,T)=
1-\frac{\binom{n-c_T}{k}}{\binom{n}{k}},\qquad k\leq n.
\]

主评估取 \(T=12\)、\(k\in\{1,4,16,32\}\)、每个 task-policy 组合至少 64 条 rollout。PASS@(k,T) 是有限采样下的经验代理指标，不是模型全部可能能力的证明。

## 4. 合成任务生成器

任务由 \(D\) 个阶段组成。阶段 \(i\) 有隐藏变量 \(\theta_i\)、查询菜单 \(Q_i\)、终端答案函数 \(g_i\) 和公开阶段键 \(k_i\)。阶段 \(i\) 的正确答案决定下一阶段键：

\[
k_{i+1}=h_i(k_i,g_i(\theta_i,k_i)).
\]

Agent 只能看到任务说明、当前阶段键、查询历史和观察结果，不能读取隐藏状态。每个阶段的先验和查询通道由生成器明确记录。

| 变量 | 主实验水平 | 含义 |
|---|---|---|
| 依赖深度 \(D\) | 1、2、4、6 | 顺序子目标链长度 |
| 每阶段隐藏状态数 \(|\Theta|\) | 2、4、8、16 | 1–4 bit 的先验答案不确定性 |
| 查询有效信息强度 | 0.5、1.0、2.0 bit 上限档 | 每次查询对目标答案的条件互信息范围 |
| 干扰查询比例 | 0、1、3 | 返回真实但与目标答案无关的查询分支 |
| 查询菜单大小 \(|Q|\) | 消融 4、8、12 | 可选择查询动作数量 |
| nuisance payload | 消融 0、4、8 bit | 与目标答案独立的载荷，增加原始熵但不增加有效信息 |
| 动作干扰数 | 消融 0、4、8 | 额外错误终端动作 |
| 交互预算 \(T\) | 主实验 12；敏感性 6、9、12 | 查询与最终答案动作的总轮数 |

主因子实验为 \(D\times|\Theta|\times\) 查询有效信息强度 \(\times\) 干扰比例；查询菜单大小、nuisance payload 和动作干扰数在固定基准条件下做正交消融。

环境没有工具故障：查询返回严格来自任务 JSON 声明的概率通道；nuisance payload 与答案独立；不模拟网络超时、工具异常、恶意注入或损坏输出。所有随机性由固定 seed 控制。

数据切分包括 IID 新 seeds、结构 OOD（留出 query partition/codebook、阶段键映射和 nuisance 结构）及组合 OOD。split 在 R3 预注册后冻结；测试 seeds 不用于训练或调参。

## 5. 策略与对照组

| 策略 | 定义 | 作用 |
|---|---|---|
| Random | 在当前查询与答案动作中按固定分布选择 | 无学习基线 |
| Greedy-Task-IG | 最大化 \(I(Y;O_q|b)/c(q)\) | 任务相关信息增益基线 |
| Greedy-Raw-Entropy | 最大化 \(H(O_q)\) | 检验原始熵是否误导 |
| SFT | 用精确 Oracle 示范轨迹监督小策略网络 | 专家示范基线 |
| PPO-RL | 同一策略输入和网络规模，使用环境奖励训练 | 强化学习基线 |
| Exact Oracle | 精确 belief-state DP | 上界和成本基准 |
| Local LLM | Qwen3-0.6B 本地 CPU 推理，仅 R5 | 外部验证 |

SFT 指小型策略网络的监督模仿训练（policy imitation），不是对 LLM 做 SFT。SFT 与 PPO 使用相同任务训练分布、相同观察编码和动作空间；参数量、训练交互数、训练时间和随机种子均记录。小策略可接收由可见历史和公开观测模型计算的 posterior belief，但不能读取隐藏状态。SFT 的 Oracle 示范属于额外监督信息，必须如实报告。PPO 不读取 Oracle 最优动作标签；Greedy 策略不读取隐藏状态。

## 6. 指标与统计分析

主要指标：PASS@(k,T)；Oracle success gap \(P^*_T-P^\pi_T\)；相同目标成功率下的 Query-cost gap；Unit information cost（期望查询成本/累计任务相关互信息）；Useless-query ratio；IID/OOD 差距；Token、CPU 时间、峰值 RAM、参数量和训练环境步数；原始返回熵与任务相关互信息差异。

统计方法：

- 均值、标准差和 95% 置信区间。
- 以 task template 为 cluster 做 paired bootstrap；rollout 不是唯一独立统计单位。
- Logistic 回归包含 policy、\(\log(C^*_\epsilon+\delta)\)、\(D\)、交互项和预注册控制变量；标准误按 task template 聚类。
- 主要对比：RL 与 SFT 的 PASS@(32,12) 差值随 \(\log C^*_\epsilon\) 的变化；次要对比为两种 Greedy。
- 多重比较使用 Holm 校正；报告效应量和区间。
- pilot 后、R5 开始前冻结样本量；不得根据完整测试结果改变指标。
- 零结果、反向结果和失败 seeds 均保留。

规划样本规模：主 factorial 144 个条件单元×10 个任务模板=1,440；消融 27×10=270；结构 OOD 至少 6 个模板×20 seeds=120；总计约 1,830 个合成任务。每个 task-policy 至少 64 条 rollout，\(k\) 最大取 32。SFT 与 PPO 各至少 3 个独立训练 seeds。样本规模必须经 R3 预注册和 R4 CPU pilot 验证后冻结。

## 7. 软件定位、用户流程与 UI

交付本地研究工作台，而非在线服务。核心功能由 CLI、可复现任务生成器、精确 Oracle、策略训练/评估模块和本地可视化界面组成；软件运行不需要 Agent 或 LLM。

用户流程：选择冻结配置 → 调整 \(D\)、隐藏状态数、查询信息强度、干扰分支、nuisance payload、动作分支和 \(T\) → 生成合成任务 → 运行 Oracle → 运行策略 → 查看 PASS@(k,T)、Oracle gap、查询浪费率和 OOD → 导出 JSON/CSV/JSONL、配置快照和 SHA-256。

UI 布局：

- 顶部摘要：实验 ID、seed、\(D\)、\(T\)、\(C^*_\epsilon\)、Oracle 成功率。
- 左侧控制：深度、隐藏状态数、查询菜单、有效信息强度、干扰分支、返回载荷位数、动作干扰数。
- 中央：belief 分支树；节点显示 posterior、查询、条件互信息和累计成本。
- 右上：PASS@(k,T) 曲线、策略—Oracle 差距。
- 右下：\(C^*_\epsilon\) 与实测查询成本散点、无效查询比例、Token/CPU 成本。
- 分析页：\(D\times C^*_\epsilon\) 热图、策略交互效应、IID/OOD 对比和置信区间。
- 导出页：实验 manifest、原始轨迹、统计表、图表和运行日志。

界面必须区分 Agent 可见信息与 Oracle-only 信息，避免真值泄漏。

## 8. 数据结构、接口与样例

### 8.1 Task JSON

```json
{
  "schema": "agentinfobound.task/v1",
  "task_id": "P071-SYN-D2-H2-Q8-S71001",
  "synthetic": true,
  "seed": 71001,
  "depth": 2,
  "hidden_states_per_stage": 4,
  "query_count_per_stage": 8,
  "task_relevant_info_cap_bits": 1.0,
  "distractor_queries": 2,
  "nuisance_payload_bits": 4,
  "action_decoys": 4,
  "interaction_budget": 12,
  "tool_failures": false
}
```

### 8.2 核心接口

```python
generate_task(config: TaskConfig, seed: int) -> Task
validate_task(task: Task) -> ValidationReport
belief_update(belief: Belief, query: Query, observation: Observation) -> Belief
solve_exact(task: Task, epsilon: float) -> OracleResult
task_mutual_information(task: Task, belief: Belief, query: Query) -> float
train_sft(dataset: DemonstrationSet, config: TrainConfig) -> PolicyArtifact
train_ppo(env: AgentInfoBoundEnv, config: PPOConfig) -> PolicyArtifact
evaluate_policy(policy: Policy, tasks: list[Task], k_values: list[int], T_values: list[int]) -> EvaluationResult
```

### 8.3 可复核示例

单阶段隐藏答案 \(Y\in\{0,1\}\)，先验各 0.5。查询 `q_signal` 精确返回 \(Y\)，`q_noise` 返回与 \(Y\) 独立的公平随机位。

- 不查询直接猜测：最优成功率 0.5。
- 查询 `q_signal` 后作答：成功率 1，查询成本 1，任务相关互信息 1 bit。
- 查询 `q_noise`：原始返回熵 1 bit，但任务相关互信息为 0，成功率仍为 0.5。
- 因此 \(C^*_{0.10}=1\)，单位信息成本为 1 query/bit。

这是数学接口示例，不是实验结果。

### 8.4 输出 JSON 字段契约

```json
{
  "schema": "agentinfobound.result/v1",
  "task_id": "P071-SYN-D2-H2-Q8-S71001",
  "status": "NOT_RUN",
  "oracle": {
    "max_success_at_T": null,
    "optimal_expected_query_cost_epsilon_0_10": null,
    "fano_lower_bound_queries": null
  },
  "policies": [],
  "resources": {
    "input_tokens": null,
    "output_tokens": null,
    "cpu_seconds": null,
    "peak_ram_mb": null
  },
  "run_manifest_sha256": null
}
```

## 9. 技术栈与系统架构

| 层 | 技术 | 用途 |
|---|---|---|
| 语言 | Python 3.12.x | 研究核心、CLI、统计 |
| 数值 | NumPy、SciPy | 有限概率、互信息、统计 |
| 数据 | pandas、JSONL、Parquet（可选） | 实验数据 |
| 环境 | Gymnasium | RL 环境接口 |
| 策略训练 | PyTorch CPU、Stable-Baselines3 PPO | 小型策略网络、SFT/PPO |
| UI | Streamlit、Plotly | 本地交互研究台 |
| 测试 | pytest、Hypothesis、ruff | 单元、性质、回归 |
| 本地 LLM（仅 R5） | Qwen3-0.6B + llama.cpp 或 Transformers CPU | 外部验证，不是运行时依赖 |
| 论文 | LaTeX、BibTeX、latexmk/pdflatex | R7 论文 |

精确 patch 版本由 T001/T002 环境探测和 R4 pilot 兼容测试后写入锁文件。PyTorch 使用 CPU 构建；不安装 CUDA。

```text
configs + seeded task generator
          |
          v
finite POMDP / task schema
          |
          +------> exact DP oracle -----> C* / Pareto / Fano
          |
          +------> random / greedy / SFT / PPO policies
          |                         |
          +-------------------------+
                                    v
                          evaluation / PASS@(k,T)
                                    |
                     statistics / OOD / resources
                                    |
                       local Streamlit dashboard
                                    |
                 JSONL + CSV + figures + run manifests
                                    |
                         paper.tex / paper.pdf
```

推荐目录：

```text
P071-agentinfobound/
├── PROJECT_BOOK.md
├── PROJECT_BOOK.docx
├── IMPLEMENTATION_PLAN.md
├── IMPLEMENTATION_PLAN.docx
├── REFERENCE_MANIFEST.json
├── references.bib
├── LICENSE
├── pyproject.toml
├── uv.lock
├── configs/
├── src/agentinfobound/
│   ├── models/ generator/ oracle/ metrics/
│   ├── policies/ training/ evaluation/ llm/ io/
│   └── cli.py
├── ui/app.py
├── tests/
├── data/generated/
├── results/
├── logs/
├── research/
└── paper/
```

## 10. 正确性、性能与可复现标准

数学正确性：

- 隐藏状态数≤4、查询数≤4、深度≤2 的小任务，DP Oracle 与独立穷举策略树结果一致；成功率和期望成本误差≤\(10^{-12}\)。
- belief 更新概率和为 1；无负概率。
- 任务相关互信息非负且不超过目标熵。
- 加入独立 nuisance payload 不改变 \(I(Y;O)\) 的理论值。
- Fano 下界不得高于 Oracle 精确成本；违反则视为实现或假设错误。
- 同一 seed 必须逐字节复现任务 JSON 和规范化结果。

工程门槛：

- R4 pilot 中主实验配置 Oracle 建议初始门槛为每任务 5 秒、额外峰值 RAM 1 GiB；超出则缩小状态/查询上限，不得把近似解称为精确。
- 核心实验可在无网络、无 LLM 条件下从本地任务文件完整运行。
- 每个结果包含配置、seed、代码 commit、依赖锁哈希、时间和命令。
- 测试集不参与模型选择。
- UI 不展示 Agent 不可见的隐藏状态，除非处于 Oracle 审计模式。

学术成功不要求 RL 必须胜出。通过条件是研究问题被正确操作化、Oracle 独立核验、实验能区分深度/有效信息/无关载荷、统计可复现，零结果和失败结果如实报告。

## 11. 隐私、许可证与伦理

- 全部任务、轨迹和标签由固定 seed 的合成生成器创建；`synthetic=true` 贯穿任务、轨迹和结果。
- 0 真人参与者；不做用户访谈；无个人数据或敏感数据。
- 默认本地保存；核心实验不联网、不遥测、不上传任务内容。
- 运行时不需要 LLM、账号、收费 API、GPU 或云服务。
- 原创代码采用 MIT License；第三方依赖按各自许可证保留 NOTICE。
- Qwen3-0.6B 权重不随仓库分发；按 Apache-2.0 模型许可单独下载并记录 revision/hash。MIT 项目许可证不覆盖模型权重。
- arXiv 投稿许可与仓库 MIT 许可不同；R7 按投稿时规则确认。
- 不把 AI 工具列为论文作者；实际作者承担学术责任。

## 12. 风险与降级

| 风险 | 影响 | 缓解/停止条件 |
|---|---|---|
| 新颖性被 VOI/POMDP 近邻覆盖 | P0 | R1 逐项比较；相同受控变量与 Oracle 成本分析则停止或改题 |
| DP belief 状态爆炸 | P1 | 有限状态上限、Pareto pruning；缩小任务，不得假称精确 |
| RL 训练不稳定 | P1 | 固定 seeds、训练曲线、3 个独立训练种子；报告失败 |
| SFT 获得 Oracle 信息优势 | P1 | 透明报告监督差异；增加无 Oracle 示范消融 |
| 任务族过于简单 | P1 | 结构 OOD；结论限定在生成族 |
| 本地 LLM 资源不足 | P1 | R4 试跑；无法验证则论文收缩为受控策略学习 |
| 高预算 PASS 被误读为绝对能力 | P1 | 明确有限 rollout 和置信区间 |
| 结果仅反映模型规模/算力 | P1 | 小策略网络同规模；单独报告资源成本 |

## 13. R0–R7 研究阶段门

| 阶段 | 交付物 | 通过条件 |
|---|---|---|
| R0 文献核查 | `REFERENCE_MANIFEST.json`、`references.bib` | arXiv ID、标题、作者、年份逐项匹配；任意错配立即停止。当前核心论文及相关论文元数据核对通过 |
| R1 新颖性核查 | `NOVELTY_REVIEW.md` | 直接近邻矩阵完成；不存在未解决的同机制碰撞 |
| R2 理论与假设 | `HYPOTHESES.md` | POMDP、互信息、Oracle 成本、Fano 下界和适用边界可复核 |
| R3 实验预注册 | `EXPERIMENT_PROTOCOL.md` | split、seed、样本量、指标、基线、统计和停止规则冻结 |
| R4 初步研究 | `PILOT_RESULTS.md` | 精确 Oracle 对独立穷举通过；生成器和 CPU 成本满足门槛 |
| R5 完整研究 | `RESULTS/`、原始日志 | 全实验可复现；完成至少一个本地开放权重 LLM 外部验证，或明确收缩范围 |
| R6 独立审查 | `RESEARCH_REVIEW.md` | 独立复算、引用复查、统计审查和代码—结果哈希核对通过 |
| R7 论文交付 | `paper.tex`、`paper.pdf`、`references.bib` | 每项结论可追溯到原始数据、脚本和 commit |

**R0 是绝对硬门。** 任意核心引用 ID、标题、作者或年份不匹配，立即 `NO-GO`，不得进入 R1；不得由施工 Agent 凭记忆修补 BibTeX。

## 14. 论文结构与最终产物

拟定结构：Introduction；Related Work；Problem Formulation；Exact Oracle and Information-Cost Measurement；Controlled Synthetic Environment；Policies and Experimental Protocol；Results；Local Open-Weight LLM Validation；Limitations；Conclusion。

R7 必须交付 `paper.tex`、`paper.pdf`、`references.bib`、原始实验结果、运行 manifest、代码 commit 和 SHA-256 清单、MIT LICENSE、依赖锁、复现说明和独立审查报告。

目标 arXiv 分类：`cs.AI`、`cs.LG`；分类与投稿资格在 R7 按当时规则确认，不承诺录用或同行评审通过。

## 15. R0 当前结论与立项裁决

- 指定核心论文：2/2 元数据匹配。
- 相关近邻与理论先例：6 篇元数据核对并纳入 `references.bib`。
- 新实验：0；新代码：0；运行成绩：0；独立复现：未开始。
- 历史去重：P035–P084 报告对 P071 标记 `CLEAR`；保留该报告记录的 P0003、P0004/P0005 覆盖缺口。

**FINAL_PROJECT_DECISION: GO_TO_R1**

GO 仅表示 R0 已通过，可以启动 R1 新颖性审查和 R2 形式化准备。R1 未通过不得开始完整训练；R5 外部 LLM 验证未通过不得保留宽泛 LLM Agent 论文结论。若 R1 证明核心机制已被直接覆盖，则转为 `NO-GO`。

## 16. 参考文献

1. Zhai, Zhiyuan, Wenjing Yan, Xiaodan Shao, and Xin Wang. 2026. “Does RL Expand the Capability Boundary of LLM Agents? A PASS@(k,T) Analysis.” arXiv:2604.14877. https://arxiv.org/abs/2604.14877
2. Cai, Pengxiang, Tianchen Fang, Xiaohan Li, Qingyuan Zeng, Guocong Li, and Jintai Chen. 2026. “Curriculum Reinforcement Learning Can Incentivize Reasoning Capacity in LLMs Beyond the Base Model.” arXiv:2606.22317. https://arxiv.org/abs/2606.22317
3. Laouar, Zakariya, Qi Heng Ho, and Zachary Sunberg. 2026. “Leveraging the Value of Information in POMDP Planning.” arXiv:2604.01434. https://arxiv.org/abs/2604.01434
4. Fang, Zhengru, Senkang Forest Hu, Zhonghao Chang, Yu Guo, Yihang Tao, Hongyao Liu, Mengzhe Ruan, Jun Huang, and Yuguang Fang. 2026. “Inference-Time Budget Control for LLM Search Agents.” arXiv:2605.05701. https://arxiv.org/abs/2605.05701
5. Flaspohler, Genevieve, Nicholas A. Roy, and John W. Fisher III. 2020. “Belief-Dependent Macro-Action Discovery in POMDPs using the Value of Information.” NeurIPS 33. https://proceedings.neurips.cc/paper/2020/hash/7f2be1b45d278ac18804b79207a24c53-Abstract.html
6. Amato, Christopher, and Emma Brunskill. 2012. “Diagnose and Decide: An Optimal Bayesian Approach.” Workshop on Bayesian Optimization and Decision Making at NIPS 2012. http://lis.csail.mit.edu/pubs/amato-bayesianopt12.pdf
7. Veiga, Tiago, and Jennifer Renoux. 2023. “From Reactive to Active Sensing: A Survey on Information Gathering in Decision-theoretic Planning.” ACM Computing Surveys 55(13s), Article 280. https://doi.org/10.1145/3583068
8. do Carmo Alves, Matheus Aparecido, Amokh Varma, Yehia Elkhatib, and Leandro Soriano Marcolino. 2023. “Information-guided Planning: An Online Approach for Partially Observable Problems.” NeurIPS 36, 69157–69177. https://papers.neurips.cc/paper_files/paper/2023/hash/da5498f88193ff61f0daea1940b819da-Abstract-Conference.html
