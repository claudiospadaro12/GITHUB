"""Challenge FTMO 2-step 80.000 con i NOSTRI 3 EA: GoldenZoe (v1.14 chiusura venerdi V2), GoldenArtu (P3), GBPUSD RSI pullback H (EAF_RSIPB_GBPUSD_H).
Fase 1 +10%, Fase 2 +5%, giornaliero 5%, totale 10% statico, sizing % sul saldo chiuso. Partenze mensili 2014-12..2024-09. Flottante: Zoe/Artu da M1; GBPUSD stimato (perdita: -R finale su tutti i giorni; vincita: 0)."""
import os,sys,json,itertools
os.environ['FRI']='2'
import numpy as np,pandas as pd
src=open('/home/user/GITHUB/backtest_runner/simulatore/gz_artu_dd_flottante.py').read().split("out=['# DD flottante")[0]
exec(src)
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import fastsim as F
s=json.load(open('/home/user/GITHUB/ea_factory/specs/EAF_RSIPB_GBPUSD_H.json')); dd_,mm_=F.carica_mercato(s['market']); G=F.simula(s,dd_,mm_)
G=G[(G.t_out>='2014-12-01')&(G.t_out<='2026-11-13')]
print('GBPUSD_H operazioni',len(G),flush=True)
GD={}  # giorno -> lista (id, fmin, fend, R, is_exit)
for k,t in enumerate(G.itertuples()):
    days=pd.bdate_range(t.t_in.normalize(),t.t_out.normalize())
    for q,u in enumerate(days):
        ex=(q==len(days)-1); f=min(t.R,0.0)
        GD.setdefault(np.datetime64(u,'D'),[]).append((k,f,f,t.R,ex))
B0=80000.0; LIM_D=0.05; LIM_T=0.10; CAP=900
def phase(start,target,rz,ra,rg):
    ch=[t for t in chain(pd.Timestamp(start)) if t['texit']<=pd.Timestamp('2026-11-13')]
    gd={}
    for ti,t in enumerate(ch):
        for ri,row in enumerate(t['rows']): gd[np.datetime64(row[0],'D')]=(ti,ri)
    s0=np.datetime64(start,'D'); keys=set(gd)|set(d for d in A if d>=s0)|set(d for d in GD if d>=s0)
    days=sorted(d for d in keys if d>=s0)
    Bc=B0; eq_prev=B0; oz=0.0; carry=0.0; open_=False; gsz={}; mx=0.0; mdd=0.0; peak=B0
    for n_,d in enumerate(days):
        if n_>CAP: return 'timeout',d,mx,mdd
        zmin=zend=0.0; zex=None
        if d in gd:
            ti,ri=gd[d]; t=ch[ti]; _,fmin,fend=t['rows'][ri]
            if ri==0 and rz>0: oz=Bc*rz/100.0/t['risk']
            zmin=oz*fmin if rz>0 else 0; zend=oz*fend if rz>0 else 0; open_=True
            if ri==len(t['rows'])-1: zex=oz*t['freal'] if rz>0 else 0.0
        elif open_: zmin=zend=carry
        amin=ap=0.0
        if ra>0 and d in A:
            rk=Bc*ra/100.0; R,f=A[d]; amin=rk*f; ap=rk*R
        gmin=gend=gp=0.0
        if rg>0 and d in GD:
            for (k,fm,fe,R,ex) in GD[d]:
                if k not in gsz: gsz[k]=Bc*rg/100.0
                gmin+=gsz[k]*fm; gend+=gsz[k]*fe
                if ex: gp+=gsz[k]*R; gend-=gsz[k]*fe; del gsz[k]
        emin=Bc+zmin+amin+gmin
        loss=eq_prev-emin; mx=max(mx,loss/B0)
        if loss>=LIM_D*B0: return 'daily',d,mx,mdd
        if emin<=B0*(1-LIM_T): return 'total',d,mx,mdd
        if zex is not None: Bc+=zex; zend=0.0; open_=False
        Bc+=ap+gp; carry=zend
        eq_end=Bc+(zend if open_ else 0.0)+gend; peak=max(peak,eq_end); mdd=max(mdd,(peak-emin)/B0)
        eq_prev=eq_end
        if Bc>=B0*(1+target) and not open_ and not gsz: return 'pass',d,mx,mdd
    return 'open',None,mx,mdd
starts=[str(d.date()) for d in pd.date_range('2014-12-01','2024-09-01',freq='MS')]
res=[]
for rz,ra,rg in itertools.product((0.5,0.9,1.3),(0,0.5,0.9,1.3),(0,0.5,0.9)):
    if rz==0 and ra==0 and rg==0: continue
    tot=[];f1=0;fail=0;timeo=0;op=0;mxs=[];mdds=[]
    for st in starts:
        o1,d1,m1,dd1=phase(st,0.10,rz,ra,rg); mxs.append(m1); mdds.append(dd1)
        if o1 in('daily','total'): fail+=1; continue
        if o1=='timeout': timeo+=1; continue
        if o1=='open': op+=1; continue
        d1n=pd.Timestamp(d1)+pd.Timedelta(days=1)
        o2,d2,m2,dd2=phase(str(d1n.date()),0.05,rz,ra,rg); mxs.append(m2); mdds.append(dd2)
        if o2 in('daily','total'): fail+=1; continue
        if o2 in('timeout','open'): timeo+=1; continue
        tot.append((pd.Timestamp(d2)-pd.Timestamp(st)).days); f1+=1
    n=len(starts)
    res.append(dict(zoe=rz,artu=ra,gbp=rg,ok=f1,fail=fail,timeout=timeo,open=op,n=n,med=float(np.median(tot)) if tot else np.nan,p75=float(np.percentile(tot,75)) if tot else np.nan,worst_day=max(mxs)*100,mdd=max(mdds)*100))
    print(res[-1],flush=True)
pd.DataFrame(res).to_csv('/home/user/GITHUB/report/CHALLENGE_3EA_80K_2026-12-01.csv',index=False)
