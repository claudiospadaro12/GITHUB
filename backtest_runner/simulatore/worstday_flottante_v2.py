#!/usr/bin/env python3
"""Giorno peggiore con FLOTTANTE al minuto: Emily M + YenZoe M + DowCla M (riga 4, gambe UBS) + JackTsla M + ArtuTsla M, 2021-01..2026-11-13, 80.000.
Prezzi: oro FTMO M1 (convertito all'orologio BCM), USDJPY BCM, US30F_T, TSLAD_T (export 21/12). Operazioni = report del tester (R25, R27, R29, R68).
Uso: python3 -I worstday_flottante_v2.py <cartella export estratta> [out_prefix]"""
import sys,glob,collections,datetime as D,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
import validator as V
import pairing as PR
class _V:
    @staticmethod
    def trades(p,kind='pts'): return PR.pair_sorted(p,kind)
V_old=V
V=_V
X=sys.argv[1].rstrip('/')+'/'; OUT=sys.argv[2] if len(sys.argv)>2 else '/tmp/claude-0/s/543974571352/scratchpad/wdf'
CAP=80000.0
T0=pd.Timestamp('2021-01-01'); T1=pd.Timestamp('2026-11-14')
M=pd.date_range(T0,T1,freq='1min'); NM=len(M)
def off(ts): return int(pd.Timestamp(ts.normalize()+pd.Timedelta(hours=12)).tz_localize('Europe/Rome').utcoffset().total_seconds()//3600)
def rep(pat):
    g=glob.glob(pat,recursive=True); assert len(g)==1,(pat,g); return g[0]
def load_csv(sym):
    fs=sorted(glob.glob(X+'ABTG_M1_%s_20*.csv'%sym)); d=pd.concat([pd.read_csv(f,sep=';',usecols=['time','open','high','low','close']) for f in fs])
    d['t']=pd.to_datetime(d.time,format='%Y.%m.%d %H:%M'); d=d.set_index('t').sort_index(); return d[~d.index.duplicated()]
def to_grid(d):
    d=d.reindex(M,method='ffill') if False else d
    g=d[['high','low','close']].reindex(M); 
    # barre mancanti: ffill del close (prezzo fermo)
    c=g.close.ffill(); return g.high.fillna(c).values,g.low.fillna(c).values,c.values
def load_gold():
    fs=sorted(set(glob.glob('/tmp/claude-0/dati_ftmo*/ABTG_M1_XAUUSD_202[1-6].csv')),key=lambda f:(f[-8:],f))
    seen={}; 
    for f in fs: seen[f[-8:]]=f
    ds=[]
    for f in seen.values():
        d=pd.read_csv(f,sep=';'); d.columns=[c.lower() for c in d.columns]
        if 'tickvol' in d: d=d[~((d.time.str.endswith('00:00'))&(d.tickvol>2000))]
        ds.append(d[['time','open','high','low','close']])
    d=pd.concat(ds); d['t']=pd.to_datetime(d.time,format='%Y.%m.%d %H:%M'); d=d.set_index('t').sort_index(); return d[~d.index.duplicated()]
def leg(trades_by_ver,H,L,C,shift_fn=None,kind='pts',KFmap=None):
    """trades: DataFrame con apre,chiude,lato,vol,px_in,netto,lordo. Ritorna (fadv,fcl,real) sulla griglia M."""
    fadv=np.zeros(NM); fcl=np.zeros(NM); real=np.zeros(NM)
    t=trades_by_ver
    sg_=np.where(t.lato=='long',1,-1); dd=(t.px_out-t.px_in)*sg_*t.vol
    cs=(t.lordo/dd).replace([np.inf,-np.inf],np.nan); cs=cs[(dd.abs()>1e-9)]; cs=float(cs[cs>0].median())
    okn=0; tot_=0
    for x in t.itertuples():
        sg=1 if x.lato=='long' else -1
        a=x.apre; c=x.chiude
        _e=M.searchsorted(a.floor('min'))
        if _e<NM:
            tol={'pts':0.005*x.px_in,'jpy':0.05}[kind] if cs<50 or kind=='jpy' else 0.5
            tot_+=1; okn+= (L[_e]-tol<=x.px_in<=H[_e]+tol)
        e=M.searchsorted(a.floor('min')); j=M.searchsorted(c.floor('min'))
        if e>=NM: continue
        j=min(j,NM-1)
        if j>e:
            ex_=(L[e:j] if sg>0 else H[e:j])
            if kind=='pts':
                fadv[e:j]+=(ex_-x.px_in)*sg*x.vol*cs; fcl[e:j]+=(C[e:j]-x.px_in)*sg*x.vol*cs
            else:  # USDJPY: profitto = d(JPY)*vol*100000/USDJPY * k (USD->conto)
                k=KFmap.get(x.Index,1.0)
                fadv[e:j]+=k*(ex_-x.px_in)*sg*x.vol*100000.0/C[e:j]; fcl[e:j]+=k*(C[e:j]-x.px_in)*sg*x.vol*100000.0/C[e:j]
        real[j]+=float(x.netto)
    print('   nan nei prezzi:',int(np.isnan(H).sum()),flush=True) if False else None
    print('   validita: ingresso dentro la barra M1 (+-tolleranza): %d/%d = %.1f%%'%(okn,tot_,100*okn/max(tot_,1)),flush=True)
    return np.nan_to_num(fadv),np.nan_to_num(fcl),real,cs
def clip(df):
    return df[(df.apre>=T0)&(df.apre<T1)]
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
LEG={}
# --- ORO: Emily (prezzi FTMO -> orologio BCM)
g=load_gold(); g.index=g.index-pd.to_timedelta([off(x) for x in g.index],unit='h'); g=g[~g.index.duplicated()].sort_index()
Hg,Lg,Cg=to_grid(g[['high','low','close']])
t=clip(V.trades(rep('/tmp/claude-0/ct/z/UBSR25/UBSR25_T12B_*/**/report/*.htm'))); LEG['Emily']=leg(t,Hg,Lg,Cg)
# --- USDJPY (YenZoe)
u=load_csv('USDJPY'); Hu,Lu,Cu=to_grid(u)
t=clip(V.trades(rep('/tmp/claude-0/ct/z/UBSR27/UBSR27_MEDIOFW2_*/**/report/*.htm'),'jpy'))
sgn=np.where(t.lato=='long',1,-1); fx=(t.px_out-t.px_in)*sgn*t.vol*100000.0/t.px_out; rr=(t.lordo/fx).replace([np.inf,-np.inf],np.nan); mk=rr.median()
KF={i:(float(r) if (r==r and abs(f)>200) else float(mk)) for i,r,f in zip(t.index,rr,fx)}
LEG['YenZoe']=leg(t,Hu,Lu,Cu,kind='jpy',KFmap=KF)
# --- Dow
w=load_csv('US30F_T'); Hw,Lw,Cw=to_grid(w)
t=clip(V.trades(rep('/tmp/claude-0/c1/r29/UBSR29_MEDIOF60_M1_*/**/report/*.htm'))); LEG['DowCla']=leg(t,Hw,Lw,Cw)
# --- Tesla
s=load_csv('TSLAD_T'); Hs,Ls,Cs=to_grid(s)
def tesla(e):
    parts=[]
    for fin in ('A','B'):
        for ver in 'SI':
            df=V.trades(rep('/tmp/claude-0/r68/z/UBSR68_%sM%s%s_M1_*/**/report/*.htm'%(e,fin,ver)))
            parts.append(df[[dst(a.date())==(ver=='S') for a in df.apre]])
    return clip(pd.concat(parts).reset_index(drop=True))
LEG['Jack']=leg(tesla('JAC'),Hs,Ls,Cs); LEG['Artu']=leg(tesla('ART'),Hs,Ls,Cs)
for k,v in LEG.items(): print('%-8s netto %.0f  cs %.4f  fadv min %.0f'%(k,v[2].sum(),v[3],v[0].min()),flush=True)
# --- giorni FTMO (BCM + off) 
offs=np.array([off(x) for x in pd.date_range(T0.normalize(),T1.normalize(),freq='D')]); 
offm=pd.Series(offs,index=pd.date_range(T0.normalize(),T1.normalize(),freq='D')).reindex(M.normalize()).values
dayid=(M+pd.to_timedelta(offm,unit='h')).normalize(); ud,inv=np.unique(dayid.values,return_inverse=True)
def analisi(nomi,label,ret=False):
    fadv=sum(LEG[n][0] for n in nomi); fcl=sum(LEG[n][1] for n in nomi); real=sum(LEG[n][2] for n in nomi)
    cum=np.cumsum(real); E=cum+fadv; Ecl=cum+fcl
    df=pd.DataFrame({'E':E,'Ecl':Ecl,'cum':cum,'F':fcl,'g':inv})
    gb=df.groupby('g'); first=gb.first(); 
    B0=gb.cum.first().values-pd.Series(real).groupby(inv).first().values  # saldo prima del primo minuto del giorno
    F0=gb.F.first().values; ref=B0+np.maximum(F0,0)
    emin=gb.E.min().values; eclmin=gb.Ecl.min().values
    loss=(emin-ref)/CAP*100; lossc=(eclmin-ref)/CAP*100
    i=int(np.argmin(loss)); ddpeak=((np.maximum.accumulate(np.maximum(E,0)+0)-0))
    peak=np.maximum.accumulate(cum+0.0)  # picco del saldo
    dd=((E-np.maximum.accumulate(np.maximum(Ecl,0)))).min()/CAP*100
    # giorno peggiore a chiusura per confronto
    rd=pd.Series(real).groupby(inv).sum().values/CAP*100
    print('%-32s peggior giorno FLOTTANTE %.2f%% (%s) | a prezzi di chiusura %.2f%% | chiuso %.2f%% | giorni < -2%%: %d, < -3%%: %d | DD dal picco %.2f%%'%(label,loss[i],str(ud[i])[:10],lossc.min(),rd.min(),(loss<-2).sum(),(loss<-3).sum(),dd))
    if ret: return loss,ud
    return loss[i],str(ud[i])[:10]
base=['Emily','YenZoe','DowCla']
res={}
for lab,n in (('Emily',['Emily']),('YenZoe',['YenZoe']),('DowCla',['DowCla']),('Jack',['Jack']),('Artu',['Artu']),('UBS 3 (Emily+Yen+Dow)',base),('UBS 3 + Jack',base+['Jack']),('UBS 3 + Artu',base+['Artu']),('UBS 3 + Jack + Artu',base+['Jack','Artu'])):
    res[lab]=analisi(n,lab)
loss,ud=analisi(base+['Jack','Artu'],'5 gambe (dettaglio)',ret=True)
print('--- 8 giorni peggiori delle 5 gambe (flottante)')
for i in np.argsort(loss)[:8]:
    fa=sum(LEG[n][0][inv==i].min() for n in LEG); print(str(ud[i])[:10],'%.2f%%'%loss[i],{n:round(100*LEG[n][0][inv==i].min()/CAP,2) for n in LEG})
pd.DataFrame({'giorno':[str(x)[:10] for x in ud],'perdita_pct':loss}).to_csv(OUT+'_5gambe.csv',index=False)
