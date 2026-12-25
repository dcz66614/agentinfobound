# P071 AgentInfoBound Final Review R1 Brief
请独立思考，不要迎合。覆盖声明：请先声明你实际读了哪些附件、哪些没读；
读不到的文件不要假装读过。Live prior-art 核查请联网，附 URL 与读取日期；
无法核实的写“未核实”。

## Claim under review (narrowed)
Contracted controlled POMDP policy-learning study (no LLM arm, ADR-001):
at fixed T=12, orthogonal D/B/MI-cap/distractor/nuisance factors, PASS@(k,T)
of learned small policies vs strong adaptive baselines and exact DP oracle
coordinate C*_0.10. Classic POMDP/VOI/active-sensing/IDS/sequential-diagnosis/
Fano/PASS@(k,T) are conceded prior art (NOVELTY_REVIEW.md, live URLs read
2026-12-24: people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf,
arxiv.org/abs/1403.5556v2, arxiv.org/abs/2604.14877,
arxiv.org/html/2604.01434v1, jrenoux.github.io veiga-2023 pdf).
Unverified: Fang 2605.05701 / Flaspohler 2020 / do Carmo Alves 2023 /
Cai 2606.22317 full texts; search exhaustiveness.

## Results (summary.json single source)
93 cells, 372 templates, 64 rollouts/template/policy. RL-SFT +0.0249
CI[0.0202,0.0295] p_holm=2.500e-03; interaction with logC/D null;
greedy_task-raw +0.0932; oracle-greedy_task +0.1539; nuisance collapse of
raw/learned; learned PASS@32 > greedy_task despite lower rate.
Deviations in SPEC_FREEZE.md (C* per-stage coordinate, MAP terminal,
linear policies, pilot-dropped cells, no UI, no LLM).

## Ask
Judge novelty-after-concessions, correctness of exact DP/C*, baseline
strength, statistics, and whether contracted claims are supported.
Reply with exactly one literal line:
FINAL_VERDICT: PASS
FINAL_VERDICT: REVISE
FINAL_VERDICT: FAIL
请使用谷歌云盘以及任何需要的插件，如果有了的话就算了。
