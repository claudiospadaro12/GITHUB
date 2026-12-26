import sys,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import motore_breakout_d1_v2 as M
M.GAPFIX=True
def artu():
    out=[]; k,m=1.0,3
    for i in range(70,M.nd-1):
        if M.wd[i]>=5 or np.isnan(M.atr[i-1]): continue
        if not (M.rng_[i-1]<0.8*M.atr[i-1]): continue
        hh,ll=M.levels('P3',i); s,e=M.first[i],M.last[i]; hi=M.H[s:e]; lo=M.L[s:e]
        tb=np.argmax(hi>=hh) if (not np.isnan(hh) and (hi>=hh).any()) else -1
        ts=np.argmax(lo<=ll) if (not np.isnan(ll) and (lo<=ll).any()) else -1
        if tb<0 and ts<0: continue
        if tb>=0 and (ts<0 or tb<=ts): side=1; t=tb; px=hh
        else: side=-1; t=ts; px=ll
        px=max(px,M.O[s+t]) if side==1 else min(px,M.O[s+t])
        sl=k*M.atr[i-1]; slp=px-side*sl; tpp=px+side*m*sl; j0=s+t
        h2=M.H[j0:e]; l2=M.L[j0:e]
        if side==1: hs=np.nonzero(l2<=slp)[0]; ht=np.nonzero(h2>=tpp)[0]
        else: hs=np.nonzero(h2>=slp)[0]; ht=np.nonzero(l2<=tpp)[0]
        a1=hs[0] if len(hs) else 10**9; a2=ht[0] if len(ht) else 10**9
        if a1<=a2 and a1<10**9: ex=slp; q=a1; kind='sl'
        elif a2<a1: ex=tpp; q=a2; kind='tp'
        else: ex=M.C[e-1]; q=len(h2)-1; kind='eod'
        ext=l2[:q+1].min() if side==1 else h2[:q+1].max()
        R=(side*(ex-px)-M.COST)/sl; fmin=min((side*(ext-px)-M.COST)/sl,R)
        out.append((pd.Timestamp(np.datetime64(M.UD[i],'D')),R,fmin,sl,kind))
    return out
o=artu(); df=pd.DataFrame(o,columns=['d','R','fmin','sl','kind']); df.to_csv('/tmp/claude-0/s/543974571352/scratchpad/artu_trades.csv',index=False)
print(len(df),df.d.min(),df.d.max(),df.sl.describe())
