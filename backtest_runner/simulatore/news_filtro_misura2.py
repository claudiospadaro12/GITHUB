#!/usr/bin/env python3
"""Misura filtro NFP+IPC+FOMC sui 4 EA nostri. Criteri: report/NEWS_FILTRO_MISURA_CRITERI_2026-12-09.md (AGGIUNTA 2). Uso: python3 -I news_filtro_misura2.py out.txt out.csv"""
import sys,io,gzip,json
import numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
OUT,OUTCSV=sys.argv[1:3]; lines=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); lines.append(s)
rng=np.random.default_rng(20261209)
raw=gzip.open('/home/user/GITHUB/report/BB_V4_FILTRI_dati/abtg_news_hist_G8.csv.gz','rb').read().decode('cp1252',errors='replace')
ev=pd.read_csv(io.StringIO(raw),sep=';'); ev.columns=['t','imp','ccy','title']; ev['t']=pd.to_datetime(ev.t,format='%Y.%m.%d %H:%M'); ev['tl']=ev.title.str.lower()
ev=ev[(ev.ccy=='USD')&(ev.imp=='High')]
def nth_sun(y,mo,n):
    d=pd.Timestamp(y,mo,1); return d+pd.Timedelta(days=(6-d.weekday())%7+7*(n-1))
def usdst(u): return nth_sun(u.year,3,2)+pd.Timedelta(hours=7)<=u<nth_sun(u.year,11,1)+pd.Timedelta(hours=6)
def to_ftmo(t):  # t in BCM (GMT+1 fisso) -> ora server FTMO
    u=t-pd.Timedelta(hours=1); return u+pd.Timedelta(hours=3 if usdst(u) else 2)
NFP=ev.tl.str.contains('libri paga non agricoli'); IPC=ev.tl.str.startswith('ipc'); FED=ev.tl.str.contains('decisione del tasso di interesse della fed'); PC=ev.tl.str.contains('conferenza stampa del fomc')
def win(kind,clock):
    if kind=='F3': parts=[(NFP,50,30),(IPC,60,120),(FED,60,30),(PC,30,30)]
    else: parts=[(NFP|IPC|FED|PC,30,15)]
    S=[];F=[]
    for m,b,a in parts:
        t=ev[m].t
        if clock=='FTMO': t=t.apply(to_ftmo)
        S+=list(t-pd.Timedelta(minutes=b)); F+=list(t+pd.Timedelta(minutes=a))
    o=np.argsort(S); S=np.array(S,dtype='datetime64[ns]')[o]; F=np.array(F,dtype='datetime64[ns]')[o]; ms=[];mf=[]
    for x,y in zip(S,F):
        if ms and x<=mf[-1]: mf[-1]=max(mf[-1],y)
        else: ms.append(x); mf.append(y)
    return np.array(ms),np.array(mf)
# ---- operazioni dei 4 EA: DataFrame con apre, chiude, R
import fastsim as FS
def fs(specfile):
    sp=json.load(open('/home/user/GITHUB/ea_factory/specs/'+specfile)); d,m=FS.carica_mercato(sp['market']); t=FS.simula(sp,d,m)
    return pd.DataFrame({'apre':t.t_in.values,'chiude':t.t_out.values,'R':t.R.values})
EA={}
EA['GoldenZoe (oro H4, FTMO)']=(fs('EAF_GoldenZoeF.json'),'FTMO')
EA['ClauBigben (GBPUSD H4, FTMO)']=(fs('EAF_RSIPB_GBPUSD_H.json'),'FTMO')
ic=pd.read_pickle('/tmp/claude-0/ichi_tester_trades.pkl'); EA['GoldichiClau (oro H1, tester BCM)']=(pd.DataFrame({'apre':ic.ts_open.values,'chiude':ic.ts_close.values,'R':ic.Rn.values}),'BCM')
import motore_breakout_d1_v2 as M
M.GAPFIX=True
out=[]; kind,filt,k,m_=('P3',1,1.0,3)
for i in range(70,M.nd-1):
    if M.wd[i]>=5 or np.isnan(M.atr[i-1]): continue
    if filt and not (M.rng_[i-1]<0.8*M.atr[i-1]): continue
    hh,ll=M.levels(kind,i); s,e=M.first[i],M.last[i]; hi=M.H[s:e]; lo=M.L[s:e]
    tb=np.argmax(hi>=hh) if (not np.isnan(hh) and (hi>=hh).any()) else -1
    ts=np.argmax(lo<=ll) if (not np.isnan(ll) and (lo<=ll).any()) else -1
    if tb<0 and ts<0: continue
    if tb>=0 and (ts<0 or tb<=ts): side=1; t=tb; px=hh
    else: side=-1; t=ts; px=ll
    px=max(px,M.O[s+t]) if side==1 else min(px,M.O[s+t]); sl=k*M.atr[i-1]; slp=px-side*sl; tpp=px+side*m_*sl; j0=s+t
    h2=M.H[j0:e]; l2=M.L[j0:e]
    if side==1: hs=np.nonzero(l2<=slp)[0]; ht=np.nonzero(h2>=tpp)[0]
    else: hs=np.nonzero(h2>=slp)[0]; ht=np.nonzero(l2<=tpp)[0]
    a1=hs[0] if len(hs) else 10**9; a2=ht[0] if len(ht) else 10**9
    if a1<=a2 and a1<10**9: ex=slp; q=a1
    elif a2<a1: ex=tpp; q=a2
    else: ex=M.C[e-1]; q=len(h2)-1
    out.append((M.ix[j0],M.ix[j0+q],(side*(ex-px)-M.COST)/sl))
EA['GoldenArtu (oro, FTMO)']=(pd.DataFrame(out,columns=['apre','chiude','R']),'FTMO')
def pf(x):
    g=x[x>0].sum(); l=-x[x<0].sum(); return g/l if l>0 else np.inf
def ddf(x): c=np.cumsum(x); return (np.maximum.accumulate(np.concatenate([[0],c]))[1:]-c).max()
def wdf(df): return df.groupby(df.chiude.dt.date).R.sum().min()
rows=[]
for name,(df,clock) in EA.items():
    df=df[df.apre>=pd.Timestamp('2013-01-03')].sort_values('chiude').reset_index(drop=True); R=df.R.values; N=len(df); tmed=df.chiude.quantile(.5)
    b=dict(pf=pf(R),R=R.sum(),dd=ddf(R),wd=wdf(df))
    P('\n### %s: %d operazioni %s..%s | PF %.2f | R totale %.1f | DD %.1f R | giorno peggiore %.1f R'%(name,N,df.apre.min().date(),df.apre.max().date(),b['pf'],b['R'],b['dd'],b['wd']))
    for kind in ('F3','F3L'):
        ws,wf=win(kind,clock)
        for mode in ('E','O'):
            o=df.apre.values; c=df.chiude.values; i=np.searchsorted(wf,o,side='left'); ok=i<len(ws); rem=np.zeros(N,bool)
            rem[ok]=(ws[i[ok]]<=o[ok]) if mode=='E' else (ws[i[ok]]<=c[ok])
            kk=int(rem.sum()); keep=df[~rem]; Rk=keep.R.values
            pfs=np.empty(1500); dds=np.empty(1500)
            for j in range(1500):
                ix=rng.permutation(N)[kk:]; ix.sort(); pfs[j]=pf(R[ix]); dds[j]=ddf(R[ix])
            pk=pf(Rk); dk=ddf(Rk); pctpf=100*np.mean(pfs<pk); pctdd=100*np.mean(dds>dk)
            hh=[]
            for half in (df.chiude<=tmed,df.chiude>tmed):
                r0=df.R.values[half.values]; rr=rem[half.values]; hh.append(pf(r0[~rr])-pf(r0))
            dR=100*(Rk.sum()-b['R'])/abs(b['R']) if b['R'] else np.nan
            rm=R[rem].mean() if kk else np.nan; kp=Rk.mean()
            good=(pk-b['pf']>=0.10 and dR>=-15 and pctpf>=95 and hh[0]>0 and hh[1]>0)
            gdd=(dk<b['dd'] and pctdd>=95 and dR>=-15)
            ver='PIU CONVENIENTE' if good else ('CONVENIENTE SUL DD' if gdd else ('NON CONVENIENTE' if (dR<-5 and pk-b['pf']<0.05) else 'neutro'))
            P('  %s-%s tolte %4d (%4.1f%%) | PF %.2f (%+.2f, perc. %2.0f) | R %+.1f%% | DD %.1f (%+.1f, perc. %2.0f) | g.peggiore %.1f (%+.1f) | R medio tolte %+.3f vs tenute %+.3f | meta1 %+.2f meta2 %+.2f | %s'%(kind,mode,kk,100*kk/N,pk,pk-b['pf'],pctpf,dR,dk,dk-b['dd'],pctdd,wdf(keep),wdf(keep)-b['wd'],rm,kp,hh[0],hh[1],ver))
            rows.append(dict(ea=name,filtro=kind,modo=mode,n=N,tolte=kk,pct=100*kk/N,pf_base=b['pf'],pf=pk,perc_pf=pctpf,dR_pct=dR,dd_base=b['dd'],dd=dk,perc_dd=pctdd,wd_base=b['wd'],wd=wdf(keep),R_tolte=rm,R_tenute=kp,meta1=hh[0],meta2=hh[1],verdetto=ver))
Rr=pd.DataFrame(rows); Rr.to_csv(OUTCSV,index=False)
E_=Rr[(Rr.modo=='E')]; F3=E_[E_.filtro=='F3']
P('\n### RIEPILOGO (modo E, F3)')
P('P1 PF entro +-0,10:',int(((F3.pf-F3.pf_base).abs()<=0.10).sum()),'/4 | P2 R totale tra -3% e -12%:',int(((F3.dR_pct<=-3)&(F3.dR_pct>=-12)).sum()),'/4 | P3 PIU CONVENIENTE:',int((F3.verdetto=='PIU CONVENIENTE').sum()),'| P4 DD con perc. < 95:',int((F3.perc_dd<95).sum()),'/4')
a=E_[E_.filtro=='F3'].set_index('ea').pct; b=E_[E_.filtro=='F3L'].set_index('ea').pct; P('P5 F3L toglie piu di F3 in',int((b>a).sum()),'EA su 4')
P('verdetti E:',E_.verdetto.value_counts().to_dict())
open(OUT,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
