"""Stress oro al ribasso: challenge 80k con i 3 EA NOSTRI (Zoe venerdi + Artu + GBPUSD_H, senza set di Wim), partenze ogni 2 settimane 2014-12..2025-07, classificate per il rendimento dell'oro nei 154 giorni dopo la partenza. Criteri: report/CHALLENGE_ORO_RIBASSO_CRITERI_2026-12-02.md"""
import os,sys,json
SRC5=open("/home/user/GITHUB/backtest_runner/simulatore/challenge_5ea.py").read()
exec(SRC5.split("T_END=pd.Timestamp('2026-11-13')")[0])
mid=SRC5.split("T_END=pd.Timestamp('2026-11-13')")[1].split("starts=list(")[0]
T_END=pd.Timestamp('2026-11-13'); exec("T_END=pd.Timestamp('2026-11-13')\n"+mid)
g=pd.read_csv('/tmp/claude-0/d1/D1_Oro.csv',sep=';',parse_dates=['date']).set_index('date').close
def ret(st,days=154):
    a=g[:st].iloc[-1]; b=g[:st+pd.Timedelta(days=days)].iloc[-1]; return b/a-1
starts=list(pd.date_range('2014-12-01','2025-07-31',freq='14D'))
COMBOS={'x1,0 (Zoe 1,3 / Artu 0,9 / GBP 0,9)':(1.3,0.9,0.9),'x1,75 (Zoe 2,27 / Artu 1,57 / GBP 1,57)':(2.27,1.57,1.57)}
rows=[]
for name,(rz,ra,rg) in COMBOS.items():
    for st in starts:
        o1,d1,m1,dd1=phase(str(st.date()),0.10,rz,ra,rg,0,0)
        res='fail' if o1 in('daily','total') else ('inc' if o1!='pass' else None); gg=None
        if res is None:
            d1n=pd.Timestamp(d1)+pd.Timedelta(days=1)
            o2,d2,m2,dd2=phase(str(d1n.date()),0.05,rz,ra,rg,0,0)
            if o2 in('daily','total'): res='fail'
            elif o2!='pass': res='inc'
            else: res='ok'; gg=(pd.Timestamp(d2)-st).days
        rows.append(dict(combo=name,start=str(st.date()),ret154=round(ret(st),4),res=res,giorni=gg,worst=round(m1*100,2)))
    print(name,'fatto',flush=True)
df=pd.DataFrame(rows); df.to_csv('/home/user/GITHUB/report/CHALLENGE_ORO_RIBASSO_2026-12-02.csv',index=False)
df['bin']=pd.cut(df.ret154,[-1,-0.05,0.05,1],labels=['oro cala >5%','oro piatto +-5%','oro sale >5%'])
for name in COMBOS:
    d=df[df.combo==name]
    print('\n',name)
    for b,x in d.groupby('bin',observed=True):
        ok=x[x.res=='ok']
        print(f'{b}: partenze {len(x)}  complete {len(ok)}  fallite {(x.res=="fail").sum()}  incomplete {(x.res=="inc").sum()}  mediana giorni {ok.giorni.median():.0f}  p75 {ok.giorni.quantile(.75):.0f}  max {ok.giorni.max():.0f}')
    ok=d[d.res=='ok']; print('TUTTE: complete',len(ok),'su',len(d),'mediana',ok.giorni.median(),'fallite',(d.res=='fail').sum())
