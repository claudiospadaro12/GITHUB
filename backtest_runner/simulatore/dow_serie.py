#!/usr/bin/env python3
"""Serie giornaliere del Dow nostro (set R29 PROP/MEDIO/ALTO con venerdi 20:30 + hard SL 60000, 1 minuto, US30F_T 2020-26) per i simulatori challenge: {('safe','DowNostro',prof): {giorno FTMO: (emin, fend, realizzato, aperto)}}.
Flottante intragiornaliero con barre M1 di US30.cash FTMO (minimo/massimo di barra x lotti x fattore di conversione per operazione). Orari: report BCM (US30F_T) + 1 h (ora solare USA) / + 2 h (legale USA) = server FTMO.
Uso: python3 dow_serie.py <cartella R29 estratta>/ <out.pkl>"""
import sys,glob,pickle,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import validator as V
B,OUT=sys.argv[1:3]
M=pd.concat([pd.read_csv(f,sep=';') for f in sorted(glob.glob('/tmp/claude-0/us30/ABTG_M1_US30.cash_202*.csv'))]); M['t']=pd.to_datetime(M.time,format='%Y.%m.%d %H:%M'); M=M.set_index('t').sort_index(); M=M[~M.index.duplicated()]
idx=M.index; L=M['low'].values; H=M['high'].values; C=M['close'].values
day_id=idx.normalize(); udays,inv=np.unique(day_id.values,return_inverse=True)
def usdst(d):
    y=d.year; m2=pd.Timestamp(y,3,8); m2+=pd.Timedelta(days=(6-m2.weekday())%7); n1=pd.Timestamp(y,11,1); n1+=pd.Timedelta(days=(6-n1.weekday())%7); return m2<=d.normalize()<n1
off=lambda d:2 if usdst(d) else 1
out={}
for prof in ('PROP','MEDIO','ALTO'):
    h=glob.glob(B+f'UBSR29_{prof}F60_M1_80000_2020/**/*.htm',recursive=True); t=V.trades(h[0]).reset_index(drop=True)
    sgn=np.where(t.lato=='long',1,-1); fx=(t.px_out-t.px_in)*sgn*t.vol; rr=(t.lordo/fx).replace([np.inf,-np.inf],np.nan); mk=rr.median()
    KF={i:(float(r) if (r==r and abs(f)>200) else float(mk)) for i,r,f in zip(t.index,rr,fx)}
    fmin=np.zeros(len(idx)); fcl=np.zeros(len(idx)); real=np.zeros(len(idx)); openm=np.zeros(len(idx),bool); n=0
    for x in t.itertuples():
        sg=1 if x.lato=='long' else -1; fa=x.apre+pd.Timedelta(hours=off(x.apre)); fc=x.chiude+pd.Timedelta(hours=off(x.chiude))
        e=idx.searchsorted(fa.floor('min')); j=idx.searchsorted(fc.floor('min'))
        if e>=len(idx): continue
        j=min(j,len(idx)-1); n+=1; k=KF[x.Index]
        if j>e:
            ex_=(L[e:j] if sg>0 else H[e:j]); fmin[e:j]+=k*(ex_-x.px_in)*sg*x.vol; fcl[e:j]+=k*(C[e:j]-x.px_in)*sg*x.vol; openm[e:j]=True
        real[j]+=float(x.netto)
    cr=pd.Series(real).groupby(inv).cumsum().values; E=cr+fmin
    D=pd.DataFrame({'E':E,'fc':fcl,'real':real,'op':openm,'g':inv}); g=D.groupby('g'); emin=g.E.min().values; fend=g.fc.last().values; rl=g.real.sum().values; op=g.op.last().values
    dd={}
    for i,u in enumerate(udays):
        if abs(rl[i])>0 or abs(fend[i])>1e-9 or emin[i]<-1e-9: dd[np.datetime64(u,'D')]=(float(min(emin[i],0.0) if rl[i]==0 else emin[i]),float(fend[i]) if op[i] else 0.0,float(rl[i]),bool(op[i]))
    out[('safe','DowNostro',prof)]=dd
    print(prof,'op',n,'net %.0f'%sum(v[2] for v in dd.values()),'peggior emin %.0f (%.2f%%)'%(min(v[0] for v in dd.values()),min(v[0] for v in dd.values())/800),'giorni',len(dd),'k medio %.3f'%np.mean(list(KF.values())),flush=True)
pickle.dump(out,open(OUT,'wb'))
