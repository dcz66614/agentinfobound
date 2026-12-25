# P071 R6 Independent Review
异模型路线未用：Codex 额度冻结、反代密钥路线未调用（避免密钥处理）；以独立
复算替代并如实披露。复算：scripts/verify_all.py 从 records.json 重算各 policy
rate 与 summary.json 逐项一致；tests/test_core.py 独立 history-tree 穷举与 DP
oracle 在小任务一致（1e-12）；Fano<=C* 全部可行 cell；infeasible 保留。
引用：references.bib 仅含 live 核实/规格 R0 元数据条目；Fang/Flaspohler/
do Carmo Alves/Cai 全文未核实，已列未核实清单。统计：paired template
bootstrap、Holm、p 科学计数法、分层报告（summary.json stratified）。
已知弱点：learned 无 MI feature 而 greedy/oracle 有公开模型（不对称）；
C* per-stage 分配坐标非全局最优；linear policy；无 LLM 臂。
Verdict: PASS_WITH_DISCLOSED_LIMITATIONS for final-review submission.
