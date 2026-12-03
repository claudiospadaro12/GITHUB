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
mid=mid.replace("Bc=B0; eq_prev=B0;","Bc=START; eq_prev=START;",1).replace("peak=B0;","peak=START;",1)
assert "Bc=START" in mid and "peak=START" in mid
START=float(os.environ.get('START_BAL','77600'))
exec("T_END=pd.Timestamp('2026-11-13')\n"+mid)
T_END_=pd.Timestamp('2026-11-13')
all_starts=list(pd.date_range('2024-09-26',T_END_-pd.Timedelta(days=150),freq='7D'))
fair=[d for d in all_starts if pd.Timestamp('2025-01-01')<=d<=pd.Timestamp('2025-06-30')]
base=dict(z=1.3,a=0.9,g=0.9,d=15.5,j=13.0)
def one(par,sts):
    rz,ra,rg,kd,kj=par; tot=[];fail=0;inc=0;mxd=0.0
    for st in sts:
        o1,d1,m1,dd1=phase(str(st.date()),0.10,rz,ra,rg,kd,kj); mxd=max(mxd,m1)
        if o1 in('daily','total'): fail+=1; continue
        if o1!='pass': inc+=1; continue
        tot.append((pd.Timestamp(d1)-st).days)
    return fail,len(tot),inc,float(np.median(tot)) if tot else float('nan'),round(mxd*100,2)
rows=[]
SC={'senza guardiano':(0.0,0.10,0.99),'guardiano 4,7%':(0.047,0.095,0.99)}
for sc in (1.0,1.5,2.0,2.5):
    b={k:v*sc for k,v in base.items()}; par=(b['z'],b['a'],b['g'],b['d'],b['j'])
    for gname,(gd_,gt,gap) in SC.items():
        GUARD_D,GUARD_OV,GUARD_T,GUARD_GAP=gd_,0.0,gt,gap
        f1,ok1,inc1,m1,w1=one(par,fair); f2,ok2,inc2,m2,w2=one(par,all_starts)
        rows.append(dict(start=START,scala=sc,scenario=gname,fair_n=len(fair),fair_fallite=f1,fair_passate=ok1,fair_nonfinite=inc1,fair_mediana=m1,fair_giorno_peggiore=w1,tutte_n=len(all_starts),tutte_fallite=f2,tutte_passate=ok2,tutte_nonfinite=inc2,tutte_mediana=m2))
        print(rows[-1],flush=True)
pd.DataFrame(rows).to_csv(sys.argv[1],index=False)
