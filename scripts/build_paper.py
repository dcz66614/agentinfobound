import json
s=json.load(open('results/summary.json')); o=s['overall']; c=s['contrasts']; r=s['regression_rl_sft']
def row(p):
    v=o[p]; return f"{p} & {v['rate']:.3f} & {v['pass4']:.3f} & {v['pass16']:.3f} & {v['pass32']:.3f} & {v['queries']:.2f} & {v['useless']:.2f} \\\\"
tex=r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}\usepackage{booktabs}\usepackage{amsmath}\usepackage{hyperref}
\title{Information Complexity at Fixed Interaction Depth:\\A Controlled POMDP Policy-Learning Study}
\author{P071 AgentInfoBound}\date{2026-12-24}
\begin{document}\maketitle
\begin{abstract}
At a fixed interaction budget $T=12$, we orthogonally vary dependency depth
$D$, hidden-answer bits $B$, per-query task-relevant mutual-information cap,
distractor-query ratio and nuisance payload entropy in a synthetic finite
POMDP family, and measure PASS@($k,T$) of random, greedy raw-entropy, greedy
task-information-gain, exact dynamic-programming oracle, SFT-imitation and
PPO-style RL small policies against an exact per-stage information-cost
coordinate $C^*_{0.10}$. This is a contracted controlled POMDP policy-learning
study: no local LLM arm was run and no conclusion is extrapolated to LLM
agents. Belief-state POMDP planning, value of information, active sensing,
information-directed sampling, sequential diagnosis and Fano query bounds are
classic prior art and are not claimed \cite{kaelbling1998planning,howard1966information,veiga2023reactive,russo2014information};
PASS@($k,T$) is due to Zhai et al.\ \cite{zhai2026passkt}.
\end{abstract}
\section{Setup}
Each of $D$ stages hides a uniform answer in $\{0,1\}^B$. Informative queries
are exchangeable noisy bit-probes (cap $0.5/1/2$ bits, realized MI reported);
distractor queries return independent bits; nuisance payload appends
independent bits (raw entropy up, task MI unchanged). No tool failures.
Terminal guess is MAP for every policy. Slot identity is permuted per
template; learned policies (linear softmax, same features) see no per-query
MI feature, while greedy/oracle use the public channel model---a disclosed
asymmetry. Grid: """+f"{s['cells']} cells, {s['templates']} templates, 64 rollouts/template/policy"+r""",
$k\in\{1,4,16,32\}$. Training cells $B\le3$, ratio $\le1$; ratio 3 and $B=4$
are structural OOD strata. $C^*_{0.10}$ is a symmetric per-stage allocation
coordinate (exact single-stage Lagrangian DP, randomized interpolation);
infeasible cells are retained as INFEASIBLE, never imputed.
\section{Results}
\begin{table}[h]\centering\begin{tabular}{lcccccc}\toprule
policy & rate & PASS@4 & PASS@16 & PASS@32 & queries & useless\\\midrule
"""+ "\n".join(row(p) for p in ['random','greedy_raw','greedy_task','oracle','sft0','rl0']) + r"""
\bottomrule\end{tabular}\caption{Overall (stratified tables in summary.json).}\end{table}
RL minus SFT (seed-averaged, paired templates) is """+f"{c['rl_minus_sft']['mean']:.4f} (95\\% CI [{c['rl_minus_sft']['ci95'][0]:.4f},{c['rl_minus_sft']['ci95'][1]:.4f}], $p_{{\\rm Holm}}={c['rl_minus_sft']['p_holm']:.3e}$)"+r""";
the gap persists at distractor ratio 3 and $B=4$ OOD strata. However the
preregistered interaction is null: regressing the RL--SFT gap on
$\log C^*_{0.10}$ and $D$ gives coefficients """+f"{r['coef_logC']:.4f} (CI [{r['ci95_logC'][0]:.4f},{r['ci95_logC'][1]:.4f}]) and {r['coef_D']:.4f} (CI [{r['ci95_D'][0]:.4f},{r['ci95_D'][1]:.4f}])"+r""".
Success rate declines with $\log C^*_{0.10}$ for every policy (slopes
"""+", ".join(f"{k} {v:.3f}" for k,v in s['slope_rate_vs_logC'].items())+r""").
Greedy task-MI beats greedy raw-entropy by """+f"{c['greedy_task_minus_raw']['mean']:.4f}"+r""";
under nuisance payload on distractors, raw-entropy and both learned policies
collapse (learned policies had partly learned the raw-entropy cue), while
task-MI is invariant; reversing nuisance onto informative queries partly
restores raw-entropy but not the learned policies. Learned PASS@32 exceeds
greedy task-MI despite lower mean rate, reflecting rollout diversity, not
higher per-trajectory capability. Oracle exceeds greedy task-MI by
"""+f"{c['oracle_minus_greedy_task']['mean']:.4f}"+r""", so greedy information
gain is a strong but not optimal adaptive baseline.
\section{Limitations}
Synthetic bit-probe family only; linear learned policies; MAP terminal guess;
$C^*$ is a per-stage allocation coordinate, not the global constrained
optimum; ceiling/floor cells were dropped after a pre-freeze pilot
(disclosed); no LLM external validation, hence no LLM-agent claim.
\bibliographystyle{plain}\bibliography{references}
\end{document}
"""
open('paper/paper.tex','w').write(tex)
print('paper.tex',len(tex))
