"""Conto finanziato 80k: guadagno su 12 mesi per combinazione, con guardiano 4,7%/9,5% (stesse serie del challenge). Uso: funded_annuo.py <out_csv>"""
import os,sys,json,itertools
os.environ['FRI']='2'
import numpy as np,pandas as pd
src=open('/home/user/GITHUB/backtest_runner/simulatore/gz_artu_dd_flottante.py').read().split("out=['# DD flottante")[0]
exec(src)
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore'); import fastsim as F, gold_ichimoku_tk as GI, ichimoku_migliora as MI
s=json.load(open('/home/user/GITHUB/ea_factory/specs/EAF_RSIPB_GBPUSD_H.json')); s.setdefault('shield',{})['friday_close_hr']=int(os.environ.get('GBP_FRI','-1')); dd_,mm_=F.carica_mercato(s['market']); G=F.simula(s,dd_,mm_)
G=G[(G.t_out>='2014-12-01')&(G.t_out<='2026-07-31')]
GD={}
for k,t in enumerate(G.itertuples()):
    days=pd.bdate_range(t.t_in.normalize(),t.t_out.normalize())
    for q,u in enumerate(days):
        ex=(q==len(days)-1); f=min(t.R,0.0); GD.setdefault(np.datetime64(u,'D'),[]).append((k,f,f,t.R,ex))
# Ichimoku: operazioni vere del tester BCM v3.10 (ichimoku_tester_trades.py)
T=pd.read_pickle('/tmp/claude-0/ichi_tester_trades.pkl'); T=T[(T.ts_open>='2014-12-01')&(T.ts_close<='2026-07-31')].reset_index(drop=True); ID={}
for k,r in enumerate(T.itertuples()):
    n=len(r.days)
    for q,u in enumerate(r.days):
        ex=(q==n-1); ID.setdefault(np.datetime64(u,'D'),[]).append((k,float(r.fmin[q]),float(r.Rn) if ex else float(r.fend[q]),float(r.Rn),ex))
print('GBPUSD_H op',len(G),'Ichimoku op (tester)',len(T),flush=True)

import pickle
SER=pickle.load(open('/tmp/claude-0/gold6_series3.pkl','rb'))
SER.update(pickle.load(open('/tmp/claude-0/yenzoe_series.pkl','rb')))
SER.update(pickle.load(open('/tmp/claude-0/dow_series.pkl','rb')))
SER.update(pickle.load(open('/tmp/claude-0/nas_series.pkl','rb')))
def build_xd(names):
    XD={}
    for nm in names:
        nm,_,pr=nm.partition(':'); pr=pr or 'MEDIO'
        for dy,(em,fe,rl,op) in SER[('safe',nm,pr)].items(): XD.setdefault(dy,[]).append((nm+pr,em,fe,rl,op))
    return XD
XD={}
B0=80000.0; LIM_D=0.05; LIM_T=0.10; CAP=900
START=float(os.environ.get('START_BAL','77600'))
GUARD_D=0.0; GUARD_T=0.10; GUARD_GAP=0.99; GUARD_OV=0.0; NK=[0]
_CH={}
_chain=chain
def chain(st):
    k=str(st)
    if k not in _CH: _CH[k]=_chain(st)
    return _CH[k]
def phase(start,hor,rz,ra,rg,ri):
    ch=[t for t in chain(pd.Timestamp(start)) if t['texit']<=pd.Timestamp('2026-07-31')]
    gd={}
    for ti,t in enumerate(ch):
        for rix,row in enumerate(t['rows']): gd[np.datetime64(row[0],'D')]=(ti,rix)
    s0=np.datetime64(start,'D'); keys=set(gd)|set(dd for dd in A if dd>=s0)|set(dd for dd in GD if dd>=s0)|set(dd for dd in ID if dd>=s0)|set(dd for dd in XD if dd>=s0)
    days=sorted(dd for dd in keys if dd>=s0)
    days=[dd for dd in days if dd<=np.datetime64('2026-07-31')]
    xo=set(); kZ=set(); kG=set(); kI=set(); kX=set(); cur_ti=None
    Bc=START; eq_prev=START; oz=0.0; carry=0.0; open_=False; gsz={}; isz={}; mx=0.0; mdd=0.0; peak=START
    for n_,dy in enumerate(days):
        if int((dy-s0)/np.timedelta64(1,'D'))>=hor: return 'ok',dy,mx,mdd,eq_prev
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
            if Bc<=B0*(1-GUARD_T): return 'total',dy,mx,mdd,eq_prev
            continue
        if (not GUARD_D) and loss>=LIM_D*B0: return 'daily',dy,mx,mdd,eq_prev
        if loss>=GUARD_GAP*B0 or (GUARD_D and loss>=LIM_D*B0): return 'daily',dy,mx,mdd,eq_prev
        if emin<=B0*(1-GUARD_T): return 'total',dy,mx,mdd,eq_prev
        if zex is not None: Bc+=zex; zend=0.0; open_=False
        Bc+=ap+gp+ip+xp; carry=zend
        eq_end=Bc+(zend if open_ else 0.0)+gend+iend+xend; peak=max(peak,eq_end); mdd=max(mdd,(peak-emin)/B0)
        eq_prev=eq_end; EQ.append((dy,eq_end,emin))
        if GUARD_D and Bc<=B0*(1-GUARD_T): return 'total',dy,mx,mdd,eq_prev
    return 'open',None,mx,mdd,eq_prev


EQ=[]
BASE=(0.5,0.9,0.5,0.15)
LEG={'Emily':'GoldenEmily','Max':'GoldenMax','Lory':'GoldenLory','Niky':'GoldenNiky','Yen':'YenZoe','Dow':'DowNostro'}
def run(lab,legs,prof,mult):
    global XD,GUARD_D,GUARD_T,GUARD_GAP,GUARD_OV,LIM_D,EQ
    XD=build_xd([LEG[l]+':'+prof for l in legs]); GUARD_D=0.0; GUARD_T=0.99; GUARD_GAP=0.999; GUARD_OV=0.0; LIM_D=9.0
    EQ=[]; b=tuple(round(x*mult,4) for x in BASE)
    o=phase('2020-01-02',5000,*b)
    d=pd.DataFrame(EQ,columns=['d','eq','emin']); d['d']=pd.to_datetime(d['d'])
    d=d.set_index('d')
    eq=d['eq']; peak=eq.cummax(); mdd=float(((peak-d['emin'])/peak).max()*100)
    yrs=(eq.index[-1]-eq.index[0]).days/365.25; tot=(eq.iloc[-1]/80000-1)*100
    cagr=((eq.iloc[-1]/80000)**(1/yrs)-1)*100
    ye=eq.groupby(eq.index.year).last(); prev=80000; yr={}
    for y,v in ye.items(): yr[y]=(v/prev-1)*100; prev=v
    wd=float(((eq.diff()/eq.shift(1)).min())*100)
    return dict(lab=lab,tot=tot,cagr=cagr,mdd=mdd,worst_day=wd,calmar=cagr/mdd if mdd else 0,**{('a%d'%y):v for y,v in yr.items()}, eq_fin=eq.iloc[-1], giorni=len(d))
rows=[]
for lab,legs,prof,m in [('4 EA nostri x1',[],'MEDIO',1.0),('4 EA nostri x1,5',[],'MEDIO',1.5),
  ('4 EA + Emily,Lory,Yen,Dow PROP',['Emily','Lory','Yen','Dow'],'PROP',1.0),
  ('4 EA + Emily,Yen,Dow MEDIO (riga 4)',['Emily','Yen','Dow'],'MEDIO',1.0),
  ('4 EA + Emily,Lory,Yen,Dow MEDIO',['Emily','Lory','Yen','Dow'],'MEDIO',1.0),
  ('4 EA x1,5 + Max,Emily,Yen,Dow MEDIO',['Max','Emily','Yen','Dow'],'MEDIO',1.5),
  ('Emily,Yen,Dow MEDIO (senza i 4)',['Emily','Yen','Dow'],'MEDIO',0.0),
  ('4 EA + Emily,Lory,Niky,Max,Yen,Dow PROP',['Emily','Lory','Niky','Max','Yen','Dow'],'PROP',1.0)]:
    r=run(lab,legs,prof,m); rows.append(r); print(lab[:44].ljust(44),'tot %.0f%% cagr %.1f%% mdd %.1f%% gp %.1f%% calmar %.2f'%(r['tot'],r['cagr'],r['mdd'],r['worst_day'],r['calmar']),{k:round(v,1) for k,v in r.items() if k.startswith('a20')},flush=True)
pd.DataFrame(rows).to_csv('/tmp/claude-0/-home-user-GITHUB/c2d73886-9ef2-5105-8937-d770bc36d6df/scratchpad/own_acc.csv',index=False)
