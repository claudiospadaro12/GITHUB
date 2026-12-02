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
old="        if loss>=LIM_D*B0: return 'daily',d,mx,mdd\n        if emin<=B0*(1-GUARD_T)"
assert mid.count(old)==1
mid=mid.replace(old,"        if (not GUARD_D) and loss>=LIM_D*B0: return 'daily',d,mx,mdd\n        if loss>=GUARD_GAP*B0: return 'daily',d,mx,mdd\n        if emin<=B0*(1-GUARD_T)")
GUARD_GAP=0.99

def P2(a,b):
    global mid
    assert mid.count(a)==1,(mid.count(a),a[:70]); mid=mid.replace(a,b)
P2("    for n_,d in enumerate(days):\n","    for n_,d in enumerate(days):\n        FF=FFUN(Bc,B0,target)\n")
P2("oz=Bc*rz/100.0/t['risk']","oz=Bc*rz*FF/100.0/t['risk']")
P2("rk=Bc*ra/100.0;","rk=Bc*ra*FF/100.0;")
P2("gsz[k]=Bc*rg/100.0","gsz[k]=Bc*rg*FF/100.0")
P2("wp=kd*dp+kj*jp; wn=kd*dn+kj*jn","wp=FF*(kd*dp+kj*jp); wn=FF*(kd*dn+kj*jn)")
def FFUN(Bc,B0,target): return 1.0
exec("T_END=pd.Timestamp('2026-11-13')\n"+mid)


T_END_=pd.Timestamp('2026-11-13')
all_starts=list(pd.date_range('2024-09-26',T_END_-pd.Timedelta(days=150),freq='7D'))
fair=[d for d in all_starts if pd.Timestamp('2025-01-01')<=d<=pd.Timestamp('2025-06-30')]
starts_B=list(pd.date_range('2014-12-01','2025-07-31',freq='14D'))
g=pd.read_csv('/tmp/claude-0/d1/D1_Oro.csv',sep=';',parse_dates=['date']).set_index('date').close
def ret(st,days=154):
    a=g[:st].iloc[-1]; b=g[:st+pd.Timedelta(days=days)].iloc[-1]; return b/a-1
baseA=(1.3,0.9,0.9,15.5,13.0); baseB=(1.3,0.9,0.9,0.0,0.0)
GUARD_D,GUARD_OV,GUARD_T,GUARD_GAP=0.047,0.0,0.095,0.99
def mk(S1,S2,dn,up):
    def f(Bc,B0,target):
        p=(Bc-B0)/(target*B0); sc=S1 if abs(target-0.10)<1e-9 else S2
        if p<0: sc*=dn
        elif p>=0.5: sc*=up
        return sc
    return f
def one(par,sts):
    rz,ra,rg,kd,kj=par; tot=[];fail=0;inc=0
    for st in sts:
        o1,d1,m1,dd1=phase(str(st.date()),0.10,rz,ra,rg,kd,kj)
        if o1 in('daily','total'): fail+=1; continue
        if o1!='pass': inc+=1; continue
        d1n=pd.Timestamp(d1)+pd.Timedelta(days=1)
        o2,d2,m2,dd2=phase(str(d1n.date()),0.05,rz,ra,rg,kd,kj)
        if o2 in('daily','total'): fail+=1; continue
        if o2!='pass': inc+=1; continue
        tot.append((pd.Timestamp(d2)-st).days)
    return fail,len(tot),(float(np.median(tot)) if tot else float('nan'))
VARS={'V0 1,75 fisso':(1.75,1.75,1,1),'V0b 2,0 fisso':(2.0,2.0,1,1),
 'PH1 fase1 2,5 / fase2 1,75':(2.5,1.75,1,1),'PH2 fase1 2,5 / fase2 1,25':(2.5,1.25,1,1),'PH3 fase1 3,0 / fase2 1,5':(3.0,1.5,1,1),
 'DY1 2,0 meno se indietro (x0,6)':(2.0,2.0,0.6,1),'DY2 2,0 piu se avanti (x1,5)':(2.0,2.0,1,1.5),'DY3 2,0 entrambi':(2.0,2.0,0.6,1.5),'DY4 2,5 entrambi':(2.5,2.5,0.6,1.5)}
rows=[]
for name,(S1,S2,dn,up) in VARS.items():
    FFUN=mk(S1,S2,dn,up)
    fA,okA,_=one(baseA,all_starts); fF,okF,mF=one(baseA,fair)
    fB,okB,mB=one(baseB,starts_B)
    # B: sotto-insieme oro in calo
    bear=[st for st in starts_B if ret(st)<-0.05]
    fBr,okBr,mBr=one(baseB,bear)
    rows.append(dict(variante=name,A_fallite90=fA,A_giorni_fair=mF,A_fair_ok=okF,B_fallite279=fB,B_giorni=mB,B_complete=okB,B_oro_cala_fallite45=fBr,B_oro_cala_giorni=mBr))
    print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv('/home/user/GITHUB/report/CHALLENGE_RISCHIO_DINAMICO_2026-12-02.csv',index=False)
