# Numbers for the pages control, threats, score. python3 more.py  (numpy, scipy)
import numpy as np, json
from scipy import stats
g=np.random.default_rng(20270101); n=300; R=20000; out={}
T=g.integers(1,17,(R,n)); A=g.integers(1,17,(R,n)); B=g.integers(1,17,(R,n))
only=((A==T)&(B!=T)).sum(1); oth=((B==T)&(A!=T)).sum(1); out["discordant_mean"]=float((only+oth).mean())
out["quantum_ahead_hits"]=float((only>oth).mean()); out["tie_hits"]=float((only==oth).mean())
def mc(h):
    K=g.random((R,n))<(h-1/16)*16/15; A=np.where(K,T,g.integers(1,17,(R,n)))
    a=((A==T)&(B!=T)).sum(1); b=((B==T)&(A!=T)).sum(1); p=stats.binom.sf(a-1,a+b,.5); own=(A==T).sum(1)>=31
    return float((p<=.01).mean()), float(own.mean())
out["power_vs_control_and_own"]={h:mc(h) for h in (.0625,.1,.125,.15)}
# an oracle that knows k answers exactly and guesses the rest
def knows(k):
    A=g.integers(1,17,(R,n)); A[:,:k]=T[:,:k]; d=np.abs(A-T); z=d.mean(1)
    return float(((A==T).sum(1)>=31).mean()), float(z.mean())
out["knows"]={k:knows(k) for k in (0,5,10,15,20,25,30)}
# errors of observation: a share e of the observed ranges is replaced by a random one, oracle at h=.125
def err(e):
    K=g.random((R,n))<(.125-1/16)*16/15; A=np.where(K,T,g.integers(1,17,(R,n))); O=np.where(g.random((R,n))<e,g.integers(1,17,(R,n)),T)
    return float(((A==O).sum(1)>=31).mean())
out["observation_error_power"]={e:err(e) for e in (0,.02,.05,.1,.2)}
# selective voiding: a biased reader voids a share v of the misses
def void(v):
    A=g.integers(1,17,(R,n)); hit=A==T; drop=(~hit)&(g.random((R,n))<v); m=n-drop.sum(1); h=hit.sum(1)
    return float((stats.binom.sf(h-1,m,1/16)<=.005).mean()), float((stats.binom.sf(h-1,n,1/16)<=.005).mean())
out["void_misses"]={v:void(v) for v in (0,.02,.05,.1,.2)}
# reader who shifts an observation one range towards the reading with probability q
def shift(q):
    A=g.integers(1,17,(R,n)); s=np.sign(A-T); O=T+np.where(g.random((R,n))<q,s,0); d=np.abs(A-O).mean(1)
    return float((d<=4.767).mean()), float(((A==O).sum(1)>=31).mean())
out["shift"]={q:shift(q) for q in (0,.02,.05,.1,.2)}
json.dump(out,open("more.json","w"),indent=1); print(json.dumps(out,indent=0))
