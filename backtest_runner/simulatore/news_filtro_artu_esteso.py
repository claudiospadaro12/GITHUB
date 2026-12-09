#!/usr/bin/env python3
"""Test esteso filtro news su GoldenArtu. Criteri: report/NEWS_FILTRO_MISURA_CRITERI_2026-12-09.md (AGGIUNTA 3). Uso: python3 -I news_filtro_artu_esteso.py out.txt out.csv"""
import sys,io,gzip
import numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
OUT,OUTCSV=sys.argv[1:3]; lines=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); lines.append(s)
rng=np.random.default_rng(20261209)
NPERM=2000
raw=gzip.open('/home/user/GITHUB/report/BB_V4_FILTRI_dati/abtg_news_hist_G8.csv.gz','rb').read().decode('cp1252',errors='replace')
ev=pd.read_csv(io.StringIO(raw),sep=';'); ev.columns=['t','imp','ccy','title']; ev['t']=pd.to_datetime(ev.t,format='%Y.%m.%d %H:%M'); ev['tl']=ev.title.str.lower()
ev=ev[(ev.ccy=='USD')&(ev.imp=='High')]
def nth_sun(y,mo,n):
    d=pd.Timestamp(y,mo,1); return d+pd.Timedelta(days=(6-d.weekday())%7+7*(n-1))
def usdst(u): return nth_sun(u.year,3,2)+pd.Timedelta(hours=7)<=u<nth_sun(u.year,11,1)+pd.Timedelta(hours=6)
def u2f(u): return u+pd.Timedelta(hours=3 if usdst(u) else 2)
def to_ftmo(t): return u2f(t-pd.Timedelta(hours=1))
NFP=ev.tl.str.contains('libri paga non agricoli'); IPC=ev.tl.str.startswith('ipc'); FED=ev.tl.str.contains('decisione del tasso di interesse della fed'); PC=ev.tl.str.contains('conferenza stampa del fomc')
ALLM=NFP|IPC|FED|PC
def cal(m): return list(ev[m].t.apply(to_ftmo))
def merge(S,F):
    o=np.argsort(S); S=np.array(S,dtype='datetime64[ns]')[o]; F=np.array(F,dtype='datetime64[ns]')[o]; ms=[];mf=[]
    for x,y in zip(S,F):
        if ms and x<=mf[-1]: mf[-1]=max(mf[-1],y)
        else: ms.append(x); mf.append(y)
    return np.array(ms),np.array(mf)
def win(parts):  # parts: lista (lista_eventi, min_prima, min_dopo)
    S=[];F=[]
    for t,b,a in parts:
        S+=[x-pd.Timedelta(minutes=b) for x in t]; F+=[x+pd.Timedelta(minutes=a) for x in t]
    return merge(S,F)
# ---- NFP per regola (UTC, 08:30 New York) ----
def nfp_rule(y0,y1):
    out=[]
    for y in range(y0,y1+1):
        for mo in range(1,13):
            d=pd.Timestamp(y,mo,12); sat=d+pd.Timedelta(days=(5-d.weekday())%7); rel=sat+pd.Timedelta(days=20)  # venerdi
            u=rel+pd.Timedelta(hours=13,minutes=30)
            if usdst(u-pd.Timedelta(hours=1)) : u=rel+pd.Timedelta(hours=12,minutes=30)
            out.append(u)
    return out
NR=[u2f(u) for u in nfp_rule(2004,2026)]
NR=[t for t in NR if t<pd.Timestamp('2026-11-18')]
cn=pd.Series(cal(NFP)); cn_d=set(cn.dt.date); nr_d=set(t.date() for t in NR if t>=pd.Timestamp('2013-01-03'))
inter=len(cn_d&nr_d); P('### Validazione regola NFP 2013-2026: calendario %d date NFP, regola %d, coincidenti (stesso giorno) %d = %.1f%% del calendario; solo regola: %s; solo calendario: %s'%(len(cn_d),len(nr_d),inter,100*inter/len(cn_d),sorted(nr_d-cn_d)[:8],sorted(cn_d-nr_d)[:8]))
# ---- Artu ----
import motore_breakout_d1_v2 as M
M.GAPFIX=True
def artu(kind,k,m_,filt=1):
    out=[]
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
    return pd.DataFrame(out,columns=['apre','chiude','R']).sort_values('chiude').reset_index(drop=True)
def pf(x):
    g=x[x>0].sum(); l=-x[x<0].sum(); return g/l if l>0 else np.inf
def ddf(x):
    if len(x)==0: return 0.0
    c=np.cumsum(x); return (np.maximum.accumulate(np.concatenate([[0],c]))[1:]-c).max()
def test(df,w,label,rows,extra=None,verbose=True):
    ws,wf=w; N=len(df); R=df.R.values; o=df.apre.values
    i=np.searchsorted(wf,o,side='left'); ok=i<len(ws); rem=np.zeros(N,bool); rem[ok]=ws[i[ok]]<=o[ok]
    kk=int(rem.sum()); Rk=R[~rem]; b_pf=pf(R); b_dd=ddf(R); b_R=R.sum()
    pk=pf(Rk); dk=ddf(Rk); dR=100*(Rk.sum()-b_R)/abs(b_R) if b_R else np.nan
    if 0<kk<N:
        pfs=np.empty(NPERM); dds=np.empty(NPERM)
        for j in range(NPERM):
            ix=np.sort(rng.permutation(N)[kk:]); pfs[j]=pf(R[ix]); dds[j]=ddf(R[ix])
        pp=100*np.mean(pfs<pk); pd_=100*np.mean(dds>dk)
    else: pp=pd_=np.nan
    gdd=(dk<b_dd and pd_>=95 and dR>=-15)
    r=dict(label=label,n=N,tolte=kk,pct=100*kk/N if N else 0,pf_base=b_pf,pf=pk,perc_pf=pp,dR_pct=dR,dd_base=b_dd,dd=dk,perc_dd=pd_,dd_conv=bool(gdd)); 
    if extra: r.update(extra)
    rows.append(r)
    if verbose: P('  %-34s n %3d tolte %3d (%4.1f%%) | PF %.2f -> %.2f (perc %3.0f) | R %+5.1f%% | DD %.1f -> %.1f (perc %3.0f) %s'%(label,N,kk,r['pct'],b_pf,pk,pp,dR,b_dd,dk,pd_,'DD CONV' if gdd else ''))
    return r,rem
rows=[]
ref=artu('P3',1.0,3.0); ref13=ref[ref.apre>=pd.Timestamp('2013-01-03')].reset_index(drop=True)
P('\n### Cella di riferimento P3/filtro/SL1/TP3: %d operazioni tutto il periodo (%s..%s), %d dal 2013, PF %.2f dal 2013, %.2f tutto, DD %.1f R'%(len(ref),ref.apre.min().date(),ref.apre.max().date(),len(ref13),pf(ref13.R.values),pf(ref.R.values),ddf(ref.R.values)))
# T1 finestre
P('\n### T1 finestre, cella di riferimento, dal 2013, modo E')
cF=cal(FED); cP=cal(PC); cI=cal(IPC); cN=cal(NFP); cA=cal(ALLM)
W={}
W['A F3 (NFP50/30 IPC60/120 FOMC60/30 PC30/30)']=win([(cN,50,30),(cI,60,120),(cF,60,30),(cP,30,30)])
for b,a in ((15,15),(30,30),(60,60),(120,120),(240,240)): W['%s tutte USA High %d/%d'%('BCDEF'[(15,30,60,120,240).index(b)],b,a)]=win([(cA,b,a)])
W['G solo NFP 50/30']=win([(cN,50,30)]); W['H solo IPC 60/120']=win([(cI,60,120)]); W['I solo FOMC 60/30+PC 30/30']=win([(cF,60,30),(cP,30,30)])
for k_,w in W.items(): test(ref13,w,k_,rows,dict(blocco='T1'))
# T2 anni con regola NFP
P('\n### T2 anni, regola NFP (calendario assente prima del 2013), cella di riferimento, modo E')
for b,a in ((50,30),(30,30),(60,60),(120,120)):
    w=win([(NR,b,a)])
    for nm,d in (('2004-2012',ref[ref.apre<pd.Timestamp('2013-01-03')]),('2013-2026',ref13),('tutto',ref)):
        test(d.reset_index(drop=True),w,'NFP-regola %d/%d %s'%(b,a,nm),rows,dict(blocco='T2'))
# T3 celle
P('\n### T3 celle (kind x SL x TP, filtro compressione), F3 dal 2013 e NFP-regola 50/30 tutto')
wF3=W['A F3 (NFP50/30 IPC60/120 FOMC60/30 PC30/30)']; wNR=win([(NR,50,30)])
c3=[]
for kind in ('N10','N20','P2','P3'):
    for k in (1.0,1.5):
        for m_ in (2.0,3.0):
            d=artu(kind,k,m_); d13=d[d.apre>=pd.Timestamp('2013-01-03')].reset_index(drop=True)
            r1,_=test(d13,wF3,'%s k%.1f m%.0f F3 2013+'%(kind,k,m_),rows,dict(blocco='T3a'))
            r2,_=test(d.reset_index(drop=True),wNR,'%s k%.1f m%.0f NFPreg tutto'%(kind,k,m_),rows,dict(blocco='T3b')); c3.append((r1['dd_conv'],r2['dd_conv'],r1['dd']<r1['dd_base'],r2['dd']<r2['dd_base']))
c3=np.array(c3); P('  celle con DD CONVENIENTE: F3 %d/16, NFP-regola %d/16 | DD piu basso (senza soglia): F3 %d/16, NFP-regola %d/16'%tuple(c3.sum(0)))
# T4 episodio
P('\n### T4 episodio, cella di riferimento, F3, dal 2013')
r,rem=test(ref13,wF3,'riferimento',rows,dict(blocco='T4'),verbose=False)
R=ref13.R.values; c=np.cumsum(R); pk_=np.maximum.accumulate(np.concatenate([[0],c]))[1:]; dd=pk_-c; tr=int(dd.argmax()); pe=int(np.argmax(c[:tr+1])) if tr>0 else 0
P('  DD massimo di base %.1f R: dal picco del %s (operazione %d) al minimo del %s (operazione %d)'%(dd.max(),ref13.chiude[pe].date(),pe,ref13.chiude[tr].date(),tr))
idx=np.nonzero(rem)[0]; ins=[j for j in idx if pe<j<=tr]
P('  operazioni tolte: %d, dentro la finestra del DD massimo: %d'%(len(idx),len(ins)))
for j in idx: P('    %s R %+.2f%s'%(ref13.apre[j],R[j],'  <== nella finestra del DD massimo' if j in ins else ''))
b_dd=ddf(R); tot=b_dd-ddf(R[~rem]); P('  riduzione totale del DD %.2f R; effetto singolo di ogni operazione tolta (DD base - DD senza quella sola):'%tot)
loo=[]
for j in idx:
    m=np.ones(len(R),bool); m[j]=False; loo.append(b_dd-ddf(R[m]))
P('   ',' '.join('%+.2f'%x for x in loo),'| massimo singolo %.2f = %.0f%% della riduzione totale'%(max(loo),100*max(loo)/tot if tot>0 else np.nan))
rowsb=[]
for a_,b_ in ((2013,2015),(2016,2018),(2019,2021),(2022,2026)):
    mm=(ref13.chiude.dt.year>=a_)&(ref13.chiude.dt.year<=b_); Rb=R[mm.values]; rr=rem[mm.values]
    P('  blocco %d-%d: %d op, tolte %d, DD base %.1f -> filtrato %.1f, R base %.1f -> %.1f'%(a_,b_,len(Rb),rr.sum(),ddf(Rb),ddf(Rb[~rr]),Rb.sum(),Rb[~rr].sum()))
# verdetto
Rr=pd.DataFrame(rows); Rr.to_csv(OUTCSV,index=False)
t1=Rr[Rr.blocco=='T1'].set_index('label'); ra=t1.iloc[0]
t2=Rr[(Rr.blocco=='T2')]; pre=t2[(t2.label.str.contains('50/30'))&(t2.label.str.contains('2004-2012'))].iloc[0]; post=t2[(t2.label.str.contains('50/30'))&(t2.label.str.contains('2013-2026'))].iloc[0]
P('\n### VERDETTO (regole scritte prima)')
a=c3[:,0].mean()>=0.6; P('(a) DD CONVENIENTE in >= 60%% delle celle T3 (F3): %.0f%% -> %s'%(100*c3[:,0].mean(),'SI' if a else 'NO'))
b=(post.dd<post.dd_base and pre.dd<pre.dd_base and pre.perc_dd>=90); P('(b) riferimento NFP-regola: 2013-26 DD %.1f->%.1f perc %.0f; 2004-12 DD %.1f->%.1f perc %.0f (tolte %d) -> %s'%(post.dd_base,post.dd,post.perc_dd,pre.dd_base,pre.dd,pre.perc_dd,pre.tolte,'SI' if b else 'NO'))
cc=(max(loo)/tot<=0.5) if tot>0 else False; P('(c) nessuna singola operazione spiega > 50%% della riduzione: massimo %.0f%% -> %s'%(100*max(loo)/tot if tot>0 else np.nan,'SI' if cc else 'NO'))
d_=ra.dR_pct>=-15; P('(d) costo in R in A <= 15%%: %.1f%% -> %s'%(ra.dR_pct,'SI' if d_ else 'NO'))
P('VERDETTO:','DD ROBUSTO' if (a and b and cc and d_) else 'EPISODIO / NON ROBUSTO')
w=Rr[Rr.label.str.startswith(('E tutte','F tutte'))]; P('P4 (finestre 120/120 e 240/240): R %s, DD conv %s'%(list(w.dR_pct.round(1)),list(w.dd_conv)))
P('P2 pre-2013 perc DD cella rif NFP 50/30: %.0f'%pre.perc_dd,'| P3 celle conv F3 %.0f%%'%(100*c3[:,0].mean()))
open(OUT,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
