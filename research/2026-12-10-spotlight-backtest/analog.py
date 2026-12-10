import pickle, numpy as np, json, sys
db=pickle.load(open(sys.argv[1],'rb'))
live=json.load(open(sys.argv[2]))
L=30; H=[5,10,20]; K=50
def ema(x,n):
    k=2/(n+1); out=np.empty_like(x); e=x[0]
    for i,v in enumerate(x): e=v*k+e*(1-k); out[i]=e
    return out
S={}
for s,b in db.items():
    d=[x[0] for x in b]; c=np.array([x[4] for x in b]); hi=np.array([x[2] for x in b]); lo=np.array([x[3] for x in b])
    if s in live:
        d=d+['2026-12-10']; c=np.append(c,live[s]); hi=np.append(hi,max(live[s],c[-2])); lo=np.append(lo,min(live[s],c[-2]))
    S[s]=dict(d=d,c=c,h=hi,l=lo,e20=ema(c,20),e50=ema(c,50),lr=np.diff(np.log(c),prepend=np.log(c[0])))
# QQQ regime by date
q=S['QQQ']; qreg={}
for i in range(25,len(q['c'])):
    qreg[q['d'][i]] = int(q['c'][i]<q['e20'][i] and q['e20'][i]<q['e20'][i-3])  # 1 = falling tape
def feat(s,t):
    x=S[s]; c=x['c']
    if t<260: return None
    sig=np.std(x['lr'][t-59:t+1])
    if sig<=0: return None
    path=np.log(c[t-L+1:t+1]/c[t])/sig
    f=[(c[t]/x['e50'][t]-1)/sig, np.log(c[t]/c[t-63])/(sig*np.sqrt(63)), max(np.log(c[t]/c[t-251:t+1].max())/sig,-15)/3, x['lr'][t]/sig]
    return np.concatenate([path, 2.0*np.array(f)]), sig
# library
lib=[]
for s,x in S.items():
    if s in ('QQQ','SPY','IWM','XLK','SMH','IGV'): pass
    n=len(x['c'])
    for t in range(260,n-max(H)-1):
        r=feat(s,t)
        if r is None: continue
        v,sig=r
        fw=[np.log(x['c'][t+h]/x['c'][t])/sig for h in H]
        lib.append((s,t,x['d'][t],qreg.get(x['d'][t],-1),v,fw,sig))
V=np.array([z[4] for z in lib]); FW=np.array([z[5] for z in lib]); REG=np.array([z[3] for z in lib]); SYM=np.array([z[0] for z in lib]); TT=np.array([z[1] for z in lib])
base=FW[REG==1].mean(0); basesd=FW[REG==1].std(0)
print(f"library {len(lib)} windows; baseline (falling-tape days) fwd 5/10/20d in sigma units: {np.round(base,2)}")
res={}
for s in sys.argv[3].split(','):
    x=S[s]; t=len(x['c'])-1; v,sig=feat(s,t)
    m=(REG==1)&~((SYM==s)&(TT>t-80))
    idx=np.where(m)[0]; dist=np.sqrt(((V[idx]-v)**2).sum(1)); order=idx[np.argsort(dist)]
    pick=[]; used={}
    for j in order:
        sj,tj=SYM[j],TT[j]
        if any(abs(tj-u)<15 for u in used.get(sj,[])): continue
        pick.append(j); used.setdefault(sj,[]).append(tj)
        if len(pick)==K: break
    f=FW[pick]
    mean=f.mean(0); z=(mean-base)/(f.std(0)/np.sqrt(K))
    up=(f>0).mean(0)
    pct=lambda u: 100*(np.exp(u*sig)-1)
    res[s]=dict(sig=sig,mean=mean.tolist(),z=z.tolist(),up=up.tolist(),med=np.median(f,0).tolist(),pick=[(SYM[j],lib[j][2]) for j in pick[:8]],
               p10=pct(np.percentile(f[:,1],10)),p90=pct(np.percentile(f[:,1],90)),picks=[int(j) for j in pick])
    print(f"{s:5} sig {100*sig:4.1f}%/d | 10d mean {pct(mean[1]):+5.1f}% med {pct(np.median(f[:,1])):+5.1f}% up {100*up[1]:3.0f}% z {z[1]:+4.1f} | 20d mean {pct(mean[2]):+5.1f}% up {100*up[2]:3.0f}% z {z[2]:+4.1f} | 5d z {z[0]:+4.1f} | p10/p90 10d {res[s]['p10']:+5.1f}/{res[s]['p90']:+5.1f}%")
pickle.dump(dict(res=res,lib=[(z[0],z[1],z[2]) for z in lib]),open(sys.argv[4],'wb'))
