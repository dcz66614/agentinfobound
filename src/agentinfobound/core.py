"""AgentInfoBound core: finite POMDP family, exact DP oracle, policies, batched rollouts.
Synthetic only. No tool failures. Terminal guess is MAP for every policy (disclosed)."""
import math, itertools
from functools import lru_cache
import numpy as np

L_PROBES = 3
def h2(p):
    if isinstance(p,np.ndarray):
        q=np.clip(p,1e-15,1-1e-15); return -q*np.log2(q)-(1-q)*np.log2(1-q)
    p=min(max(p,1e-15),1-1e-15); return -p*math.log2(p)-(1-p)*math.log2(1-p)
def flip_p(cap):
    return {0.5:0.11,1.0:0.02,2.0:0.02}[cap]
def groups_for(B,cap):
    if cap>=2.0 and B>=2:
        g=[(i,i+1) for i in range(0,B-1,2)]
        if B%2: g.append((B-1,))
        return g
    return [(i,) for i in range(B)]
def realized_mi_prior(B,cap):
    p=flip_p(cap); g=groups_for(B,cap)
    return max(len(x)*(1-h2(p)) for x in g)

class Task:
    def __init__(self,D,B,cap,ratio,nuisance=0,nuisance_on='distractor',seed=0,T=12):
        self.D,self.B,self.cap,self.ratio,self.nuisance,self.nuisance_on,self.seed,self.T=D,B,cap,ratio,nuisance,nuisance_on,seed,T
        self.p=flip_p(cap); self.groups=groups_for(B,cap)
        rng=np.random.default_rng(seed)
        slots=[]
        for gi,g in enumerate(self.groups):
            for _ in range(L_PROBES):
                slots.append(dict(kind='info',group=gi,bits=g,raw_h=len(g)*1.0+(nuisance if nuisance_on=='info' else 0)))
        nd=int(ratio*B)
        for _ in range(nd):
            slots.append(dict(kind='distractor',group=-1,bits=(),raw_h=1.0+(nuisance if nuisance_on=='distractor' else 0)))
        perm=rng.permutation(len(slots)); self.slots=[slots[i] for i in perm]
        self.Q=len(self.slots)
    def key(self): return (self.D,self.B,self.cap,self.ratio,self.nuisance,self.nuisance_on,self.T)

# ---------- Exact oracle (depends only on D,B,cap,T; distractors never optimal) ----------
class Oracle:
    def __init__(self,D,B,cap,T=12):
        self.D,self.B,self.cap,self.T=D,B,cap,T; self.p=flip_p(cap)
        self.groups=groups_for(B,cap); self.G=len(self.groups)
        self.llr=math.log((1-self.p)/self.p)
        self._v={}; self._par={}
    def stage_q(self,s):
        q=1.0
        for x in s:
            post=1/(1+math.exp(-abs(x)*self.llr)); q*=post
        return q
    def _obs_outcomes(self,s,u,gi):
        g=self.groups[gi]; outs=[]
        for obs in itertools.product([0,1],repeat=len(g)):
            prob=1.0; ns=list(s)
            for bit,o in zip(g,obs):
                post=1/(1+math.exp(-s[bit]*self.llr))  # P(bit=1)
                po = post*((1-self.p) if o else self.p)+(1-post)*(self.p if o else (1-self.p))
                prob*=po; ns[bit]+= (1 if o else -1)
            nu=list(u); nu[gi]+=1
            outs.append((prob,tuple(ns),tuple(nu)))
        return outs
    def value(self,stage,s,u,rem):
        """max success prob; returns (value, action) action=('answer',) or ('query',gi)"""
        stages_left=self.D-stage
        if rem<stages_left: return (0.0,('answer',))
        key=(stage,s,u,rem)
        if key in self._v: return self._v[key]
        q=self.stage_q(s)
        if stage==self.D-1:
            best=(q,('answer',))
        else:
            nv,_=self.value(stage+1,tuple([0]*self.B),tuple([0]*self.G),rem-1)
            best=(q*nv,('answer',))
        if rem>stages_left:
            for gi in range(self.G):
                if u[gi]>=L_PROBES: continue
                val=sum(pr*self.value(stage,ns,nu,rem-1)[0] for pr,ns,nu in self._obs_outcomes(s,u,gi))
                if val>best[0]+1e-15: best=(val,('query',gi))
        self._v[key]=best; return best
    def max_success(self):
        return self.value(0,tuple([0]*self.B),tuple([0]*self.G),self.T)[0]
    def lam_opt(self,stage,s,u,mu):
        """Policy maximising A - mu*C (A=success prob from here, C=exp queries).
        Returns (A,C). Exact DP; answer rescales mu by 1/q."""
        key=(stage,s,u,round(mu,10))
        if key in self._par: return self._par[key]
        q=self.stage_q(s)
        if stage==self.D-1:
            best=(q,0.0)
        else:
            A,C=self.lam_opt(stage+1,tuple([0]*self.B),tuple([0]*self.G),mu/max(q,1e-15))
            best=(q*A,C)
        best_obj=best[0]-mu*best[1]
        for gi in range(self.G):
            if u[gi]>=L_PROBES: continue
            A=0.0; C=1.0
            for pr,ns,nu in self._obs_outcomes(s,u,gi):
                a,c=self.lam_opt(stage,ns,nu,mu); A+=pr*a; C+=pr*c
            if A-mu*C>best_obj+1e-15:
                best=(A,C); best_obj=A-mu*C
        self._par[key]=best; return best
    def c_star(self,eps=0.10):
        """Symmetric per-stage allocation coordinate (disclosed deviation from
        global optimum): total = D * c_stage, c_stage = min expected queries
        for stage success >= (1-eps)^(1/D), exact single-stage Lagrangian DP
        with convex (randomized) interpolation."""
        target=(1-eps)**(1.0/self.D)
        single=get_oracle(1,self.B,self.cap,self.T) if self.D!=1 else self
        A0,C0=single.lam_opt(0,tuple([0]*self.B),tuple([0]*len(single.groups)),0.0)
        maxs=A0**self.D
        if A0<target-1e-12:
            return dict(status='INFEASIBLE_AT_0.90',c_star=None,max_success_unbounded=maxs,frontier=[(A0,C0)])
        lo,hi=0.0,1.0
        while single.lam_opt(0,tuple([0]*self.B),tuple([0]*len(single.groups)),hi)[0]>=target:
            hi*=2
            if hi>1e6: break
        for _ in range(45):
            mid=(lo+hi)/2
            A,C=single.lam_opt(0,tuple([0]*self.B),tuple([0]*len(single.groups)),mid)
            if A>=target: lo=mid
            else: hi=mid
        A1,C1=single.lam_opt(0,tuple([0]*self.B),tuple([0]*len(single.groups)),lo)
        A2,C2=single.lam_opt(0,tuple([0]*self.B),tuple([0]*len(single.groups)),hi)
        c=C1+(C2-C1)*(target-A1)/(A2-A1) if A1>A2 else min(C1,C2)
        return dict(status='FEASIBLE',c_star=self.D*c,c_stage=c,max_success_unbounded=maxs,frontier=[(A1,C1),(A2,C2)])
    def fano_bound(self,eps=0.10):
        HY=self.D*self.B; Y=2**(self.D*self.B); imax=realized_mi_prior(self.B,self.cap)
        num=max(0.0,HY-h2(eps)-eps*math.log2(max(Y-1,1)))
        return num/imax if imax>0 else float('inf')

def _prune(pts):
    pts=sorted(set((round(s,12),round(c,12)) for s,c in pts))
    out=[]
    for s,c in pts:
        if any(s2>=s-1e-12 and c2<=c+1e-12 and (s2>s+1e-12 or c2<c-1e-12) for s2,c2 in pts if (s2,c2)!=(s,c)):
            continue
        out.append((s,c))
    # cap size: keep hull-ish extremes if huge
    if len(out)>200:
        out=sorted(out)[::max(1,len(out)//200)]
    return out

_oracles={}
def get_oracle(D,B,cap,T=12):
    k=(D,B,cap,T)
    if k not in _oracles: _oracles[k]=Oracle(D,B,cap,T)
    return _oracles[k]

def pass_at_k(n,c,k):
    if k>n: raise ValueError('k>n')
    if n-c<k: return 1.0
    return 1-math.comb(n-c,k)/math.comb(n,k)

# ---------- Batched rollout engine ----------
# Feature layout for learned linear policy (per action incl. answer at index Q)
FEAT_DIM=14
def action_features(state_feats, raw_h, is_answer, used_frac):
    """state_feats [N,6]: entropy_norm,maxpost,rem_frac,stage_frac,B_norm,cap_norm
       raw_h [N,Q+1], is_answer [Q+1], used_frac [N,1] -> [N,Q+1,F]"""
    N,A=raw_h.shape
    ent=state_feats[:,0:1]; mp=state_feats[:,1:2]; rem=state_feats[:,2:3]; stg=state_feats[:,3:4]
    bn=state_feats[:,4:5]; cn=state_feats[:,5:6]
    isa=np.broadcast_to(is_answer,(N,A)).astype(float)
    rh=raw_h/4.0
    ones=np.ones_like(rh)
    feats=np.stack([ones*(1-isa), isa, rh, rh*rh, ent*ones, mp*ones, rem*ones, stg*ones,
                    bn*ones, cn*ones, rh*ent, isa*mp, isa*(1-rem), np.broadcast_to(used_frac,(N,A))],axis=-1)
    return feats

def rollout(tasks, policy, n_roll=64, seed=0, weights=None, collect=False):
    """tasks: list[Task] same D,B,cap,T (menu may differ). Returns per-episode arrays + optional traces.
    policy in {random,greedy_task,greedy_raw,oracle,learned}"""
    rng=np.random.default_rng(seed)
    D,B,cap,T=tasks[0].D,tasks[0].B,tasks[0].cap,tasks[0].T
    p=flip_p(cap); llr=math.log((1-p)/p)
    Q=max(t.Q for t in tasks); NT=len(tasks); N=NT*n_roll
    tidx=np.repeat(np.arange(NT),n_roll)
    # menu arrays [N,Q]
    kind=np.zeros((N,Q),dtype=int)  #1 info 0 distractor/pad
    group=np.full((N,Q),-1,dtype=int); raw_h=np.zeros((N,Q))
    bit_idx=np.full((N,Q,2),-1,dtype=int); valid=np.zeros((N,Q),dtype=bool)
    for ti,t in enumerate(tasks):
        rows=np.where(tidx==ti)[0]
        for qi,s in enumerate(t.slots):
            valid[rows,qi]=True; raw_h[rows,qi]=s['raw_h']; group[rows,qi]=s['group']
            if s['kind']=='info':
                kind[rows,qi]=1
                for j,b in enumerate(s['bits']): bit_idx[rows,qi,j]=b
    hidden=rng.integers(0,2,size=(N,D,B))
    stage=np.zeros(N,dtype=int); logodds=np.zeros((N,B)); used=np.zeros((N,Q),dtype=bool)
    alive=np.ones(N,dtype=bool); success=np.zeros(N,dtype=bool)
    queries=np.zeros(N,dtype=int); useless=np.zeros(N,dtype=int)
    cum_mi=np.zeros(N); raw_sum=np.zeros(N)
    oracle=get_oracle(D,B,cap,T) if policy=='oracle' else None
    # oracle state tracking: net counts s and used per group
    s_net=np.zeros((N,B),dtype=int); u_grp=np.zeros((N,len(tasks[0].groups)),dtype=int)
    traces=[]
    for step in range(T):
        if not alive.any(): break
        rem=T-step; stages_left=D-stage
        post=1/(1+np.exp(-logodds))
        maxpost=np.prod(np.maximum(post,1-post),axis=1)
        ent=h2(post).sum(axis=1)/B
        # MI per slot
        mi=np.zeros((N,Q))
        for j in range(2):
            bi=bit_idx[:,:,j]; mask=bi>=0
            if mask.any():
                pb=np.zeros((N,Q)); pb[mask]=post[np.arange(N)[:,None].repeat(Q,1)[mask],bi[mask]]
                po1=pb*(1-p)+(1-pb)*p
                h_obs=h2(po1)
                h_cond=h2(p)
                mi+=np.where(mask,h_obs-h_cond,0.0)
        force_answer=(rem<=stages_left)
        # choose action: 0..Q-1 query, Q answer
        act=np.full(N,Q,dtype=int)
        avail=valid & ~used
        if policy=='random':
            scores=np.where(avail,rng.random((N,Q)),-1)
            best=np.argmax(scores,axis=1); has=avail.any(axis=1)
            choose_q=has & ~force_answer & (rng.random(N)< Q/(Q+1))
            act=np.where(choose_q,best,Q)
        elif policy in ('greedy_task','greedy_raw'):
            score=mi if policy=='greedy_task' else raw_h.copy()
            score=np.where(avail,score,-1e9)
            best=np.argmax(score,axis=1); bestv=score[np.arange(N),best]
            thresh=1e-9 if policy=='greedy_task' else 0.0
            choose_q=(bestv>thresh)&(maxpost<0.99)&~force_answer&avail.any(axis=1)
            act=np.where(choose_q,best,Q)
        elif policy=='oracle':
            for i in np.where(alive)[0]:
                if force_answer[i]: act[i]=Q; continue
                _,a=oracle.value(int(stage[i]),tuple(s_net[i]),tuple(u_grp[i]),rem)
                if a[0]=='answer': act[i]=Q
                else:
                    cand=np.where(avail[i]&(group[i]==a[1]))[0]
                    act[i]=cand[0] if len(cand) else Q
        elif policy=='learned':
            sf=np.stack([ent,maxpost,np.full(N,rem/T),stage/max(D,1),np.full(N,B/4),np.full(N,cap/2)],axis=1)
            rh=np.concatenate([raw_h,np.zeros((N,1))],axis=1)
            isa=np.zeros(Q+1); isa[Q]=1
            feats=action_features(sf,rh,isa,(queries/max(T,1))[:,None])
            logits=feats@weights
            mask=np.concatenate([avail,np.ones((N,1),dtype=bool)],axis=1)
            mask[force_answer,:Q]=False
            logits=np.where(mask,logits,-1e9)
            logits=logits-logits.max(axis=1,keepdims=True)
            probs=np.exp(logits); probs/=probs.sum(axis=1,keepdims=True)
            u=rng.random(N); act=(np.cumsum(probs,axis=1)<u[:,None]).sum(axis=1)
            act=np.minimum(act,Q)
            if collect:
                traces.append(dict(feats=feats,probs=probs,act=act.copy(),alive=alive.copy(),mask=mask))
        else: raise ValueError(policy)
        act=np.where(alive,act,Q)
        is_q=alive&(act<Q)
        if collect and policy!='learned':
            sf=np.stack([ent,maxpost,np.full(N,rem/T),stage/max(D,1),np.full(N,B/4),np.full(N,cap/2)],axis=1)
            rh=np.concatenate([raw_h,np.zeros((N,1))],axis=1); isa=np.zeros(Q+1); isa[Q]=1
            feats=action_features(sf,rh,isa,(queries/max(T,1))[:,None])
            mask=np.concatenate([avail,np.ones((N,1),dtype=bool)],axis=1); mask[force_answer,:Q]=False
            traces.append(dict(feats=feats,act=act.copy(),alive=alive.copy(),mask=mask))
        # execute queries
        idx=np.where(is_q)[0]
        if len(idx):
            q=act[idx]; used[idx,q]=True; queries[idx]+=1
            cum_mi[idx]+=mi[idx,q]; raw_sum[idx]+=raw_h[idx,q]
            useless[idx]+= (kind[idx,q]==0)
            for j in range(2):
                bi=bit_idx[idx,q,j]; m=bi>=0
                if m.any():
                    ii=idx[m]; bb=bi[m]
                    true_bit=hidden[ii,stage[ii],bb]
                    flip=(rng.random(len(ii))<p).astype(int)
                    obs=true_bit^flip
                    logodds[ii,bb]+=(2*obs-1)*llr
                    s_net[ii,bb]+=(2*obs-1)
            gi=group[idx,q]; m=gi>=0
            if m.any(): u_grp[idx[m],gi[m]]+=1
        # execute answers
        idx=np.where(alive&(act==Q))[0]
        if len(idx):
            guess=(logodds[idx]>0).astype(int)
            correct=np.all(guess==hidden[idx,stage[idx]],axis=1)
            last=stage[idx]==D-1
            success[idx[correct&last]]=True
            done=idx[(~correct)|last]
            alive[done]=False
            adv=idx[correct&~last]
            stage[adv]+=1; logodds[adv]=0; s_net[adv]=0; u_grp[adv]=0; used[adv]=False
    out=dict(task_idx=tidx,success=success,queries=queries,useless=useless,cum_mi=cum_mi,raw_sum=raw_sum)
    if collect: out['traces']=traces; out['hidden']=hidden
    return out
