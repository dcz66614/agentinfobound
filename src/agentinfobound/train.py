import numpy as np, itertools
from .core import Task, rollout, FEAT_DIM
def train_cells():
    cells=[]
    for D,B,cap,ratio in itertools.product([1,2,4],[1,2,3],[0.5,1.0,2.0],[0,1]):
        if B==1 and cap==2.0: continue
        cells.append((D,B,cap,ratio))
    return cells
def softmax_masked(logits,mask):
    logits=np.where(mask,logits,-1e9); logits=logits-logits.max(axis=1,keepdims=True)
    p=np.exp(logits); p=np.where(mask,p,0); p/=p.sum(axis=1,keepdims=True); return p
def train_sft(seed=0,epochs=250,lr=0.05):
    rng=np.random.default_rng(seed); w=rng.normal(0,0.01,FEAT_DIM)
    Xs,ys,ms=[],[],[]
    for ci,(D,B,cap,ratio) in enumerate(train_cells()):
        tasks=[Task(D,B,cap,ratio,seed=500000+seed*10000+ci*10+i) for i in range(2)]
        r=rollout(tasks,'oracle',n_roll=32,seed=seed*100+ci,collect=True)
        for tr in r['traces']:
            alive=tr['alive']
            Xs.append(tr['feats'][alive]); ys.append(tr['act'][alive]); ms.append(tr['mask'][alive])
    # pad action dim to max
    A=max(x.shape[1] for x in Xs)
    X=np.zeros((sum(len(x) for x in Xs),A,FEAT_DIM)); y=np.concatenate(ys); m=np.zeros((len(y),A),dtype=bool)
    off=0
    for x,mm in zip(Xs,ms):
        X[off:off+len(x),:x.shape[1]]=x; m[off:off+len(x),:x.shape[1]]=mm; off+=len(x)
    # answer label is at original Q index, already in y; padded actions masked
    mt=np.zeros_like(w); vt=np.zeros_like(w)
    for ep in range(epochs):
        logits=X@w; p=softmax_masked(logits,m)
        grad=np.zeros_like(w)
        onehot=np.zeros_like(p); onehot[np.arange(len(y)),y]=1
        dlogits=(p-onehot)/len(y)
        grad=np.einsum('na,naf->f',dlogits,X)+1e-4*w
        mt=0.9*mt+0.1*grad; vt=0.999*vt+0.001*grad**2
        w-=lr*(mt/(1-0.9**(ep+1)))/(np.sqrt(vt/(1-0.999**(ep+1)))+1e-8)
    acc=float(np.mean(np.argmax(np.where(m,X@w,-1e9),axis=1)==y))
    return w,dict(train_states=int(len(y)),train_action_acc=acc)
def train_rl(seed=0,rounds=120,lr=0.03,clip=0.2):
    rng=np.random.default_rng(seed); w=rng.normal(0,0.01,FEAT_DIM)
    cells=train_cells(); hist=[]; mt=np.zeros_like(w); vt=np.zeros_like(w); step=0
    for rd in range(rounds):
        # sample subset of cells each round
        idx=rng.choice(len(cells),size=12,replace=False)
        allX,allA,allM,allAdv,allOld=[],[],[],[],[]
        for ci in idx:
            D,B,cap,ratio=cells[ci]
            tasks=[Task(D,B,cap,ratio,seed=600000+seed*10000+ci*10+i) for i in range(2)]
            r=rollout(tasks,'learned',n_roll=32,seed=int(rng.integers(1e9)),weights=w,collect=True)
            ret=r['success'].astype(float)-0.01*r['queries']
            adv=ret-ret.mean()
            for tr in r['traces']:
                alive=tr['alive']
                allX.append(tr['feats'][alive]); allA.append(tr['act'][alive]); allM.append(tr['mask'][alive])
                allAdv.append(adv[alive]); allOld.append(tr['probs'][alive])
        A=max(x.shape[1] for x in allX); n=sum(len(x) for x in allX)
        X=np.zeros((n,A,FEAT_DIM)); m=np.zeros((n,A),dtype=bool); old=np.zeros((n,A))
        y=np.concatenate(allA); adv=np.concatenate(allAdv); off=0
        for x,mm,oo in zip(allX,allM,allOld):
            X[off:off+len(x),:x.shape[1]]=x; m[off:off+len(x),:x.shape[1]]=mm; old[off:off+len(x),:x.shape[1]]=oo; off+=len(x)
        adv=(adv-adv.mean())/(adv.std()+1e-8)
        oldp=old[np.arange(n),y]
        for ep in range(4):
            p=softmax_masked(X@w,m); pa=p[np.arange(n),y]
            ratio=pa/np.maximum(oldp,1e-12)
            clipped=np.clip(ratio,1-clip,1+clip)
            active=np.where(adv>=0,ratio<=1+clip,ratio>=1-clip)
            coef=np.where(active,adv*ratio,0.0)/n
            onehot=np.zeros_like(p); onehot[np.arange(n),y]=1
            dlogits=coef[:,None]*(onehot-p)
            grad=np.einsum('na,naf->f',dlogits,X)-1e-4*w
            step+=1; mt=0.9*mt+0.1*grad; vt=0.999*vt+0.001*grad**2
            w+=lr*(mt/(1-0.9**step))/(np.sqrt(vt/(1-0.999**step))+1e-8)
        hist.append(float(np.mean(adv)))
    return w,dict(rounds=rounds)
