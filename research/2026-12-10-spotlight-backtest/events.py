import pickle, numpy as np
db=pickle.load(open('db.pkl','rb'))
def ema(x,n):
    k=2/(n+1); out=np.empty_like(x); e=x[0]
    for i,v in enumerate(x): e=v*k+e*(1-k); out[i]=e
    return out
q=db['QQQ']; qc=np.array([b[4] for b in q]); qe=ema(qc,20); qd=[b[0] for b in q]
qreg={qd[i]:int(qc[i]<qe[i] and qe[i]<qe[i-3]) for i in range(25,len(qd))}
EV=[]; BASE=[]
ETF={'QQQ','SPY','IWM','SMH','XLK','IGV'}
for s,b in db.items():
    if s in ETF: continue
    d=[x[0] for x in b]; o,h,l,c,v=[np.array([x[k] for x in b]) for k in (1,2,3,4,5)]
    lr=np.diff(np.log(c),prepend=np.log(c[0])); e50=ema(c,50)
    for t in range(60,len(c)-21):
        sig=lr[t-60:t].std(); av=v[t-50:t].mean()
        if sig<=0 or av<=0: continue
        fw=[np.log(c[t+k]/c[t]) for k in (1,5,10,20)]
        reg=qreg.get(d[t],-1)
        BASE.append((reg,fw,sig))
        g=o[t]/c[t-1]-1
        if abs(g)<max(0.03,1.0*sig) or v[t]<2*av: continue
        rng=h[t]-l[t]
        if rng<=0: continue
        loc=(c[t]-l[t])/rng
        typ=None
        if g>0 and c[t]<o[t] and loc<0.4: typ='gapUP_fade'          # AVGO today
        elif g>0 and c[t]>=o[t] and loc>0.6: typ='gapUP_hold'
        elif g<0 and c[t]>o[t] and loc>0.6: typ='gapDN_reverse'      # ADBE today
        elif g<0 and c[t]<o[t] and loc<0.4: typ='gapDN_follow'       # CIEN/LULU today
        if typ is None: continue
        big = (c[t]/c[t-1]-1)<=-0.15
        # persona-style next-day trigger entries
        trig=None
        if typ in('gapUP_fade','gapDN_follow'):   # put: break of day-1 low within next 3 days
            for k in range(1,4):
                if l[t+k]<l[t]: trig=(t+k,l[t]); break
        else:                                      # call: break of day-1 high within next 3 days
            for k in range(1,4):
                if h[t+k]>h[t]: trig=(t+k,h[t]); break
        tr=None
        if trig:
            tk,px=trig
            tr=[np.log(c[tk+k]/px) if tk+k<len(c) else np.nan for k in (5,10)]
        EV.append(dict(s=s,d=d[t],typ=typ,reg=reg,g=g,day=c[t]/c[t-1]-1,fw=fw,sig=sig,trend=c[t]>e50[t],big=big,trig=tr))
B=np.array([x[1] for x in BASE if x[0]==1]); Ball=np.array([x[1] for x in BASE])
print(f"baseline falling-tape mean fwd 1/5/10/20d: {np.round(100*B.mean(0),2)}%  (all days {np.round(100*Ball.mean(0),2)}%)  n={len(B)}")
def show(sel,lab):
    f=np.array([e['fw'] for e in sel])
    if len(f)<8: print(f"{lab:48} n={len(f)} (too few)"); return
    m=100*f.mean(0); up=100*(f>0).mean(0); se=100*f.std(0)/np.sqrt(len(f))
    tr=[e['trig'] for e in sel if e['trig']]; tr=np.array([x for x in tr if not np.isnan(x[1])])
    trs="" if len(tr)<8 else f" | trigger-entry n={len(tr)} 10d mean {100*tr[:,1].mean():+5.1f}% up {100*(tr[:,1]>0).mean():3.0f}%"
    print(f"{lab:48} n={len(f):4d} | 5d {m[1]:+5.1f}% (up {up[1]:3.0f}%) | 10d {m[2]:+5.1f}% ±{se[2]:.1f} (up {up[2]:3.0f}%) | 20d {m[3]:+5.1f}% (up {up[3]:3.0f}%){trs}")
for typ in ('gapUP_fade','gapUP_hold','gapDN_reverse','gapDN_follow'):
    for reg,rl in ((1,'falling tape'),(0,'rising tape')):
        show([e for e in EV if e['typ']==typ and e['reg']==reg and not e['big']],f"{typ} / {rl}")
    show([e for e in EV if e['typ']==typ and e['reg']==1 and not e['big'] and not e['trend']],f"{typ} / falling tape / stock < 50EMA")
    show([e for e in EV if e['typ']==typ and e['reg']==1 and not e['big'] and e['trend']],f"{typ} / falling tape / stock > 50EMA")
show([e for e in EV if e['big'] and e['reg']==1],"day loss >15% (flush) / falling tape")
pickle.dump(EV,open('ev.pkl','wb'))
