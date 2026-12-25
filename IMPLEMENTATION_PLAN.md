# P071 知界 AgentInfoBound｜实施计划书

**副标题：R0–R7 学术阶段门、16 张原子任务卡、精确 Oracle 与论文交付合同**  
**PROJECT_ID:** `P071`　**SLUG:** `agentinfobound`　**SPEC_VERSION:** `1.0.0`  
**日期：** 2026-11-29　**状态：** `READY_FOR_R1 / NO_CODE_BUILT`  
**权威规格：** `PROJECT_BOOK.md 1.0.0`  
**归档：** `agent project auto/P071-agentinfobound/`  
**人员：** 单人研究负责人；Muse 负责调度、门禁、证据与归档；施工、修复、测试、文档排版由其已有免费模型平台执行。

> 本计划定义任务和门槛，不表示代码、训练、实验或论文已经完成。当前 R0 已核对通过；R1 尚未正式关闭。不得跳过研究阶段门。

---

## 0. 执行裁决与不可变规则

### 0.1 当前裁决

`FINAL_PROJECT_DECISION: GO_TO_R1`

- 允许：R1 新颖性审查、R2 形式化和第一周 pilot 骨架准备。
- 不允许：R1 通过前开展完整模型训练或将结果写成论文结论。
- R0 任意引用错配：立即 `NO-GO`。
- R5 未完成至少一个本地开放权重 LLM 的合成任务外部验证：论文必须收缩为受控 POMDP 策略学习，不得保留宽泛 LLM Agent 能力结论。

### 0.2 固定约束

1. MIT 项目许可证；现金预算 0；CPU 优先；不采购硬件或付费 API。
2. 单人研究负责人；0 真人参与者；不做用户访谈或真人测试。
3. 全部实验任务和数据由固定 seed 的合成生成器产生。
4. 核心实验运行不依赖 LLM；本地 LLM 只用于 R5 外部验证。
5. 环境中无工具故障注入、错误返回、超时、恶意注入或协议混沌测试。
6. Muse 不写业务代码、不写测试脚本、不代替独立审查；只协调、运行门禁、核对日志、哈希和归档。
7. 每个开发、修复、审查和集成任务都必须在对应免费模型平台开启全新独立会话。
8. 构建者与审查者尽可能使用不同模型/独立会话；任务先验收后合并。
9. 不并发修改同一文件；每个任务明确文件所有权、base commit 和 worktree。
10. 所有 PASS、耗时、准确率和论文结论都必须来自真实运行证据；规划值不得写成结果。

---

## 1. R0–R7 研究阶段门

| 阶段 | 时间目标 | 必须交付 | 退出门槛 | 未通过动作 |
|---|---|---|---|---|
| R0 文献核查 | Day 1 | `REFERENCE_MANIFEST.json`、`references.bib` | arXiv ID、标题、作者、年份逐项匹配；BibTeX 与官方元数据一致 | 任意错配立即 NO-GO；禁止进入 R1 |
| R1 新颖性核查 | Day 2–3 | `research/NOVELTY_REVIEW.md` | 直接近邻对比完成；核心贡献不是已有 VOI/POMDP 算法改名 | 缩小主张或 NO-GO |
| R2 理论与假设 | Day 3–4 | `research/HYPOTHESES.md` | POMDP、互信息、Oracle 成本、Fano 下界和假设边界可复核 | 修订定义；不允许开始 full run |
| R3 实验预注册 | Day 5–7 | `research/EXPERIMENT_PROTOCOL.md` | split、seed、样本量、基线、主要终点、统计和停止规则冻结 | 不得查看测试集结果或启动完整训练 |
| R4 初步研究 | Week 2 | `research/PILOT_RESULTS.md`、pilot logs | 精确 DP 与独立穷举一致；CPU/RAM 门槛满足；数据生成可复现 | 缩小状态/查询上限，不得把近似算法称精确 |
| R5 完整研究 | Week 3–4 | `results/`、原始 JSONL、训练与评估日志 | 主实验、消融、OOD 和本地 LLM 外部验证完成；结果完整 | 若 LLM 无法验证，收缩论文范围；核心实验不因 LLM 失败作废 |
| R6 独立审查 | Week 5 | `research/RESEARCH_REVIEW.md`、复算日志 | 独立复算关键结果；统计、引用、代码和哈希一致 | 修复后复审；核心缺陷不得带入 R7 |
| R7 论文交付 | Week 5 | `paper/paper.tex`、`paper/paper.pdf`、`paper/references.bib` | 论文每项结果可追溯到原始数据、脚本、配置和 commit | 不提交；更新索引前必须完成 R6 |

### 1.1 R0 绝对执行合同

- 核心论文 A：`2604.14877`，标题、作者顺序、首次提交日期和年份与 arXiv 官方页面匹配。
- 核心论文 B：`2606.22317`，标题、作者顺序、首次提交日期和年份与 arXiv 官方页面匹配。
- 相关论文 6 篇必须在 manifest 中有来源 URL、作者、年份和核验状态。
- `references.bib` 必须由已核验的结构化元数据生成；不允许凭记忆填作者。
- 后续 `scripts/verify_references.py` 检查 manifest 与 BibTeX 的字段一致性；它不能替代首次独立核对官方元数据。
- R0 报告保留核验日期、来源页面、版本/提交信息和异常。
- 任意 ID、标题、作者或年份不匹配，状态写 `R0_FAIL`，停止后续阶段；不得悄悄修正文献映射后继续。

---

## 2. 依赖图与集成顺序

```text
R0 reference lock
       |
       v
R1 novelty review
       |
       v
R2 formal definitions
       |
       v
R3 preregistration
       |
       v
T001 environment ---- T002 package skeleton
       |                       |
       +-----------+-----------+
                   v
             T003 task schema
                   |
                   v
             T004 generator
                   |
             +-----+------+
             v            v
         T005 exact DP  T006 info metrics
             |            |
             +------+-----+
                    v
             T007 baselines
                    |
             +------+------+
             v             v
          T008 SFT       T009 PPO
             +------+------+
                    v
             T010 evaluation
                    |
             +------+------+
             v             v
          T011 OOD       T012 local LLM
             +------+------+
                    v
             T013 dashboard
                    |
             T014 tests and oracle cross-check
                    |
             T015 statistical analysis
                    |
             R6 independent review
                    |
             T016 paper pipeline
                    |
                    v
             R7 paper delivery
```

**集成顺序：** 先冻结 schema 和生成器，再冻结 Oracle 与指标；策略实现只能依赖已冻结接口；评估模块最后消费策略输出。UI 只读取已验证结果，不在 UI 中另写业务算法。

---

## 3. 工作区与版本策略

### 3.1 工作区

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
│   ├── pilot.yaml
│   ├── main_factorial.yaml
│   ├── ablations.yaml
│   └── ood.yaml
├── src/agentinfobound/
│   ├── models/
│   ├── generator/
│   ├── oracle/
│   ├── metrics/
│   ├── policies/
│   ├── training/
│   ├── evaluation/
│   ├── llm/
│   ├── io/
│   └── cli.py
├── ui/app.py
├── tests/
│   ├── unit/
│   ├── property/
│   ├── oracle_crosscheck/
│   └── integration/
├── data/generated/
├── results/
├── logs/
├── research/
└── paper/
```

### 3.2 版本锁

- Python 3.12.x；T001 记录实际可用版本。
- NumPy、SciPy、pandas、PyTorch CPU、Gymnasium、Stable-Baselines3、Streamlit、Plotly、pytest、Hypothesis、ruff。
- 可选 `llama.cpp` 和 Qwen3-0.6B 只用于 R5 外部验证，不进入核心依赖锁。
- 使用 `uv.lock` 固定精确依赖；若 VM 未有 uv，可免费安装；如不适用，使用 pip-tools 锁定完整依赖树。
- 不安装 CUDA；PyTorch 只安装 CPU wheel。
- 不在项目中硬编码“最新版本”；版本必须由实际兼容测试后锁定。
- 每个实验记录 Python、依赖 freeze、CPU 型号、RAM、OS、线程数和 commit。

### 3.3 环境发现命令

```bash
python --version
python -c "import platform; print(platform.platform()); print(platform.processor())"
python -c "import os; print(os.cpu_count())"
git --version
uv --version
```

若 `uv` 不存在，不将其视为阻断；按锁文件策略安装免费工具或使用 pip-tools。Linux 实测不能冒充 Windows 实测。

---

## 4. 任务卡总表

| TASK_ID | 名称 | 主要输出 | 前置 |
|---|---|---|---|
| P071-T001 | 环境发现与工作区 | `ENVIRONMENT.md`、初始 commit | R3 冻结后 |
| P071-T002 | 工程骨架与依赖锁 | `pyproject.toml`、`uv.lock`、CLI stub | T001 |
| P071-T003 | POMDP schema 与接口 | `models/`、JSON schema | T002 |
| P071-T004 | 合成任务生成器 | `generator/`、固定 seeds | T003 |
| P071-T005 | 精确 DP Oracle | `oracle/`、Pareto frontier | T003–T004 |
| P071-T006 | 信息度量与 Fano 下界 | `metrics/information.py` | T003–T005 |
| P071-T007 | Random/Greedy 基线 | `policies/` | T003–T006 |
| P071-T008 | SFT 策略 | `training/sft.py`、模型权重 | T005、T007 |
| P071-T009 | PPO 策略 | `training/ppo.py`、模型权重 | T003、T007 |
| P071-T010 | PASS@(k,T) 评估器 | `evaluation/passkt.py` | T007–T009 |
| P071-T011 | OOD 结构划分 | `configs/ood.yaml`、OOD 结果 | T004、T010 |
| P071-T012 | 本地 LLM 外部验证 | `llm/`、本地推理日志 | T010、T001 |
| P071-T013 | 本地研究 Dashboard | `ui/app.py` | T005–T012 |
| P071-T014 | 测试与 Oracle 交叉核对 | 测试套件与审查日志 | T003–T013 |
| P071-T015 | 统计分析与图表 | `results/summary/` | T010–T014 |
| P071-T016 | 论文构建与交付 | `paper.tex/pdf/references.bib` | R6 PASS |

---

## 5. 原子任务卡

每张任务卡必须在全新独立会话执行，并携带 `TASK_ID`、唯一 `BASE_COMMIT`、输入、输出路径、禁止修改文件、接口契约、验收命令、预期证据、完成定义和回退 commit。

### P071-T001｜环境发现与工作区

- **目标：** 记录真实 OS、CPU、RAM、Python、Git、磁盘和可用本地模型推理能力。
- **输入：** R0–R3 已冻结规格；现有 VM。
- **输出：** `ENVIRONMENT.md`、工作区路径、初始 Git commit。
- **禁止修改：** 四份规格文件、`REFERENCE_MANIFEST.json`、`references.bib`。
- **验收命令：** 执行 §3.3 命令；记录 stdout、退出码和时间。
- **预期证据：** OS/CPU/RAM/Python/Git/磁盘清单、`git status`、commit hash。
- **完成定义：** 环境事实完整；未探测能力标 `NOT_TESTED`。
- **失败回退：** 仅修复环境记录或工作区问题；不得猜测硬件参数。

### P071-T002｜工程骨架与依赖锁

- **目标：** 建立 Python 包、CLI、依赖锁、MIT LICENSE 和基础 CI。
- **输入：** T001 环境记录、R3 预注册接口。
- **输出：** `pyproject.toml`、`uv.lock`、CLI stub、`LICENSE`、`.gitignore`。
- **禁止修改：** task schema、数学公式、参考文献元数据。
- **验收命令：** `python -m pip install -e ".[dev]"`；`python -m pytest -q`；`python -m ruff check .`。
- **预期证据：** 安装日志、锁文件、依赖许可证清单草稿、测试日志。
- **完成定义：** 干净环境可安装；CLI `--help` 可运行；无 GPU/外部 API 依赖。
- **失败回退：** 回退到最后一个可安装锁文件；禁止无记录升级依赖。

### P071-T003｜POMDP schema 与接口

- **目标：** 冻结 Task、HiddenState、Query、Observation、Belief、Action、OracleResult 数据结构。
- **输入：** 项目书 §3、§4、§8。
- **输出：** `models/types.py`、`models/schema.py`、`schemas/agentinfobound.task.v1.json`。
- **禁止修改：** R3 主实验因子与假设。
- **验收命令：** `python -m pytest tests/unit/test_schema.py -q`。
- **预期证据：** JSON schema、合法/非法样例、类型检查日志。
- **完成定义：** Task JSON 可往返序列化；隐藏状态不出现在 Agent-visible observation。
- **失败回退：** 通过 schema 版本升级和 ADR 修订；不得静默改变字段含义。

### P071-T004｜合成任务生成器

- **目标：** 按固定 seed 生成 D-stage 顺序依赖任务和声明的观察通道。
- **输入：** T003 schema、R3 frozen config。
- **输出：** `generator/build.py`、`generator/codebooks.py`、`configs/*.yaml`、`data/generated/`。
- **禁止修改：** Oracle、策略训练代码、测试集 seeds。
- **验收命令：** `python -m agentinfobound.cli generate --config configs/pilot.yaml --seed 71001 --out data/generated/pilot`；`python -m pytest tests/property/test_generator.py -q`。
- **预期证据：** 同 seed 双次生成 SHA-256 一致；任务统计；split manifest。
- **完成定义：** 全部数据 `synthetic=true`；无工具故障；nuisance payload 与答案独立。
- **失败回退：** 只修复生成器并提升版本；旧数据保留，不覆盖。

### P071-T005｜精确 DP Oracle

- **目标：** 计算最优成功率、Pareto frontier 和 \(C^*_\epsilon\)。
- **输入：** T003 schema、T004 generator。
- **输出：** `oracle/dp.py`、`oracle/pareto.py`、`oracle/result.py`。
- **禁止修改：** 任务生成分布、PASS 估计公式。
- **验收命令：** `python -m agentinfobound.cli verify-oracle --max-hidden-states 4 --max-queries 4 --max-depth 2`；`python -m pytest tests/oracle_crosscheck -q`。
- **预期证据：** DP 与独立穷举策略树逐任务比较；数值误差；状态数和运行时间。
- **完成定义：** 小任务成功率和期望成本误差≤\(10^{-12}\)；Pareto 点无支配错误。
- **失败回退：** 缩小状态/查询上限；不得把近似求解结果标记为 exact。

### P071-T006｜信息度量与 Fano 下界

- **目标：** 计算 \(H(Y)\)、\(H(O)\)、\(H(O|Y)\)、\(I(Y;O|b)\)、累计任务互信息、Fano 下界及按深度归一化的 \(\bar C^*_{\epsilon}=C^*_{\epsilon}/D\)。
- **输入：** T003–T005。
- **输出：** `metrics/information.py`、`metrics/fano.py`。
- **禁止修改：** Oracle belief 更新定义。
- **验收命令：** `python -m pytest tests/unit/test_information_metrics.py -q`。
- **预期证据：** 独立小样例手算对照；nuisance payload 不改变任务相关互信息的回归测试。
- **完成定义：** 互信息非负且不超过目标熵；Fano 下界不超过精确 Oracle 成本。
- **失败回退：** 停止主实验，先修正数学定义或概率通道。

### P071-T007｜随机与贪心基线

- **目标：** 实现 Random、Greedy-Task-IG、Greedy-Raw-Entropy。
- **输入：** T003–T006。
- **输出：** `policies/random.py`、`policies/greedy.py`。
- **禁止修改：** task generator 和 Oracle。
- **验收命令：** `python -m pytest tests/unit/test_baselines.py -q`。
- **预期证据：** 固定 seed 行为；动作合法性；策略决策 trace。
- **完成定义：** 两种贪心策略使用不同且可审计的目标函数；不得读取隐藏状态。
- **失败回退：** 回退策略模块，不改环境接口。

### P071-T008｜SFT 策略

- **目标：** 用 Oracle 示范轨迹训练小型策略网络。
- **输入：** T005 Oracle demonstrations、T003 observation schema。
- **输出：** `training/sft.py`、`policies/sft.py`、模型权重和训练 manifest。
- **禁止修改：** 测试集、Oracle 数学逻辑、RL 奖励。
- **验收命令：** `python -m agentinfobound.cli train --policy sft --config configs/main_factorial.yaml --seed 1`。
- **预期证据：** loss 曲线、参数量、训练时间、split、模型 SHA-256。
- **完成定义：** 至少 3 个独立训练 seed；只用训练 split；示范来源记录为 Oracle。
- **失败回退：** 保留失败训练日志；修复后用新 run_id 重跑。

### P071-T009｜PPO 强化学习策略

- **目标：** 在相同合成任务分布上训练 PPO 策略。
- **输入：** T003 环境、T007 baseline interface。
- **输出：** `training/ppo.py`、`policies/ppo.py`、训练权重与 manifest。
- **禁止修改：** SFT 数据、测试集、Oracle 答案。
- **验收命令：** `python -m agentinfobound.cli train --policy ppo --config configs/main_factorial.yaml --seed 1`。
- **预期证据：** reward/entropy 曲线、environment steps、参数量、CPU 时间、模型 hash。
- **完成定义：** 至少 3 个独立训练 seed；不使用 Oracle 最优动作标签；奖励函数与预注册一致。
- **失败回退：** 保存不稳定或失败曲线；只允许在训练 split 调参并记录 ADR。

### P071-T010｜PASS@(k,T) 评估器

- **目标：** 对所有策略在固定 \(T\) 下执行独立 rollout 并计算 PASS@(k,T)。
- **输入：** T004 tasks、T007–T009 policies、R3 rollout seeds。
- **输出：** `evaluation/passkt.py`、原始轨迹 JSONL、汇总 CSV。
- **禁止修改：** 训练权重、测试 seeds、成功判定标准。
- **验收命令：** `python -m agentinfobound.cli evaluate --split test --T 12 --k 1,4,16,32 --rollouts 64`。
- **预期证据：** 每条轨迹、每个 task-policy 的成功数、PASS 估计、置信区间。
- **完成定义：** 所有方法使用相同 task、T、rollout seed 集；\(k\leq n\)。
- **失败回退：** 无法复现的 run 标记 INVALID，不得混入有效结果。

### P071-T011｜OOD 结构泛化

- **目标：** 测试未见 query codebook、阶段键映射和依赖组合结构。
- **输入：** T004 split manifest、T010 evaluator。
- **输出：** `configs/ood.yaml`、`results/ood/`。
- **禁止修改：** 已冻结训练数据和主实验结果。
- **验收命令：** `python -m agentinfobound.cli evaluate --split ood --T 12 --k 1,4,16,32 --rollouts 64`。
- **预期证据：** OOD 结构定义、seed 清单、IID/OOD 差异和 CI。
- **完成定义：** OOD 结构未出现在训练数据；无测试集调参。
- **失败回退：** 若发现泄漏，重建 split 并废弃受影响 run。

### P071-T012｜本地 LLM 外部验证

- **目标：** 使用一个本地开放权重模型在纯合成任务上验证趋势。
- **输入：** Qwen3-0.6B 模型卡与 Apache-2.0 许可、llama.cpp 或 Transformers CPU、T010 task schema。
- **输出：** `llm/qwen_local.py`、模型 revision/hash、推理日志、Token/CPU/RAM 统计。
- **禁止修改：** 核心 task generator、主实验标签、核心策略结果。
- **验收命令：** `python -m agentinfobound.cli evaluate-llm --model local-qwen --split llm_probe --T 12`。
- **预期证据：** 本地模型 revision、许可、启动参数、prompt、工具轨迹、Token 计数、成功率和失败记录。
- **完成定义：** 无收费 API；模型只看到合成任务；至少一个模型可复跑；权重不进入仓库。
- **失败回退：** 若 CPU/RAM 不足或模型无法稳定解析动作，记录原因并收缩论文为 controlled policy learning；不以托管 API 替代。

### P071-T013｜本地 Dashboard

- **目标：** 展示任务生成、Oracle 复杂度、策略轨迹和结果分析。
- **输入：** 已验证任务与结果 schema。
- **输出：** `ui/app.py`、图表模块和截图。
- **禁止修改：** 核心算法、统计原始数据。
- **验收命令：** `streamlit run ui/app.py --server.address 127.0.0.1 --server.port 8501`。
- **预期证据：** localhost 截图、交互录像或逐步截图、导出文件 hash。
- **完成定义：** 本地运行；无遥测；Oracle-only 信息与 Agent-visible 信息视觉隔离。
- **失败回退：** 保留 CLI 与静态图；UI 美化不阻断核心研究。

### P071-T014｜测试、独立 Oracle 交叉核对与集成

- **目标：** 汇总单元、性质、集成和独立穷举验证。
- **输入：** T003–T013。
- **输出：** `tests/` 全套、`logs/test/`、集成 commit。
- **禁止修改：** 无 ADR 不得改变研究假设或预注册指标。
- **验收命令：** `python -m pytest -q`；`python -m ruff check .`；`python -m mypy src`。
- **预期证据：** 命令、退出码、完整日志、测试数量、commit。
- **完成定义：** 核心测试全过；失败测试逐项解释；Oracle cross-check 全通过。
- **失败回退：** 不合并失败任务；恢复到最近通过 commit。

### P071-T015｜统计分析与图表

- **目标：** 执行预注册 bootstrap、回归、效应量和多重比较。
- **输入：** T010–T012 原始结果、R3 protocol。
- **输出：** `results/summary/`、图表源文件、统计脚本。
- **禁止修改：** 原始轨迹、成功标签、预注册主终点。
- **验收命令：** `python -m agentinfobound.cli analyze --protocol research/EXPERIMENT_PROTOCOL.md`。
- **预期证据：** 可复算统计表、CI、模型系数、Holm 校正记录。
- **完成定义：** 每张图可从原始 JSONL 重建；偏离预注册的分析标记为 exploratory。
- **失败回退：** 重新运行统计脚本；不得手工改写 CSV 结果。

### P071-T016｜论文构建与交付

- **目标：** 将已审查结果写入 LaTeX 并构建 PDF。
- **输入：** R6 PASS、结果摘要、引用 manifest。
- **输出：** `paper/paper.tex`、`paper/paper.pdf`、`paper/references.bib`。
- **禁止修改：** 原始结果、引用元数据、代码历史。
- **验收命令：** `latexmk -pdf -interaction=nonstopmode -halt-on-error paper.tex`；`bibtex paper`；重新构建无引用缺失。
- **预期证据：** 构建日志、PDF 页数、引用解析结果、文件 hash。
- **完成定义：** 每个图表对应结果文件和生成脚本；限制与零结果完整披露。
- **失败回退：** 修复 LaTeX/引用；不修改结果迎合叙事。

---

## 6. 接口契约

### 6.1 Task

```python
class Task:
    schema: str
    task_id: str
    synthetic: bool
    seed: int
    depth: int
    hidden_states_per_stage: int
    queries: list[QuerySpec]
    action_decoys: int
    interaction_budget: int
    observation_model: ObservationModel
    tool_failures: bool  # 必须为 False
```

### 6.2 OracleResult

```python
class OracleResult:
    task_id: str
    max_success_by_query_budget: dict[int, float]
    pareto_frontier: list[tuple[float, float]]
    epsilon: float
    optimal_expected_query_cost: float | None
    per_stage_expected_query_cost: float | None
    status: str
    fano_lower_bound: float
    solver_exact: bool
```

`solver_exact=True` 仅当输入在已声明有限范围内由精确 DP 求解且 cross-check 通过；其他情况必须为 False 或直接拒绝。

策略网络可以接收由可见历史和公开观测模型计算的 posterior belief；不得接收隐藏状态或目标答案。SFT 指小型策略网络的监督模仿训练，不是对 LLM 做 SFT。

### 6.3 PolicyResult

```python
class PolicyResult:
    task_id: str
    policy_id: str
    training_seed: int | None
    rollout_seed: int
    interaction_budget: int
    success: bool
    query_count: int
    task_mutual_information_bits: float
    raw_observation_entropy_bits: float
    input_tokens: int | None
    output_tokens: int | None
    cpu_seconds: float
```

---

## 7. 运行命令合同

### 7.1 环境安装

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

若 PyTorch 默认安装 GPU 依赖，改用官方 CPU wheel；不得安装 CUDA。依赖锁完成后只用锁文件安装。

### 7.2 研究命令（接口计划，代码实现后启用）

```bash
python -m agentinfobound.cli verify-references --manifest REFERENCE_MANIFEST.json --bib references.bib
python -m agentinfobound.cli generate --config configs/pilot.yaml --seed 71001 --out data/generated/pilot
python -m agentinfobound.cli oracle --input data/generated/pilot/task_0001.json --epsilon 0.10
python -m agentinfobound.cli verify-oracle --max-hidden-states 4 --max-queries 4 --max-depth 2
python -m agentinfobound.cli train --policy sft --config configs/main_factorial.yaml --seed 1
python -m agentinfobound.cli train --policy ppo --config configs/main_factorial.yaml --seed 1
python -m agentinfobound.cli evaluate --split test --T 12 --k 1,4,16,32 --rollouts 64
python -m agentinfobound.cli analyze --protocol research/EXPERIMENT_PROTOCOL.md
python -m pytest -q
python -m ruff check .
```

以上是待实现 CLI 契约，不代表当前已经存在这些命令或已经运行成功。

### 7.3 UI

```bash
streamlit run ui/app.py --server.address 127.0.0.1 --server.port 8501
```

只监听 localhost，不公开到局域网或公网。

---

## 8. 第一周动手步骤

| 日期 | 研究动作 | 具体操作 | 当日交付/退出条件 |
|---|---|---|---|
| Day 1 | 完成 R0 锁定 | 逐条打开 8 篇官方论文页面；核对 ID/标题/作者/年份；校验 manifest 与 BibTeX | `R0_CHECKLIST.md`；任何错配立即 STOP |
| Day 2 | R1 直接近邻审查 | 精读 PASS@(k,T)、VOIMCP、Inference-Time Budget Control、IB-POMCP；建立“已有贡献—P071 不主张—P071 可检验增量”矩阵 | `NOVELTY_REVIEW.md` 初稿；若核心机制相同，NO-GO |
| Day 3 | R2 数学定义 | 固定 POMDP 元组、belief 更新、\(D,T,C^*_\epsilon\)、任务相关互信息、Fano 下界 | `HYPOTHESES.md`；所有符号和量词无歧义 |
| Day 4 | 小任务手算与 Oracle 设计 | 写 2-state signal/noise 样例；手算成功率、互信息、\(C^*_{0.1}\)；定义 Pareto DP 和独立穷举接口 | Oracle 伪代码与 4 个手算测试 |
| Day 5 | R3 预注册 | 冻结主因子、seed、train/validation/test/OOD split、主终点、统计模型、排除规则 | `EXPERIMENT_PROTOCOL.md` v1.0；测试集冻结 |
| Day 6 | 工程环境与最小骨架 | T001/T002；创建 Python 环境、锁文件、schema/CLI stub；不训练模型 | `ENVIRONMENT.md`、可安装骨架、初始 commit |
| Day 7 | 独立审查和 GO/REVISE/STOP | 独立会话检查 R0–R3、公式、样例和目录；修正后锁定 R4 pilot 任务包 | `WEEK1_REVIEW.md`；R0–R3 均通过才进入 R4 |

### 8.1 Day 1 核查命令

```bash
python -m agentinfobound.cli verify-references --manifest REFERENCE_MANIFEST.json --bib references.bib
```

若 CLI 尚未建成，先按核对表人工逐项比对官方页面；不能以脚本不存在为由跳过核对。

### 8.2 Day 4 手算验收

对项目书 §8.3 的单阶段二元任务，独立审查者必须手算并确认：

- 初始最优猜测成功率 0.5。
- `q_signal` 的任务相关互信息为 1 bit。
- `q_noise` 的任务相关互信息为 0 bit，尽管原始输出熵为 1 bit。
- 目标成功率 0.9 时最优期望查询成本为 1。
- 加入独立 nuisance payload 不改变任务相关互信息。

### 8.3 第一周 NO-GO 触发器

- R0 任意文献错配。
- R1 发现完全相同的受控因子、精确 Oracle 成本和策略比较已经发表。
- R2 无法在同一任务定义下区分 \(D\)、\(T\) 与 \(C^*_\epsilon\)。
- Fano 下界或 belief DP 定义无法独立复核。
- R3 无法冻结测试集与主终点，或必须依赖真实数据/真人参与才能完成。

---

## 9. 测试与独立审查策略

测试层级：

1. 单元测试：schema、belief update、互信息、成本计算、PASS@(k,T) 估计。
2. 性质测试：概率归一化、互信息非负、seed 确定性、nuisance 不改变相关互信息。
3. Oracle 交叉核对：小任务 DP 与独立穷举策略树对照；至少 100 个固定小任务。
4. 集成测试：generator → Oracle → policy → evaluator → JSONL → dashboard。
5. 统计测试：从原始轨迹重建汇总表和图；核对 CI 与多重比较。
6. 独立审查：审查者不看构建者解释先读协议、源码、原始日志；抽样重跑关键任务。

独立审查重点：

- Oracle 是否真的 exact；是否误把近似求解标 exact。
- 策略是否读取隐藏状态、正确答案或测试集信息。
- SFT 是否只在训练 split 使用 Oracle 示范；PPO 是否意外获得 Oracle 动作标签。
- PASS@(k,T) 是否使用同一 T、同一任务和独立 rollout。
- 统计单位是否把同一 task 的多条 rollout 错当完全独立样本。
- nuisance payload 是否被误计为有效信息。
- 是否把经验 pass@k 写成模型全部可能能力证明。
- R5 LLM 是否本地运行、是否调用收费 API。
- 每个图表能否追溯到 JSONL、配置、脚本和 commit。

---

## 10. 任务交接格式与文件所有权

每张任务卡必须在全新独立会话执行，并携带：

```text
TASK_ID:
PROJECT_ID: P071
BASE_COMMIT:
WORKTREE:
GOAL:
INPUT_FILES:
OUTPUT_PATHS:
OWNED_FILES:
FORBIDDEN_FILES:
INTERFACE_CONTRACT:
ACCEPTANCE_COMMANDS:
EXPECTED_EVIDENCE:
DEFINITION_OF_DONE:
ROLLBACK_COMMIT:
```

执行 Agent 交付：

```text
TASK_ID:
BASE_COMMIT:
RESULT_COMMIT:
CHANGED_FILES:
COMMANDS_RUN:
EXIT_CODES:
TEST_LOG_PATHS:
ARTIFACT_SHA256:
KNOWN_LIMITATIONS:
FAILED_ATTEMPTS:
HANDOFF_NOTES:
```

- 同一文件只能有一个任务 owner。
- 不同任务使用独立 worktree。
- 未通过验收的任务不得合并。
- 合并由负责集成的施工 Agent 执行；Muse 只核对和调度。
- 每次合并后生成变更文件清单、commit hash 和测试日志。
- 不依赖上一会话隐式记忆；所有信息必须在任务包中。

---

## 11. 风险分级

| 等级 | 例子 | 动作 |
|---|---|---|
| P0 | arXiv ID/标题/作者/年份错配；Oracle 泄漏隐藏真值；测试集泄漏；结果无法复现 | 停止阶段；不允许进入下一门 |
| P1 | Oracle 精确性错误；主要变量混淆；统计模型错误；R5 LLM 外部验证失败但仍保留广泛主张 | 必须修复或收缩论文范围 |
| P2 | 非关键图表样式、低影响 UI 细节、非主实验速度小幅退化 | 记录，可延期 |
| P3 | 文档措辞、非关键可读性优化 | 记录，不阻断 |

不得为了关闭 P2/P3 无限扩张工程范围。

---

## 12. 结果与发布目录

```text
results/
├── raw/
│   ├── task_manifest.jsonl
│   ├── oracle.jsonl
│   ├── rollouts.jsonl
│   └── llm_rollouts.jsonl
├── models/
│   ├── sft/
│   └── ppo/
├── summary/
│   ├── passkt.csv
│   ├── oracle_cost.csv
│   ├── information_metrics.csv
│   ├── ood.csv
│   └── resource_cost.csv
├── figures/
└── manifests/
    ├── run_manifest.json
    └── SHA256SUMS
```

每个 run manifest 记录：`run_id`、`TASK_ID`、config SHA-256、seed、split、commit、Python/依赖版本、CPU/RAM、开始结束时间、rollout 数、模型 revision/hash、输入输出 Token、命令和退出码。

---

## 13. 交付与发布清单

R7 必需交付：

- [ ] `paper/paper.tex`
- [ ] `paper/paper.pdf`
- [ ] `paper/references.bib`
- [ ] `REFERENCE_MANIFEST.json`
- [ ] `NOVELTY_REVIEW.md`
- [ ] `HYPOTHESES.md`
- [ ] `EXPERIMENT_PROTOCOL.md`
- [ ] `PILOT_RESULTS.md`
- [ ] `RESULTS/` 原始数据、汇总和图表
- [ ] `RESEARCH_REVIEW.md`
- [ ] 完整源代码与 MIT LICENSE
- [ ] Python 依赖锁、运行说明、测试日志
- [ ] SHA-256 文件清单与 Git commit
- [ ] UI 截图或演示记录
- [ ] 第三方依赖和模型许可证说明

arXiv 前检查：R0 引用再次复核；论文结论与原始结果、脚本和 commit 一一对应；合成数据明确标记；说明 PASS@(k,T) 的有限 rollout 性质；说明模型、版本、许可、硬件和限制；若无 LLM 外部验证，使用收缩后的标题与摘要；作者署名只列实际承担学术责任的人；不把 arXiv 上传等同于同行评审通过。

---

## 14. 交接给 Muse 的当前动作

1. 先执行 R1，不派发完整训练任务。
2. 建立 R1 直接近邻矩阵，重点逐段核查 arXiv:2604.01434 和 arXiv:2605.05701。
3. 确认 P071 的增量确实是“受控正交变量 + 精确成本 Oracle 作为测量坐标 + RL/SFT/贪心的能力边界分析”，不是“重新实现 VOI”。
4. R1 通过后，冻结 R2 数学对象和 R3 预注册。
5. R4 pilot 先测 Oracle 状态爆炸和 CPU 时间；若无法 exact，缩小状态/查询上限。
6. 在 R4 同步试跑 Qwen3-0.6B 本地 CPU 推理；如果失败，记录限制并准备 controlled-policy-learning 论文范围。
7. R4 通过后才启动 R5 完整实验。

**本计划不授权越过 R1 直接进入 R5。**
