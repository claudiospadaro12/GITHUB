"""Confronto conto piccolo a scalini vs challenge+finanziato (criteri: report/CONFRONTO_COLLEGA_CRITERI_2026-12-22.md).
Uso: python3 -I confronto_collega.py <scratchpad> <out_prefix>"""
import sys, re, numpy as np, pandas as pd
SP=sys.argv[1]; OUT=sys.argv[2]
SRC='/home/user/GITHUB/backtest_runner/simulatore/'
def load(fn,win):
    sys.argv=['x',SP,'/dev/null']+([win] if win else [])
    src=open(SRC+fn).read()
    src=src[:src.index('rng=np.random.default_rng')]
    ns={'__name__':'m'}; exec(compile(src,fn,'exec'),ns); return ns
NS={'T':load('montecarlo_tick.py',None),'F1':load('montecarlo_calo.py','F1')}
rng=np.random.default_rng(20261222); NP=5000; CAP=700; BL=4
def daily(w,x,mode):
    ns=NS[w]; legs=ns['build'](mode if w=='T' else 'F1'); A,per=ns['weekly'](legs,x); return A.reshape(-1), per
def paths(d):
    nw=len(d)//7; W=d.reshape(nw,7); nb=int(np.ceil(CAP/7/BL))+1
    st=rng.integers(0,nw,size=(NP,nb)); idx=(st[:,:,None]+np.arange(BL)[None,None,:])%nw
    return W[idx].reshape(NP,nb*BL*7)[:,:CAP]
def simA(X,k10):
    bal=np.full(NP,1000.0); peak=bal.copy(); dd=np.zeros(NP); ruin=np.zeros(NP,bool); r20=np.zeros(NP,bool); r100=np.zeros(NP,bool); snap={}
    for d in range(CAP):
        K=np.where(bal<20000,k10,np.where(bal<100000,k10/2,0.3*k10))
        act=~ruin
        bal=np.where(act,bal+X[:,d]*(bal/80000.0)*K,bal)
        ruin|=bal<=100; bal=np.where(ruin,np.minimum(bal,100),bal)
        r20|=bal>=20000; r100|=bal>=100000
        peak=np.maximum(peak,bal); dd=np.maximum(dd,1-bal/peak)
        if d+1 in (365,CAP): snap[d+1]=bal.copy()
    return dict(r20=r20.mean()*100,r100=r100.mean()*100,ruin=ruin.mean()*100,dd=np.median(dd)*100,
                p10_365=np.percentile(snap[365],10),p50_365=np.median(snap[365]),p90_365=np.percentile(snap[365],90),
                p10=np.percentile(snap[CAP],10),p50=np.median(snap[CAP]),p90=np.percentile(snap[CAP],90))
B0=80000.0; DAYL=0.05*B0; GD=0.047*B0; GT=0.095*B0
def simB(X,K,F,split=0.8,q=0.0):
    X=X*K; bal=np.full(NP,B0); stage=np.zeros(NP,int); fd=np.zeros(NP,int); fees=np.full(NP,float(F)); pay=np.zeros(NP); npay=np.zeros(NP,int); passed=np.zeros(NP,bool); fails=np.zeros(NP,int); snap={}
    for d in range(CAP):
        p=np.maximum(X[:,d],-GD); bal=bal+p
        fail=(p<=-DAYL)|(bal<=B0-GT)
        w0=(stage==0)&~fail&(bal>=B0+0.10*B0); w1=(stage==1)&~fail&(bal>=B0+0.05*B0)
        fd=np.where(stage==2,fd+1,fd)
        due=(stage==2)&~fail&(fd>=14)&(((fd-14)%28)==0)&(bal>B0)
        paid=due&(rng.random(NP)>=q); pay+=np.where(paid,split*(bal-B0),0); npay+=paid; bal=np.where(due,B0,bal)
        passed|=(stage==1)&w1
        stage=np.where(w0,1,np.where(w1,2,stage)); bal=np.where(w0|w1,B0,bal); fd=np.where(w1,0,fd)
        fees+=np.where(fail,F,0); fails+=fail; stage=np.where(fail,0,stage); bal=np.where(fail,B0,bal); fd=np.where(fail,0,fd)
        if d+1 in (365,CAP): snap[d+1]=pay-fees
    n=snap[CAP]; n1=snap[365]
    return dict(pass_=passed.mean()*100,fails=fails.mean(),npay=npay.mean(),net365_p10=np.percentile(n1,10),net365_p50=np.median(n1),net365_p90=np.percentile(n1,90),
                net_p10=np.percentile(n,10),net_p50=np.median(n),net_p90=np.percentile(n,90),pos_pct=(n>0).mean()*100)
rows=[]
for w in ('T','F1'):
    for x in (0.36,0.78):
        d,per=daily(w,x,'tick'); X=paths(d)
        print(w,x,'netto tot 80k',round(d.sum()),per,flush=True)
        for k10 in (1,2,3,4):
            r=simA(X,k10); rows.append(dict(sc='A',win=w,x=x,par=f'k10={k10}',**r))
        for K in (1.0,1.5,2.0):
            for F in (0,600):
                for q in (0.0,0.10,0.25):
                    r=simB(X,K,F,q=q); rows.append(dict(sc='B',win=w,x=x,par=f'K={K} F={F} q={q}',**r))
df=pd.DataFrame(rows).round(1); df.to_csv(OUT+'_DATI_2026-12-22.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
print(df[df.sc=='A'].dropna(axis=1,how='all').to_string())
print(df[(df.sc=='B')&(df.par.str.contains('q=0.0'))].dropna(axis=1,how='all').to_string())
