# P071 R3 Preregistration (frozen 2026-12-24, after pilot degeneracy check)
Pilot (pre-freeze, oracle/greedy/random only): D1 ceiling, D4B4/D6 floor,
B1 cap2 identical to cap1 (truncation), greedy 0.90 stopping under-queries
for D>1. Adjustments BEFORE main run: drop B1-cap2 cells; drop oracle<0.02
floor cells from main (retained in oracle table); greedy stopping threshold
stage-MAP<0.99; main D{1,2,4} B{1,2,3,4} cap{0.5,1,2} ratio{0,1,3}, T=12,
4 templates/cell, 64 rollouts/template/policy, k{1,4,16,32}.
Policies: random, greedy_task (max task MI), greedy_raw (max raw entropy),
exact DP oracle, SFT-imitation (3 seeds), PPO-RL (3 seeds); learned = linear
softmax over disclosed action features, no per-query MI feature, slot identity
permuted per template; train cells B<=3 ratio<=1, test templates new seeds;
ratio3 and B4 are structural OOD strata. Nuisance ablation: D2B3cap1ratio1
nuisance{0,4,8} on distractors; OOD reversal nuisance8 on informative.
Primary: PASS@(k,12) stratified by D/ratio/B; RL-SFT paired template diff and
its slope vs log C*_0.10; greedy_task vs greedy_raw under nuisance.
C* = symmetric per-stage allocation coordinate (ADR deviation in THEORY_NOTE).
Infeasible C* retained as INFEASIBLE, excluded from logC* regression only.
No LLM arm (ADR-001); claims contracted. Null/reverse results retained.
