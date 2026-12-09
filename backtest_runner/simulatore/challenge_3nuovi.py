"""Challenge FTMO 80k: GoldenZoe (v1.14 V2) + GoldenArtu P3 + GBPUSD_H + Gold_Ichimoku_TK. Uso: challenge_yenzoe.py <out_csv>"""
import os,sys,json,itertools
os.environ['FRI']='2'
import numpy as np,pandas as pd
src=open('/home/user/GITHUB/backtest_runner/simulatore/gz_artu_dd_flottante.py').read().split("out=['# DD flottante")[0]
exec(src)
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore'); import fastsim as F, gold_ichimoku_tk as GI, ichimoku_migliora as MI
s=json.load(open('/home/user/GITHUB/ea_factory/specs/EAF_RSIPB_GBPUSD_H.json')); s.setdefault('shield',{})['friday_close_hr']=int(os.environ.get('GBP_FRI','-1')); dd_,mm_=F.carica_mercato(s['market']); G=F.simula(s,dd_,mm_)
G=G[(G.t_out>='2014-12-01')&(G.t_out<='2026-11-13')]
GD={}
for k,t in enumerate(G.itertuples()):
    days=pd.bdate_range(t.t_in.normalize(),t.t_out.normalize())
    for q,u in enumerate(days):
        ex=(q==len(days)-1); f=min(t.R,0.0); GD.setdefault(np.datetime64(u,'D'),[]).append((k,f,f,t.R,ex))
# Ichimoku: operazioni vere del tester BCM v3.10 (ichimoku_tester_trades.py)
T=pd.read_pickle('/tmp/claude-0/ichi_tester_trades.pkl'); T=T[(T.ts_open>='2014-12-01')&(T.ts_close<='2026-11-13')].reset_index(drop=True); ID={}
for k,r in enumerate(T.itertuples()):
    n=len(r.days)
    for q,u in enumerate(r.days):
        ex=(q==n-1); ID.setdefault(np.datetime64(u,'D'),[]).append((k,float(r.fmin[q]),float(r.Rn) if ex else float(r.fend[q]),float(r.Rn),ex))
print('GBPUSD_H op',len(G),'Ichimoku op (tester)',len(T),flush=True)

import pickle
SER=pickle.load(open('/tmp/claude-0/gold6_series3.pkl','rb'))
SER.update(pickle.load(open('/tmp/claude-0/yenzoe_series.pkl','rb')))
SER.update(pickle.load(open('/tmp/claude-0/dow_series.pkl','rb')))
SER.update(pickle.load(open('/tmp/claude-0/r37_stefy_clauoro_series.pkl','rb')))
SER.update(pickle.load(open('/tmp/claude-0/nas_series.pkl','rb')))
KK=1.0
def build_xd(names):
    XD={}
    for nm in names:
        nm,_,pr=nm.partition(':'); pr=pr or 'MEDIO'
        for dy,(em,fe,rl,op) in SER[('safe',nm,pr)].items(): XD.setdefault(dy,[]).append((nm+pr,em*KK,fe*KK,rl*KK,op))
    return XD
XD={}
B0=80000.0; LIM_D=0.05; LIM_T=0.10; CAP=900
START=float(os.environ.get('START_BAL','77600'))
GUARD_D=0.0; GUARD_T=0.10; GUARD_GAP=0.99; GUARD_OV=0.0; NK=[0]
def phase(start,target,rz,ra,rg,ri):
    ch=[t for t in chain(pd.Timestamp(start)) if t['texit']<=pd.Timestamp('2026-11-13')]
    gd={}
    for ti,t in enumerate(ch):
        for rix,row in enumerate(t['rows']): gd[np.datetime64(row[0],'D')]=(ti,rix)
    s0=np.datetime64(start,'D'); keys=set(gd)|set(dd for dd in A if dd>=s0)|set(dd for dd in GD if dd>=s0)|set(dd for dd in ID if dd>=s0)|set(dd for dd in XD if dd>=s0)
    days=sorted(dd for dd in keys if dd>=s0)
    xo=set(); kZ=set(); kG=set(); kI=set(); kX=set(); cur_ti=None
    Bc=START; eq_prev=START; oz=0.0; carry=0.0; open_=False; gsz={}; isz={}; mx=0.0; mdd=0.0; peak=START
    for n_,dy in enumerate(days):
        if n_>CAP: return 'timeout',dy,mx,mdd
        zmin=zend=0.0; zex=None
        if dy in gd:
            ti,rix=gd[dy]; t=ch[ti]; _,fmin,fend=t['rows'][rix]; cur_ti=ti
            if ti not in kZ:
                if rix==0 and rz>0: oz=Bc*rz/100.0/t['risk']
                zmin=oz*fmin if rz>0 else 0; zend=oz*fend if rz>0 else 0; open_=True
                if rix==len(t['rows'])-1: zex=oz*t['freal'] if rz>0 else 0.0
            else: open_=False
        elif open_: zmin=zend=carry
        amin=ap=0.0
        if ra>0 and dy in A:
            rk=Bc*ra/100.0; R,f=A[dy]; amin=rk*f; ap=rk*R
        gmin=gend=gp=0.0
        if rg>0 and dy in GD:
            for (k,fm,fe,R,ex) in GD[dy]:
                if k in kG:
                    if ex: kG.discard(k)
                    continue
                if k not in gsz: gsz[k]=Bc*rg/100.0
                gmin+=gsz[k]*fm; gend+=gsz[k]*fe
                if ex: gp+=gsz[k]*R; gend-=gsz[k]*fe; del gsz[k]
        imin=iend=ip=0.0
        if ri>0 and dy in ID:
            for (k,fm,fe,R,ex) in ID[dy]:
                if k in kI:
                    if ex: kI.discard(k)
                    continue
                if k not in isz: isz[k]=Bc*ri/100.0
                imin+=isz[k]*fm; iend+=isz[k]*fe
                if ex: ip+=isz[k]*R; iend-=isz[k]*fe; del isz[k]
        xmin=xend=xp=0.0
        if dy in XD:
            for (nm_,em_,fe_,rl_,op_) in XD[dy]:
                if nm_ in kX:
                    if not op_: kX.discard(nm_)
                    continue
                xmin+=em_; xend+=fe_; xp+=rl_
                if op_: xo.add(nm_)
                else: xo.discard(nm_)
        emin=Bc+zmin+amin+gmin+imin+xmin
        loss=eq_prev-emin; mx=max(mx,loss/B0)
        if GUARD_D and loss>=GUARD_D*B0 and loss<GUARD_GAP*B0:
            # il guardiano chiude TUTTO alla soglia (chiusura esatta) e blocca fino al giorno dopo
            NK[0]+=1
            Bc=eq_prev-min(loss,(GUARD_D+GUARD_OV)*B0); carry=0.0; open_=False
            if cur_ti is not None: kZ.add(cur_ti)
            kG|=set(gsz); gsz.clear(); kI|=set(isz); isz.clear(); kX|=set(xo); xo.clear()
            eq_prev=Bc; peak=max(peak,eq_prev)
            if Bc<=B0*(1-GUARD_T): return 'total',dy,mx,mdd
            continue
        if (not GUARD_D) and loss>=LIM_D*B0: return 'daily',dy,mx,mdd
        if loss>=GUARD_GAP*B0 or (GUARD_D and loss>=LIM_D*B0): return 'daily',dy,mx,mdd
        if emin<=B0*(1-GUARD_T): return 'total',dy,mx,mdd
        if zex is not None: Bc+=zex; zend=0.0; open_=False
        Bc+=ap+gp+ip+xp; carry=zend
        eq_end=Bc+(zend if open_ else 0.0)+gend+iend+xend; peak=max(peak,eq_end); mdd=max(mdd,(peak-emin)/B0)
        eq_prev=eq_end
        if GUARD_D and Bc<=B0*(1-GUARD_T): return 'total',dy,mx,mdd
        if Bc>=B0*(1+target) and not open_ and not gsz and not isz and not xo: return 'pass',dy,mx,mdd
    return 'open',None,mx,mdd
def run(starts,rz,ra,rg,ri):
    tot=[];ok=fd=ft=to=0;mxs=[]
    for st in starts:
        o1,d1,m1,dd1=phase(st,0.10,rz,ra,rg,ri); mxs.append(m1)
        if o1=='daily': fd+=1; continue
        if o1=='total': ft+=1; continue
        if o1 in('timeout','open'): to+=1; continue
        tot.append((pd.Timestamp(d1)-pd.Timestamp(st)).days); ok+=1
    return dict(n=len(starts),ok=ok,fail_d=fd,fail_t=ft,open=to,med=float(np.median(tot)) if tot else np.nan,p25=float(np.percentile(tot,25)) if tot else np.nan,p75=float(np.percentile(tot,75)) if tot else np.nan,worst_day=100*max(mxs))
SB=[str(x.date()) for x in pd.date_range('2020-01-01','2025-06-01',freq='MS')]+[str(x.date()) for x in pd.date_range('2025-01-01','2025-06-30',freq='W-MON')]
BASE=(0.5,0.9,0.5,0.15); res=[]
SCEN=[('guardiano 4,7% (chiude esatto, stop totale 9,5%)',0.047,0.095,0.99,0.0),('guardiano 4,7% ma non ferma oltre -6% (gap)',0.047,0.095,0.06,0.0)]
def go(lab,names,base,starts=None):
    global XD,GUARD_D,GUARD_T,GUARD_GAP,GUARD_OV
    XD=build_xd(names)
    for sc,gd_,gt,gap,ov in SCEN:
        GUARD_D,GUARD_T,GUARD_GAP,GUARD_OV=gd_,gt,gap,ov; NK[0]=0
        a=run(starts or SB,*base); a.update(K=KK,lab=lab,x='+'.join(names),base='/'.join(map(str,base)),scen=sc,chiusure_guardiano=NK[0]); res.append(a); print(a,flush=True)
    pd.DataFrame(res).to_csv(OUTCSV,index=False)



OUTCSV=sys.argv[1]
SBN=[str(x.date()) for x in pd.date_range('2024-10-07','2025-06-30',freq='W-MON')]
R4=['GoldenEmily:MEDIO','YenZoe:MEDIO','DowNostro:MEDIO']; b1=(0.5,0.9,0.5,0.15)
for K in (1.0,2.0):
    KK=K; B0=80000.0*K; START=80000.0*K
    go('riga 4',R4,b1)
    go('riga 4 + StefyGold MEDIO',R4+['StefyGold:MEDIO'],b1)
    go('riga 4 + ClauOro MEDIO',R4+['ClauOro:MEDIO'],b1)
    go('riga 4 + StefyGold + ClauOro MEDIO',R4+['StefyGold:MEDIO','ClauOro:MEDIO'],b1)
    go('riga 4 + StefyGold + ClauOro PROP',R4+['StefyGold:PROP','ClauOro:PROP'],b1)
    go('[NAS] riga 4',R4,b1,SBN)
    go('[NAS] riga 4 + NasLory MEDIO',R4+['NasLory:MEDIO'],b1,SBN)
    go('[NAS] riga 4 + NasLory + StefyGold + ClauOro MEDIO',R4+['NasLory:MEDIO','StefyGold:MEDIO','ClauOro:MEDIO'],b1,SBN)
    go('[NAS] riga 4 + NasLory + StefyGold + ClauOro PROP',R4+['NasLory:PROP','StefyGold:PROP','ClauOro:PROP'],b1,SBN)
