"""Challenge FTMO 80k: GoldenZoe (v1.14 V2) + GoldenArtu P3 + GBPUSD_H + Gold_Ichimoku_TK. Uso: challenge_4ea_ichimoku.py <out_csv>"""
import os,sys,json,itertools
os.environ['FRI']='0'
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
# Ichimoku
d,m=F.carica_mercato('XAUUSD'); S=GI.segnali(d)
if os.environ.get('ICHI_FRI')=='1':
    import ichimoku_venerdi as IV; T=IV.simula(d,S,fri=True)
else: T=MI.simula(d,S,np.ones(len(d),bool),'cross')
T=T; T=T[(T.ts_open>='2014-12-01')&(T.ts_close<='2026-11-13')].reset_index(drop=True)
idx=d.index; Aatr=S.atr.values; O=d.open.values; L=d.low.values; C=d.close.values; ID={}
for k,r in enumerate(T.itertuples()):
    e=idx.get_loc(r.ts_open); j=idx.get_loc(r.ts_close); ent=O[e]; dist=1.5*Aatr[e-1]; cr=r.cost_R
    seg=pd.DataFrame({'lo':L[e:j+1],'cl':C[e:j+1]},index=idx[e:j+1]); seg['dd']=seg.index.normalize(); g=seg.groupby('dd')
    fmin=((g.lo.min()-ent)/dist-cr).clip(lower=-1.0-cr).values; fend=((g.cl.last()-ent)/dist-cr).values; days=g.lo.min().index.values
    for q,u in enumerate(days):
        ex=(q==len(days)-1); ID.setdefault(np.datetime64(u,'D'),[]).append((k,float(fmin[q]),float(fend[q]) if not ex else float(r.Rn),float(r.Rn),ex))
print('GBPUSD_H op',len(G),'Ichimoku op',len(T),flush=True)

import pickle
SER=pickle.load(open('/tmp/claude-0/gold6_series3.pkl','rb'))
def build_xd(names):
    XD={}
    for nm in names:
        for dy,(em,fe,rl,op) in SER[('weekend',nm,os.environ.get('PROF','MEDIO'))].items(): XD.setdefault(dy,[]).append((nm,em,fe,rl,op))
    return XD
XD={}
B0=80000.0; LIM_D=0.05; LIM_T=0.10; CAP=900
START=float(os.environ.get('START_BAL','77600'))
def phase(start,target,rz,ra,rg,ri):
    ch=[t for t in chain(pd.Timestamp(start)) if t['texit']<=pd.Timestamp('2026-11-13')]
    gd={}
    for ti,t in enumerate(ch):
        for rix,row in enumerate(t['rows']): gd[np.datetime64(row[0],'D')]=(ti,rix)
    s0=np.datetime64(start,'D'); keys=set(gd)|set(dd for dd in A if dd>=s0)|set(dd for dd in GD if dd>=s0)|set(dd for dd in ID if dd>=s0)|set(dd for dd in XD if dd>=s0)
    days=sorted(dd for dd in keys if dd>=s0)
    xo=set(); Bc=START; eq_prev=START; oz=0.0; carry=0.0; open_=False; gsz={}; isz={}; mx=0.0; mdd=0.0; peak=START
    for n_,dy in enumerate(days):
        if n_>CAP: return 'timeout',dy,mx,mdd
        zmin=zend=0.0; zex=None
        if dy in gd:
            ti,rix=gd[dy]; t=ch[ti]; _,fmin,fend=t['rows'][rix]
            if rix==0 and rz>0: oz=Bc*rz/100.0/t['risk']
            zmin=oz*fmin if rz>0 else 0; zend=oz*fend if rz>0 else 0; open_=True
            if rix==len(t['rows'])-1: zex=oz*t['freal'] if rz>0 else 0.0
        elif open_: zmin=zend=carry
        amin=ap=0.0
        if ra>0 and dy in A:
            rk=Bc*ra/100.0; R,f=A[dy]; amin=rk*f; ap=rk*R
        gmin=gend=gp=0.0
        if rg>0 and dy in GD:
            for (k,fm,fe,R,ex) in GD[dy]:
                if k not in gsz: gsz[k]=Bc*rg/100.0
                gmin+=gsz[k]*fm; gend+=gsz[k]*fe
                if ex: gp+=gsz[k]*R; gend-=gsz[k]*fe; del gsz[k]
        imin=iend=ip=0.0
        if ri>0 and dy in ID:
            for (k,fm,fe,R,ex) in ID[dy]:
                if k not in isz: isz[k]=Bc*ri/100.0
                imin+=isz[k]*fm; iend+=isz[k]*fe
                if ex: ip+=isz[k]*R; iend-=isz[k]*fe; del isz[k]
        xmin=xend=xp=0.0
        if dy in XD:
            for (nm_,em_,fe_,rl_,op_) in XD[dy]:
                xmin+=em_; xend+=fe_; xp+=rl_
                if op_: xo.add(nm_)
                else: xo.discard(nm_)
        emin=Bc+zmin+amin+gmin+imin+xmin
        loss=eq_prev-emin; mx=max(mx,loss/B0)
        if loss>=LIM_D*B0: return 'daily',dy,mx,mdd
        if emin<=B0*(1-LIM_T): return 'total',dy,mx,mdd
        if zex is not None: Bc+=zex; zend=0.0; open_=False
        Bc+=ap+gp+ip+xp; carry=zend
        eq_end=Bc+(zend if open_ else 0.0)+gend+iend+xend; peak=max(peak,eq_end); mdd=max(mdd,(peak-emin)/B0)
        eq_prev=eq_end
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
    return dict(n=len(starts),ok=ok,fail_d=fd,fail_t=ft,open=to,med=float(np.median(tot)) if tot else np.nan,worst_day=100*max(mxs))
SB=[str(x.date()) for x in pd.date_range('2020-01-01','2025-06-01',freq='MS')]+[str(x.date()) for x in pd.date_range('2025-01-01','2025-06-30',freq='W-MON')]
NAMES=['GoldenCla','GoldenMax','GoldenTommy','GoldenLory','GoldenNiky','GoldenEmily']
import itertools as it
BASE=(0.5,0.9,0.5,0.15); res=[]
def go(lab,names,base):
    global XD
    XD=build_xd(names); a=run(SB,*base); a.update(lab=lab,x='+'.join(names),base='/'.join(map(str,base))); res.append(a); print(a,flush=True); pd.DataFrame(res).to_csv(sys.argv[1],index=False)
go('base',[],BASE)
for n in NAMES: go('base+X',[n],BASE)
if not os.environ.get('SOLO_BASEX'):
    for n in NAMES: go('solo',[n],(0,0,0,0))
    for p in it.combinations(NAMES,2): go('coppia',list(p),(0,0,0,0))
