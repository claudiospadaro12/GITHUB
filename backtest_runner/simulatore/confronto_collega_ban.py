"""Aggiunta ban (criteri: AGGIUNTA in report/CONFRONTO_COLLEGA_CRITERI_2026-12-22.md). Uso: python3 -I confronto_collega_ban.py <scratchpad> <out_csv>"""
import sys
SP=sys.argv[1]; OUTC=sys.argv[2]
src=open('/home/user/GITHUB/backtest_runner/simulatore/confronto_collega.py').read()
src=src[:src.index('rows=[]')]
sys.argv=['x',SP,'/dev/null']
ns={'__name__':'m'}; exec(compile(src,'cc','exec'),ns)
np=ns['np']; pd=ns['pd']; rng=ns['rng']; NP=ns['NP']; CAP=ns['CAP']
B0,DAYL,GD,GT=ns['B0'],ns['DAYL'],ns['GD'],ns['GT']
def simBan(X,K,F,h,split=0.8):
    X=X*K; hm=1-(1-h)**(1/30.0)
    bal=np.full(NP,B0); stage=np.zeros(NP,int); fd=np.zeros(NP,int); fees=np.full(NP,float(F)); pay=np.zeros(NP); ban=np.zeros(NP,bool)
    for d in range(CAP):
        ban|=rng.random(NP)<hm
        act=~ban
        p=np.where(act,np.maximum(X[:,d],-GD),0.0); bal=bal+p
        fail=act&((p<=-DAYL)|(bal<=B0-GT))
        w0=act&(stage==0)&~fail&(bal>=B0*1.10); w1=act&(stage==1)&~fail&(bal>=B0*1.05)
        fd=np.where(stage==2,fd+1,fd)
        due=act&(stage==2)&~fail&(fd>=14)&(((fd-14)%28)==0)&(bal>B0)
        pay+=np.where(due,split*(bal-B0),0); bal=np.where(due,B0,bal)
        stage=np.where(w0,1,np.where(w1,2,stage)); bal=np.where(w0|w1,B0,bal); fd=np.where(w1,0,fd)
        fees+=np.where(fail,F,0); stage=np.where(fail,0,stage); bal=np.where(fail,B0,bal); fd=np.where(fail,0,fd)
    n=pay-fees
    return dict(ban=ban.mean()*100,net_mean=n.mean(),net_med=np.median(n),pos=(n>0).mean()*100,p10=np.percentile(n,10),p90=np.percentile(n,90))
rows=[]
for w in ('T','F1'):
    for x in (0.36,0.78):
        d,per=ns['daily'](w,x,'tick'); X=ns['paths'](d)
        # guadagno medio A
        for k10 in (1,4):
            bal=np.full(NP,1000.0)
            for dd in range(CAP):
                Kk=np.where(bal<20000,k10,np.where(bal<100000,k10/2,0.3*k10))
                bal=np.maximum(bal+X[:,dd]*(bal/80000.0)*Kk,0)
            rows.append(dict(sc='A',win=w,x=x,par=f'k10={k10}',h=np.nan,ban=0,net_mean=(bal-1000).mean(),net_med=np.median(bal-1000),pos=((bal-1000)>0).mean()*100,p10=np.percentile(bal-1000,10),p90=np.percentile(bal-1000,90)))
        for K in (1.0,1.5):
            for h in (0,0.01,0.02,0.05):
                r=simBan(X,K,600,h); rows.append(dict(sc='B',win=w,x=x,par=f'K={K}',h=h,**r))
df=pd.DataFrame(rows).round(1); df.to_csv(OUTC,index=False)
pd.set_option('display.width',250)
print(df.to_string())
