import pickle, numpy as np, sys
exec(open(sys.argv[1]).read().split("# library")[0].replace("sys.argv[1]","'%s/db.pkl'"%sys.argv[2]).replace("sys.argv[2]","'%s/live.json'"%sys.argv[2]))
lib=[]
for s,x in S.items():
    n=len(x['c'])
    for t in range(260,n-21):
        r=feat(s,t)
        if r is None: continue
        v,sig=r
        lib.append((s,t,x['d'][t],qreg.get(x['d'][t],-1),v,[np.log(x['c'][t+h]/x['c'][t])/sig for h in (5,10,20)]))
V=np.array([z[4] for z in lib]); FW=np.array([z[5] for z in lib]); REG=np.array([z[3] for z in lib]); D=np.array([z[2] for z in lib]); SYM=np.array([z[0] for z in lib])
rng=np.random.default_rng(7)
cand=np.where((REG==1)&(D>='2022-01-01')&(D<='2026-10-31'))[0]
Q=rng.choice(cand,1500,replace=False)
pred=[];real=[];zs=[]
for qi in Q:
    dq=D[qi]
    # only windows whose 20d outcome was known before the query date (no lookahead), same regime
    import datetime
    cut=(datetime.date.fromisoformat(dq)-datetime.timedelta(days=31)).isoformat()
    m=np.where((REG==1)&(D<cut))[0]
    if len(m)<2000: continue
    dist=((V[m]-V[qi])**2).sum(1); o=m[np.argsort(dist)[:200]]
    pick=[];used={}
    for j in o:
        if any(abs(lib[j][1]-u)<15 for u in used.get(SYM[j],[])): continue
        pick.append(j); used.setdefault(SYM[j],[]).append(lib[j][1])
        if len(pick)==50: break
    f=FW[pick]; b=FW[m].mean(0)
    pred.append(f.mean(0)-b); zs.append((f.mean(0)-b)/(f.std(0)/np.sqrt(50))); real.append(FW[qi]-b)
pred=np.array(pred);real=np.array(real);zs=np.array(zs)
print("queries",len(pred))
for k,h in enumerate((5,10,20)):
    ic=np.corrcoef(pred[:,k],real[:,k])[0,1]
    hi=zs[:,k]>2; lo=zs[:,k]<-2
    print(f"{h:2d}d: IC {ic:+.3f} | z>+2: n={hi.sum():3d} realized mean {real[hi,k].mean():+.2f}s, up-vs-base {100*(real[hi,k]>0).mean():.0f}% | z<-2: n={lo.sum():3d} realized {real[lo,k].mean():+.2f}s, down-vs-base {100*(real[lo,k]<0).mean():.0f}% | all: realized sd {real[:,k].std():.2f}s")
