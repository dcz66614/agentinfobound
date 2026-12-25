# P071 Results Summary (generated from results/summary.json — single source)

Status: CONTRACTED_CONTROLLED_POMDP_NO_LLM; cells 93, templates 372, records 3720.

| policy | rate | PASS@1 | PASS@4 | PASS@16 | PASS@32 | queries | useless |
|---|---|---|---|---|---|---|---|
| random | 0.419 | 0.419 | 0.677 | 0.806 | 0.854 | 6.06 | 1.86 |
| greedy_raw | 0.588 | 0.588 | 0.701 | 0.796 | 0.841 | 7.93 | 1.72 |
| greedy_task | 0.681 | 0.681 | 0.765 | 0.841 | 0.877 | 7.14 | 0.00 |
| oracle | 0.835 | 0.835 | 0.937 | 0.969 | 0.985 | 6.40 | 0.00 |
| sft0 | 0.580 | 0.580 | 0.761 | 0.843 | 0.884 | 6.53 | 1.66 |
| sft1 | 0.581 | 0.581 | 0.763 | 0.850 | 0.891 | 6.54 | 1.67 |
| sft2 | 0.579 | 0.579 | 0.761 | 0.846 | 0.884 | 6.55 | 1.66 |
| rl0 | 0.607 | 0.607 | 0.771 | 0.856 | 0.895 | 6.45 | 1.65 |
| rl1 | 0.606 | 0.606 | 0.774 | 0.860 | 0.902 | 6.41 | 1.67 |
| rl2 | 0.603 | 0.603 | 0.765 | 0.852 | 0.892 | 6.66 | 1.75 |

Contrasts (paired templates, bootstrap):
- rl_minus_sft: mean 0.0249, CI95 [0.0202,0.0295], p=5.000e-04, p_holm=2.500e-03, n=372
- greedy_task_minus_raw: mean 0.0932, CI95 [0.0741,0.1124], p=5.000e-04, p_holm=2.000e-03, n=372
- oracle_minus_greedy_task: mean 0.1539, CI95 [0.1268,0.1805], p=5.000e-04, p_holm=1.500e-03, n=372
- rl_minus_sft_ratio3: mean 0.0203, CI95 [0.0113,0.0302], p=5.000e-04, p_holm=1.000e-03, n=124
- rl_minus_sft_B4: mean 0.0123, CI95 [0.0050,0.0198], p=5.000e-04, p_holm=5.000e-04, n=84
- regression RL-SFT ~ logC + D: coef_logC -0.0017 CI95 [-0.0108,0.0074], coef_D 0.0035 CI95 [-0.0052,0.0117], n=288
- slope rate vs logC: {'random': -0.3201, 'greedy_task': -0.344, 'greedy_raw': -0.3796, 'oracle': -0.1393, 'sft': -0.3473, 'rl': -0.3455}
- oracle feasible 72/93 cells; Fano<=C* everywhere feasible: True

Nuisance ablation (D2 B3 cap1 ratio1):
- nuisance 0 on distractor, greedy_task: rate 0.854, queries 10.00, useless 0.00
- nuisance 0 on distractor, greedy_raw: rate 0.180, queries 10.00, useless 2.30
- nuisance 0 on distractor, sft0: rate 0.482, queries 9.30, useless 2.27
- nuisance 0 on distractor, rl0: rate 0.512, queries 9.33, useless 2.21
- nuisance 4 on distractor, greedy_task: rate 0.854, queries 10.00, useless 0.00
- nuisance 4 on distractor, greedy_raw: rate 0.109, queries 10.00, useless 3.23
- nuisance 4 on distractor, sft0: rate 0.117, queries 9.52, useless 4.58
- nuisance 4 on distractor, rl0: rate 0.115, queries 9.70, useless 4.98
- nuisance 8 on distractor, greedy_task: rate 0.854, queries 10.00, useless 0.00
- nuisance 8 on distractor, greedy_raw: rate 0.109, queries 10.00, useless 3.23
- nuisance 8 on distractor, sft0: rate 0.117, queries 9.52, useless 4.58
- nuisance 8 on distractor, rl0: rate 0.121, queries 9.68, useless 5.02
- nuisance 8 on info, greedy_task: rate 0.854, queries 10.00, useless 0.00
- nuisance 8 on info, greedy_raw: rate 0.443, queries 10.00, useless 0.13
- nuisance 8 on info, sft0: rate 0.176, queries 10.00, useless 0.34
- nuisance 8 on info, rl0: rate 0.312, queries 10.00, useless 0.11

Negative/limiting: learned policies see no per-query MI feature and slot identity is permuted; greedy/oracle use public channel model. No LLM arm; no extrapolation to LLM agents.
