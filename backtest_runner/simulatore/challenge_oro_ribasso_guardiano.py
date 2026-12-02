"""Stress oro al ribasso CON IL GUARDIANO (ABTG_Guardian v1.18: a -4,5% giornaliero CHIUDE TUTTO e blocca fino al reset; a -9,5% totale blocco definitivo). Stesse 279 partenze di challenge_oro_ribasso.py. Scenari: B = chiusura esatta al 4,5%; C = chiusura con slittamento fino a 4,9% (reazione in ritardo). Il guardiano non evita il gap oltre il 5%."""
import os,sys
SRC5=open("/home/user/GITHUB/backtest_runner/simulatore/challenge_5ea.py").read()
exec(SRC5.split("T_END=pd.Timestamp('2026-11-13')")[0])
mid=SRC5.split("T_END=pd.Timestamp('2026-11-13')")[1].split("starts=list(")[0]
def P(a,b):
    global mid
    assert mid.count(a)==1,(mid.count(a),a[:60]); mid=mid.replace(a,b)
P("Bc=B0; eq_prev=B0; oz=0.0; carry=0.0; open_=False; gsz={}; mx=0.0; mdd=0.0; peak=B0","Bc=B0; eq_prev=B0; oz=0.0; carry=0.0; open_=False; gsz={}; mx=0.0; mdd=0.0; peak=B0; killedZ=set(); killedG=set(); cur_ti=None")
P("        if d in gd:\n            ti,ri=gd[d]; t=ch[ti];","        if d in gd and gd[d][0] not in killedZ:\n            ti,ri=gd[d]; cur_ti=ti; t=ch[ti];")
P("                if k not in gsz: gsz[k]=Bc*rg/100.0","                if k in killedG: continue\n                if k not in gsz: gsz[k]=Bc*rg/100.0")
P("        if emin<=B0*(1-LIM_T): return 'total',d,mx,mdd\n","        if emin<=B0*(1-GUARD_T): return 'total',d,mx,mdd\n        if GUARD_D and loss>=GUARD_D*B0:\n            real=min(loss,(GUARD_D+GUARD_OV)*B0)\n            Bc=eq_prev-real; carry=0.0; open_=False\n            killedG|=set(gsz); gsz.clear()\n            if cur_ti is not None: killedZ.add(cur_ti)\n            eq_prev=Bc; peak=max(peak,eq_prev)\n            continue\n")
T_END=pd.Timestamp('2026-11-13'); GUARD_D=0.0; GUARD_OV=0.0; GUARD_T=0.10
exec("T_END=pd.Timestamp('2026-11-13')\n"+mid)
g=pd.read_csv('/tmp/claude-0/d1/D1_Oro.csv',sep=';',parse_dates=['date']).set_index('date').close
def ret(st,days=154):
    a=g[:st].iloc[-1]; b=g[:st+pd.Timedelta(days=days)].iloc[-1]; return b/a-1
starts=list(pd.date_range('2014-12-01','2025-07-31',freq='14D'))
COMBOS={'x1,0':(1.3,0.9,0.9),'x1,75':(2.27,1.57,1.57)}
SCEN={'B guardiano 4,5% esatto':(0.045,0.0,0.095),'C guardiano 4,5% con slittamento a 4,9%':(0.045,0.004,0.095)}
rows=[]
for sn,(gd_,ov,gt) in SCEN.items():
    GUARD_D,GUARD_OV,GUARD_T=gd_,ov,gt
    for cn,(rz,ra,rg) in COMBOS.items():
        for st in starts:
            o1,d1,m1,dd1=phase(str(st.date()),0.10,rz,ra,rg,0,0)
            res='fail' if o1 in('daily','total') else ('inc' if o1!='pass' else None); gg=None
            if res is None:
                d1n=pd.Timestamp(d1)+pd.Timedelta(days=1)
                o2,d2,m2,dd2=phase(str(d1n.date()),0.05,rz,ra,rg,0,0)
                if o2 in('daily','total'): res='fail'
                elif o2!='pass': res='inc'
                else: res='ok'; gg=(pd.Timestamp(d2)-st).days
            rows.append(dict(scen=sn,combo=cn,start=str(st.date()),ret154=round(ret(st),4),res=res,giorni=gg))
        print(sn,cn,'fatto',flush=True)
df=pd.DataFrame(rows); df.to_csv('/home/user/GITHUB/report/CHALLENGE_ORO_RIBASSO_GUARDIANO_2026-12-02.csv',index=False)
df['bin']=pd.cut(df.ret154,[-1,-0.05,0.05,1],labels=['oro cala >5%','oro piatto','oro sale >5%'])
for (sn,cn),d in df.groupby(['scen','combo']):
    print('\n',sn,'|',cn)
    for b,x in d.groupby('bin',observed=True):
        ok=x[x.res=='ok']; print(f'  {b}: partenze {len(x)} complete {len(ok)} fallite {(x.res=="fail").sum()} mediana {ok.giorni.median():.0f} p75 {ok.giorni.quantile(.75):.0f}')
    ok=d[d.res=='ok']; print('  TUTTE: complete',len(ok),'su',len(d),'fallite',(d.res=='fail').sum(),'mediana',ok.giorni.median())
