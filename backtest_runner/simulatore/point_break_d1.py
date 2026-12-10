"""Point Break (Bertacchi) D1: traduzione meccanica. Criteri: report/POINT_BREAK_CRITERI_2026-12-10.md"""
import sys,glob,os,warnings,time;warnings.filterwarnings('ignore')
import numpy as np,pandas as pd
D='/tmp/claude-0/d1/'
HOLD=30;E=10
def load(f):
    d=pd.read_csv(f,sep=';',parse_dates=['date']).set_index('date')
    d=d[(d.high>=d.low)&(d.close>0)]; d=d[~d.index.duplicated()]
    return d[['open','high','low','close']].astype(float)
def prep(d,mirror):
    x=d if not mirror else pd.DataFrame({'open':-d.open,'high':-d.low,'low':-d.high,'close':-d.close},index=d.index)
    m=x.close.rolling(37).mean(); sd=x.close.rolling(37).std(ddof=0)
    pc=x.close.shift(1); tr=pd.concat([x.high-x.low,(x.high-pc).abs(),(x.low-pc).abs()],axis=1).max(axis=1)
    ll=x.low.rolling(5).min(); hh=x.high.rolling(5).max(); rk=100*(x.close-ll)/(hh-ll).replace(0,np.nan)
    return dict(O=x.open.values,H=x.high.values,L=x.low.values,C=x.close.values,U=(m+1.4*sd).values,M=m.values,A=tr.rolling(14).mean().values,K=rk.rolling(3).mean().values,idx=d.index)
def pivots(C,k):
    n=len(C); p=np.zeros(n,bool)
    for i in range(k,n-k):
        c=C[i]
        if (C[i-k:i]<c).all() and (C[i+1:i+k+1]<c).all(): p[i]=True
    return p
def exit_from(X,t,ent,stop,tg,hold=HOLD):
    """short; stop sulla barra d'ingresso, target da t+1; ritorna (j,prezzo)"""
    O,H,L,C=X['O'],X['H'],X['L'],X['C']; n=len(C)
    if H[t]>=stop: return t,stop
    e=min(n-1,t+hold)
    if e<=t: return t,C[t]
    hs=H[t+1:e+1]>=stop; ls=L[t+1:e+1]<=tg
    a=hs.argmax() if hs.any() else 10**9; b=ls.argmax() if ls.any() else 10**9
    if a==10**9 and b==10**9: return e,C[e]
    if a<=b: j=t+1+a; return j,max(O[j],stop)
    j=t+1+b; return j,min(O[j],tg)
def run(X,var,k,st,buf=0.25,piv=None):
    O,H,L,C,U,M,A,K=[X[q] for q in 'OHLCUMAK']; n=len(C)
    if piv is None: piv=pivots(C,k)
    good=piv&(C>U)&(~np.isnan(A))
    if st: good=good&(K>=80)
    out=[]; pend=None; busy=-1; nset=0; nskip=0; P1=[]
    for t in range(1,n):
        i=t-k
        if var=='B' and i>=1 and good[i]: pass
        if t>busy:
            if pend is not None:
                if t>pend['exp'] or C[t-1]>pend['inval']: pend=None
                elif L[t]<=pend['L']:
                    ent=min(O[t],pend['L']); stop=H[pend['p']:t].max()+buf*A[t-1]; tg=M[t-1]; risk=stop-ent
                    nset+=1; pend=None
                    if not(risk>0 and tg<ent and (ent-tg)/risk>=1.0): nskip+=1
                    else:
                        j,px=exit_from(X,t,ent,stop,tg)
                        out.append(dict(t0=t,t1=j,ent=ent,ex=px,risk=risk,rs=risk/A[t-1],rt=(ent-tg)/A[t-1]))
                        busy=j; continue
            if pend is None and i>=1 and t>busy:
                if var=='A' and good[i]:
                    Lv=C[i+1:t+1].min()
                    if Lv<C[i]: pend=dict(L=Lv,exp=t+E,inval=C[i],p=i)
                elif var=='B' and piv[i] and C[i]>=M[i] and not np.isnan(A[i]):
                    for j in reversed(P1):
                        if i-j>40: break
                        if abs(C[i]-C[j])<=A[i] and C[j]-C[j:i+1].min()>=A[i]:
                            pend=dict(L=C[j:i+1].min(),exp=t+E,inval=max(C[i],C[j]),p=j); break
        if var=='B' and i>=1 and good[i]: P1.append(i)
    return out,nset,nskip
def cost_class(name):
    return 0.002 if name in('Bitcoin','Ethereum') else 0.0005
def tr_df(out,X,name,sgn,fin,cmul):
    rows=[]
    for o in out:
        idx=X['idx']; days=(idx[o['t1']]-idx[o['t0']]).days
        ea=abs(o['ent']); r=(o['ent']-o['ex'])/o['risk']
        c=(cost_class(name)*ea+fin*days/365*ea)*cmul/o['risk']
        rows.append((name,sgn,idx[o['t0']],r-c,r,o['rs'],o['rt'],o['t0']))
    return rows
def pf(a):
    a=np.asarray(a); w=a[a>0].sum(); l=-a[a<0].sum(); return w/l if l>0 else np.nan
def per(y): return 'IS' if y<=2014 else ('OOS' if y<=2022 else 'HO')
def main():
    names=[os.path.basename(f)[3:-4] for f in sorted(glob.glob(D+'D1_*.csv')) if 'ELENCO' not in f]
    data={n:load(D+'D1_%s.csv'%n) for n in names}
    prepd={}
    for n in names:
        for mir in (0,1): prepd[(n,mir)]=prep(data[n],mir)
    pivc={}
    cells=[(v,k,s) for v in 'AB' for k in (3,5) for s in (0,1)]
    rng=np.random.default_rng(20261210)
    res={}; allsk=[]
    for cell in cells:
        v,k,s=cell; rows=[];rows2=[];ns=nk=0
        for n in names:
            for mir in (0,1):
                X=prepd[(n,mir)]
                if (n,mir,k) not in pivc: pivc[(n,mir,k)]=pivots(X['C'],k)
                out,a,b=run(X,v,k,s,piv=pivc[(n,mir,k)]); ns+=a; nk+=b
                rows+=tr_df(out,X,n,1-2*mir,0.03,1); rows2+=tr_df(out,X,n,1-2*mir,0.03,2)
        df=pd.DataFrame(rows,columns=['m','dir','date','rn','rg','rs','rt','t0']); df2=pd.DataFrame(rows2,columns=['m','dir','date','rn','rg','rs','rt','t0'])
        df['y']=df.date.dt.year; df['p']=df.y.map(per); df2['y']=df2.date.dt.year; df2['p']=df2.y.map(per)
        res[cell]=(df,df2,ns,nk)
        print(cell,'n',len(df),'setup',ns,'skip R/R<1',nk,flush=True)
    # tabella
    tab=[]
    for cell,(df,df2,ns,nk) in res.items():
        r={}
        r['cell']='%s k%d st%d'%cell
        for p in ('IS','OOS','HO'):
            q=df[df.p==p]; r['n_'+p]=len(q); r['pf_'+p]=pf(q.rn); r['pfg_'+p]=pf(q.rg); r['mR_'+p]=q.rn.mean() if len(q) else np.nan
        q=df[df.p!='HO']; q2=df2[df2.p!='HO']
        r['n_io']=len(q); r['pf_x2']=pf(q2.rn)
        ya=q.groupby('y').rn.sum(); r['anni_pos']=(ya>0).mean(); r['skip_pct']=res[cell][3]/max(1,res[cell][2])
        # null
        ntr=q
        rk=[]; pfn=[]
        for rep in range(200):
            rr=[]
            for n,g in ntr.groupby('m'):
                for mir in (0,1):
                    gg=g[g['dir']==(1-2*mir)]
                    if not len(gg): continue
                    X=prepd[(n,mir)]; N=len(X['C']); idx=X['idx']
                    lo=max(60,int(np.searchsorted(idx,pd.Timestamp('1970-01-01'))))
                    hi=int(np.searchsorted(idx,pd.Timestamp('2023-01-01')))-HOLD-2
                    if hi<=lo+10: continue
                    ts=rng.integers(lo,hi,len(gg))
                    for t,(rs,rt) in zip(ts,zip(gg.rs.values,gg.rt.values)):
                        A=X['A'][t-1]
                        if np.isnan(A): continue
                        ent=X['O'][t]; stop=ent+rs*A; tg=ent-rt*A; risk=stop-ent
                        j,px=exit_from(X,t,ent,stop,tg); days=(idx[j]-idx[t]).days; ea=abs(ent)
                        rr.append((ent-px)/risk-(cost_class(n)*ea+0.03*days/365*ea)/risk)
            pfn.append(pf(rr))
        pfn=np.array(pfn); pfa=pf(q.rn); r['rango']=100*(pfn<pfa).mean(); r['null_med']=np.nanmedian(pfn); r['null_p95']=np.nanpercentile(pfn,95)
        tab.append(r); print(r,flush=True)
    T=pd.DataFrame(tab); T.to_csv('/home/user/GITHUB/report/POINT_BREAK_D1_RISULTATI_DATI_2026-12-10.csv',index=False)
    return T
if __name__=='__main__': main()
