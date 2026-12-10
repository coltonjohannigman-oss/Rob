import pickle, numpy as np
from scipy.stats import norm
EV=pickle.load(open('ev.pkl','rb')); db=pickle.load(open('db.pkl','rb'))
def bs(S,K,T,v,r=0.04):
    if T<=0: return max(S-K,0.0)
    d1=(np.log(S/K)+(r+v*v/2)*T)/(v*np.sqrt(T)); d2=d1-v*np.sqrt(T)
    return S*norm.cdf(d1)-K*np.exp(-r*T)*norm.cdf(d2)
S0=93.86; sig_l=0.029; DTE=36
legs={'95C single':[(95,1)],'95/105 call spread':[(95,1),(105,-1)]}
mkt={'95C single':5.08,'95/105 call spread':5.08-1.77}
# event sample: gap-down-and-follow in a falling tape (LULU's pattern) + random falling-tape days (no-edge control)
ev=[e for e in EV if e['typ']=='gapDN_follow' and e['reg']==1 and not e['big']]
zev=np.array([[f/e['sig'] for f in e['fw']] for e in ev])
# control: random falling-tape days from the same universe
q=db['QQQ']; qc=np.array([b[4] for b in q]); k=2/21; e=qc[0]; qe=[]
for x in qc: e=x*k+e*(1-k); qe.append(e)
qreg={q[i][0]:int(qc[i]<qe[i] and qe[i]<qe[i-3]) for i in range(25,len(q))}
rng=np.random.default_rng(3); ctl=[]
for s,b in db.items():
    if s in('QQQ','SPY','IWM','SMH','XLK','IGV'): continue
    c=np.array([x[4] for x in b]); lr=np.diff(np.log(c),prepend=np.log(c[0]))
    for t in rng.choice(np.arange(80,len(c)-21),60,replace=False):
        if qreg.get(b[t][0])!=1: continue
        sg=lr[t-60:t].std(); ctl.append([np.log(c[t+h]/c[t])/sg for h in (1,5,10,20)])
zctl=np.array(ctl)
def run(Z,lab,exit_iv):
    print(f"\n{lab}  (n={len(Z)}, exit IV {int(exit_iv*100)}%)")
    for name,L in legs.items():
        cost=mkt[name]
        for hi,hd in ((2,10),(3,20)):
            ST=S0*np.exp(Z[:,hi]*sig_l)
            val=np.array([sum(n*bs(s,K,(DTE-hd*7/5)/365,exit_iv) for K,n in L) for s in ST])
            # exit at the bid side: subtract half the quoted spread per leg (~$0.15 per leg)
            val=val-0.15*len(L)
            pnl=(val-cost)/cost
            print(f"  {name:20} exit day {hd:2d}: mean {100*pnl.mean():+6.1f}%  median {100*np.median(pnl):+6.1f}%  win {100*(pnl>0).mean():3.0f}%  >+50% {100*(pnl>0.5).mean():3.0f}%  <-50% {100*(pnl<-0.5).mean():3.0f}%")
run(zev,"LULU-type events (gap down + follow-through, falling tape)",0.40)
run(zev,"same events, IV unchanged",0.45)
run(zctl,"CONTROL: random falling-tape days (no edge)",0.40)
