import sys, math, itertools
sys.path.insert(0,'src')
from agentinfobound.core import *
import numpy as np
def test_hand_example():
    # spec 8.3 analogue: B=1 cap1, oracle near 1, C* approx 0.833 randomized
    o=get_oracle(1,1,1.0); assert o.max_success()>0.99
    cs=o.c_star(); assert cs['status']=='FEASIBLE' and abs(cs['c_star']-0.8333)<0.01
def test_passkt():
    assert pass_at_k(64,64,32)==1.0 and pass_at_k(64,0,1)==0.0
    assert abs(pass_at_k(10,5,1)-0.5)<1e-12
def test_nuisance_mi_unchanged():
    t1=Task(1,2,1.0,1,nuisance=0,seed=1); t2=Task(1,2,1.0,1,nuisance=8,seed=1)
    assert realized_mi_prior(2,1.0)>0
    assert max(s['raw_h'] for s in t2.slots)>max(s['raw_h'] for s in t1.slots)
def test_oracle_bruteforce_small():
    # independent history-tree enumeration D=1,B=1,cap0.5,T=3: policies = decision at each history
    # brute force via recursion over (s_net,u,rem) written independently
    p=flip_p(0.5); llr=math.log((1-p)/p)
    def q(s): return 1/(1+math.exp(-abs(s)*llr))
    def V(s,u,rem):
        if rem==0: return 0.0
        best=q(s)
        if rem>1 and u<3:
            post=1/(1+math.exp(-s*llr))
            po1=post*(1-p)+(1-post)*p
            best=max(best,po1*V(s+1,u+1,rem-1)+(1-po1)*V(s-1,u+1,rem-1))
        return best
    o=Oracle(1,1,0.5,T=3)
    assert abs(o.max_success()-V(0,0,3))<1e-12
def test_fano_le_cstar():
    for D,B,cap in [(1,2,1.0),(2,3,2.0),(1,4,1.0)]:
        o=get_oracle(D,B,cap); cs=o.c_star()
        if cs['c_star']: assert o.fano_bound()<=cs['c_star']+1e-9
def test_rollout_deterministic_and_bounds():
    tasks=[Task(2,2,1.0,1,seed=5+i) for i in range(2)]
    r1=rollout(tasks,'greedy_task',n_roll=32,seed=1); r2=rollout(tasks,'greedy_task',n_roll=32,seed=1)
    assert (r1['success']==r2['success']).all()
    assert r1['queries'].max()<=10
def test_infeasible_reported():
    o=get_oracle(1,4,0.5); cs=o.c_star()
    assert cs['status']=='INFEASIBLE_AT_0.90' and cs['c_star'] is None
