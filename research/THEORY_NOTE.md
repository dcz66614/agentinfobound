# P071 R2 Theory Note
Family: D stages; stage hidden answer Y in {0,1}^B uniform (M=2^B states);
informative queries are exchangeable noisy bit-probes (cap<2: one bit through
BSC(p), p=0.11 for cap 0.5, p=0.02 for cap 1.0; cap=2: bit-pair probes p=0.02,
realized MI reported, cap is an upper档 not exact MI). Each query usable once
per stage; L=3 probes per group. Distractor queries return independent bits
(task MI 0). Nuisance payload appends independent bits (raw entropy up, task
MI unchanged). No tool failures. Terminal guess = MAP for all policies
(disclosed simplification; action-decoy factor dropped, see SPEC_FREEZE).
Belief: per-bit log-odds, exact Bayes. Stage MAP success q=prod max(post,1-post).
Oracle value V(stage,s,u,rem): exact recursion over net observation counts s,
used-probe counts u, remaining actions rem; answer value q*V(next stage),
query value E_obs V(s',u',rem-1). Exact within this finite family because
probes in a group are exchangeable and distractors are dominated (MI 0, cost>0).
C*_eps: Pareto frontier (success, expected queries) by same recursion without
T cap; randomized mixing allowed (convex interpolation); eps=0.10; infeasible
reported as INFEASIBLE_AT_0.90 with max attainable success, never imputed.
Fano: E[N] >= max(0, D*B - h2(eps) - eps*log2(2^(DB)-1))/I_max, I_max realized
per-query MI at prior. Standard bound, not a new theorem; must not exceed C*
when feasible (checked in verify_all; note randomized C* vs Fano assumptions).
PASS@(k,T)=1-C(n-c,k)/C(n,k), n=64 rollouts/template, T=12, k in {1,4,16,32}.
Hypotheses H1-H5 from spec; H6 (LLM) withdrawn under ADR-001 contraction.
