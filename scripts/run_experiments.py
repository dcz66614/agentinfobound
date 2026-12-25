import sys, json, itertools, math, time
sys.path.insert(0,'src')
import numpy as np
from agentinfobound.core import Task, rollout, get_oracle, pass_at_k, realized_mi_prior
from agentinfobound.train import train_sft, train_rl
t0=time.time()
# train learned
weights={}; train_info={}
for seed in range(3):
    w,info=train_sft(seed); weights[f'sft{seed}']=w; train_info[f'sft{seed}']=info
    w,info=train_rl(seed); weights[f'rl{seed}']=w; train_info[f'rl{seed}']=info
    print('trained',seed,round(time.time()-t0,1),flush=True)
np.savez('results/weights.npz',**weights)
cells=[]
for D,B,cap,ratio in itertools.product([1,2,4],[1,2,3,4],[0.5,1.0,2.0],[0,1,3]):
    if B==1 and cap==2.0: continue
    o=get_oracle(D,B,cap)
    if o.max_success()<0.02: continue
    cells.append((D,B,cap,ratio))
records=[]; oracle_rows=[]
for ci,(D,B,cap,ratio) in enumerate(cells):
    o=get_oracle(D,B,cap); cs=o.c_star()
    oracle_rows.append(dict(D=D,B=B,cap=cap,ratio=ratio,oracle_success=o.max_success(),
        c_star=cs['c_star'],c_status=cs['status'],max_success_unbounded=cs['max_success_unbounded'],
        fano=o.fano_bound(),realized_mi=realized_mi_prior(B,cap)))
    tasks=[Task(D,B,cap,ratio,seed=710000+ci*100+i) for i in range(4)]
    pols=[('random',None),('greedy_task',None),('greedy_raw',None),('oracle',None)]+[(k,w) for k,w in weights.items()]
    for pol,w in pols:
        r=rollout(tasks,pol if w is None else 'learned',n_roll=64,seed=4200+ci,weights=w)
        for ti in range(4):
            m=r['task_idx']==ti; c=int(r['success'][m].sum())
            records.append(dict(cell=ci,D=D,B=B,cap=cap,ratio=ratio,template=ti,policy=pol,
                n=64,successes=c,rate=c/64,queries=float(r['queries'][m].mean()),
                useless=float(r['useless'][m].mean()),cum_mi=float(r['cum_mi'][m].mean()),
                raw_sum=float(r['raw_sum'][m].mean()),
                **{f'pass{k}':pass_at_k(64,c,k) for k in [1,4,16,32]}))
    print('cell',ci,(D,B,cap,ratio),round(time.time()-t0,1),flush=True)
# nuisance ablation + OOD reversal
abl=[]
for nuisance,on in [(0,'distractor'),(4,'distractor'),(8,'distractor'),(8,'info')]:
    tasks=[Task(2,3,1.0,1,nuisance=nuisance,nuisance_on=on,seed=720000+i) for i in range(8)]
    for pol,w in [('greedy_task',None),('greedy_raw',None),('sft0',weights['sft0']),('rl0',weights['rl0'])]:
        r=rollout(tasks,pol if w is None else 'learned',n_roll=64,seed=99,weights=w)
        abl.append(dict(nuisance=nuisance,on=on,policy=pol,rate=float(r['success'].mean()),
                        queries=float(r['queries'].mean()),useless=float(r['useless'].mean())))
# aggregates
def agg(recs):
    out={}
    for pol in sorted(set(r['policy'] for r in recs)):
        sub=[r for r in recs if r['policy']==pol]
        out[pol]=dict(rate=float(np.mean([r['rate'] for r in sub])),
            pass1=float(np.mean([r['pass1'] for r in sub])),pass4=float(np.mean([r['pass4'] for r in sub])),
            pass16=float(np.mean([r['pass16'] for r in sub])),pass32=float(np.mean([r['pass32'] for r in sub])),
            queries=float(np.mean([r['queries'] for r in sub])),useless=float(np.mean([r['useless'] for r in sub])))
    return out
strat={}
for name,key in [('by_D','D'),('by_ratio','ratio'),('by_B','B'),('by_cap','cap')]:
    strat[name]={str(v):agg([r for r in records if r[key]==v]) for v in sorted(set(r[key] for r in records))}
# paired contrasts (template level; learned averaged over seeds)
def pol_rate(pols):
    d={}
    for r in records:
        if r['policy'] in pols:
            d.setdefault((r['cell'],r['template']),[]).append(r['rate'])
    return {k:float(np.mean(v)) for k,v in d.items()}
rl=pol_rate(['rl0','rl1','rl2']); sft=pol_rate(['sft0','sft1','sft2'])
gt=pol_rate(['greedy_task']); gr=pol_rate(['greedy_raw']); orc=pol_rate(['oracle'])
cell_c={i:oracle_rows[i]['c_star'] for i in range(len(cells))}
cell_D={i:cells[i][0] for i in range(len(cells))}
rng=np.random.default_rng(0)
def boot_diff(a,b,keys):
    diffs=np.array([a[k]-b[k] for k in keys])
    boots=[np.mean(rng.choice(diffs,size=len(diffs),replace=True)) for _ in range(2000)]
    p=float(2*min(np.mean(np.array(boots)<=0),np.mean(np.array(boots)>=0)))
    return dict(mean=float(diffs.mean()),ci95=[float(np.percentile(boots,2.5)),float(np.percentile(boots,97.5))],p_boot=max(p,1/2000),n=len(keys))
keys=sorted(rl.keys())
contrasts={
 'rl_minus_sft':boot_diff(rl,sft,keys),
 'greedy_task_minus_raw':boot_diff(gt,gr,keys),
 'oracle_minus_greedy_task':boot_diff(orc,gt,keys),
 'rl_minus_sft_ratio3':boot_diff(rl,sft,[k for k in keys if cells[k[0]][3]==3]),
 'rl_minus_sft_B4':boot_diff(rl,sft,[k for k in keys if cells[k[0]][1]==4]),
}
# Holm
items=sorted(contrasts.items(),key=lambda kv:kv[1]['p_boot']); m=len(items)
for i,(k,v) in enumerate(items): v['p_holm']=min(1.0,v['p_boot']*(m-i))
# regression diff ~ logC + D (feasible only), OLS + bootstrap templates
rk=[k for k in keys if cell_c[k[0]]]
X=np.array([[1,math.log(cell_c[k[0]]),cell_D[k[0]]] for k in rk]); y=np.array([rl[k]-sft[k] for k in rk])
beta,*_=np.linalg.lstsq(X,y,rcond=None)
boots=[]
for _ in range(1000):
    idx=rng.integers(0,len(y),len(y))
    try: boots.append(np.linalg.lstsq(X[idx],y[idx],rcond=None)[0])
    except Exception: pass
boots=np.array(boots)
reg=dict(n=len(rk),coef_intercept=float(beta[0]),coef_logC=float(beta[1]),coef_D=float(beta[2]),
         ci95_logC=[float(np.percentile(boots[:,1],2.5)),float(np.percentile(boots[:,1],97.5))],
         ci95_D=[float(np.percentile(boots[:,2],2.5)),float(np.percentile(boots[:,2],97.5))])
# success vs logC slope per policy
slopes={}
for pol in ['random','greedy_task','greedy_raw','oracle']:
    pr=pol_rate([pol]); kk=[k for k in rk]
    X1=np.array([[1,math.log(cell_c[k[0]])] for k in kk]); y1=np.array([pr[k] for k in kk])
    slopes[pol]=float(np.linalg.lstsq(X1,y1,rcond=None)[0][1])
for name,pr in [('sft',sft),('rl',rl)]:
    X1=np.array([[1,math.log(cell_c[k[0]])] for k in rk]); y1=np.array([pr[k] for k in rk])
    slopes[name]=float(np.linalg.lstsq(X1,y1,rcond=None)[0][1])
summary=dict(project='P071',status='CONTRACTED_CONTROLLED_POMDP_NO_LLM',
  cells=len(cells),templates=len(cells)*4,records=len(records),train_info=train_info,
  overall=agg(records),stratified=strat,contrasts=contrasts,regression_rl_sft=reg,
  slope_rate_vs_logC=slopes,nuisance_ablation=abl,
  oracle=dict(feasible_cells=sum(1 for r in oracle_rows if r['c_status']=='FEASIBLE'),
              infeasible_cells=sum(1 for r in oracle_rows if r['c_status']!='FEASIBLE'),
              fano_le_cstar=all(r['fano']<=r['c_star']+1e-9 for r in oracle_rows if r['c_star'])),
  runtime_s=time.time()-t0)
json.dump(summary,open('results/summary.json','w'),indent=1)
json.dump(records,open('results/records.json','w'))
json.dump(oracle_rows,open('results/oracle_rows.json','w'),indent=1)
# RESULTS_SUMMARY from summary (single source)
o=summary['overall']
lines=["# P071 Results Summary (generated from results/summary.json — single source)","",
 f"Status: {summary['status']}; cells {summary['cells']}, templates {summary['templates']}, records {summary['records']}.","",
 "| policy | rate | PASS@1 | PASS@4 | PASS@16 | PASS@32 | queries | useless |","|---|---|---|---|---|---|---|---|"]
for pol in ['random','greedy_raw','greedy_task','oracle','sft0','sft1','sft2','rl0','rl1','rl2']:
    v=o[pol]; lines.append(f"| {pol} | {v['rate']:.3f} | {v['pass1']:.3f} | {v['pass4']:.3f} | {v['pass16']:.3f} | {v['pass32']:.3f} | {v['queries']:.2f} | {v['useless']:.2f} |")
lines+=["","Contrasts (paired templates, bootstrap):"]
for k,v in contrasts.items():
    lines.append(f"- {k}: mean {v['mean']:.4f}, CI95 [{v['ci95'][0]:.4f},{v['ci95'][1]:.4f}], p={v['p_boot']:.3e}, p_holm={v['p_holm']:.3e}, n={v['n']}")
lines+=[f"- regression RL-SFT ~ logC + D: coef_logC {reg['coef_logC']:.4f} CI95 [{reg['ci95_logC'][0]:.4f},{reg['ci95_logC'][1]:.4f}], coef_D {reg['coef_D']:.4f} CI95 [{reg['ci95_D'][0]:.4f},{reg['ci95_D'][1]:.4f}], n={reg['n']}",
 f"- slope rate vs logC: { {k:round(v,4) for k,v in slopes.items()} }",
 f"- oracle feasible {summary['oracle']['feasible_cells']}/{summary['cells']} cells; Fano<=C* everywhere feasible: {summary['oracle']['fano_le_cstar']}",
 "","Nuisance ablation (D2 B3 cap1 ratio1):"]
for a in abl: lines.append(f"- nuisance {a['nuisance']} on {a['on']}, {a['policy']}: rate {a['rate']:.3f}, queries {a['queries']:.2f}, useless {a['useless']:.2f}")
lines+=["","Negative/limiting: learned policies see no per-query MI feature and slot identity is permuted; greedy/oracle use public channel model. No LLM arm; no extrapolation to LLM agents."]
open('RESULTS_SUMMARY.md','w').write("\n".join(lines)+"\n")
print(json.dumps({k:summary[k] for k in ['cells','overall','contrasts','regression_rl_sft']},indent=1)[:3000])
print('done',time.time()-t0)
