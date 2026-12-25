# P071 R1 Novelty Review (live retrieval 2026-12-24)

## Verdict: GO_NARROWED (not GO as broadly framed)
Classic literature already owns: belief-state POMDP optimal planning, value of
information, active sensing / information gathering, sequential diagnosis /
optimal test selection, information-directed sampling, and Fano/query-complexity
lower bounds. None of those is claimed. The only defensible increment is an
empirical, controlled-factor decomposition: at fixed interaction budget T,
orthogonally varying dependency depth D, hidden-answer entropy (bits B),
per-query task-relevant mutual-information cap, distractor-query ratio and
nuisance payload entropy, measuring PASS@(k,T) of learned small policies
(SFT-imitation vs PPO-style RL, same features/architecture) and strong
adaptive baselines against an exact finite-family DP oracle coordinate
C*_0.10 (min expected queries for >=90% success) and its Pareto frontier,
including the raw-entropy vs task-MI dissociation. If read as a new POMDP/VOI
algorithm or a general LLM-agent capability law, this project is packaging and
should FAIL; the paper is therefore contracted to a controlled POMDP
policy-learning study (see ADR-001, no local LLM arm).

## Live prior-art checked (read 2026-12-24)
- Kaelbling, Littman & Cassandra 1998, Planning and acting in partially
  observable stochastic domains, AIJ 101:99-134 — belief states, exact POMDP
  value iteration, VOI-like optimal behaviour. https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf
- Howard 1966 Information Value Theory (VOI origin; secondary live summary).
  https://www.nowozin.net/sebastian/blog/the-fair-price-to-pay-a-spy-an-introduction-to-the-value-of-information.html
- Veiga & Renoux 2023, From Reactive to Active Sensing, ACM CSUR — active
  sensing / information gathering is a mature surveyed field.
  https://jrenoux.github.io/publication/veiga-2023-from/veiga-2023-from.pdf
- Russo & Van Roy, Learning to Optimize via Information-Directed Sampling,
  NeurIPS 2014 / arXiv:1403.5556 — MI between optimal action and observation,
  information ratio. https://arxiv.org/abs/1403.5556v2
- Sequential diagnosis / optimal test selection as POMDP with Bellman recursion
  and VOI greedy (survey-style live page) and cost-bounded active classification
  POMDP exact value iteration. https://www.emergentmind.com/topics/optimal-sequential-diagnosis-algorithm
  https://arxiv.org/html/1810.00097v1
- Zhai et al. 2026 PASS@(k,T), arXiv:2604.14877 — metric and RL-vs-SFT boundary
  claim on LLM tool use; not re-claimed. https://arxiv.org/abs/2604.14877
- Laouar et al. 2026 VOI in POMDP planning / VOIMCP, arXiv:2604.01434.
  https://arxiv.org/html/2604.01434v1
- Query-complexity / Fano lower bounds are standard information theory
  (live summary). https://templeton.host/tech-tree/information-theoretic-lower-bounds/
- Factorial agent-evaluation designs varying task information etc. already
  exist (2026, arXiv HTML). https://arxiv.org/html/2610.01618

## Concessions (given away)
POMDP formalism, belief DP, VOI, greedy information gain, IDS, active sensing,
sequential diagnosis, Fano bound, PASS@(k,T) metric, factorial evaluation idea.
Baselines are the literature's own strong adaptive methods (exact DP oracle,
greedy task-MI, greedy raw-entropy), not strawmen; random is only a floor.

## Remaining increment (narrow)
1. Orthogonal synthetic family where D, B, per-query MI cap, distractor ratio,
   nuisance entropy move independently at fixed T (menu permutation hides
   slot identity from learned policies).
2. Exact C*_0.10/Pareto coordinate for this family (exchangeable bit-probes
   make DP exact and cross-checkable), used as measurement axis, not solver claim.
3. SFT-imitation vs PPO-RL gap as a function of log C* and D, stratified,
   with OOD nuisance-cue reversal; null/reverse results retained.

## Unverified
- Full-text verification of Fang et al. arXiv:2605.05701, Flaspohler et al.
  2020, do Carmo Alves et al. 2023, Cai et al. arXiv:2606.22317 beyond spec R0
  metadata: 未核实 in this round (metadata only from frozen spec).
- Exhaustiveness of search: 未核实 (no claim of complete prior-art coverage).
