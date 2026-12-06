#!/usr/bin/env python3
"""Serie giornaliere di YenZoe (set R27 PROP/MEDIO/ALTO con venerdi 20:30, 1 minuto, finestra 2020-26) per i simulatori challenge: {('safe','YenZoe',prof): {giorno FTMO: (emin, fend, realizzato, aperto)}}.
Equity intragiornaliera APPROSSIMATA con barre H1 USDJPY BCM (non M1): minimo/massimo di barra x 100000*lotti/prezzo. Giorni = giorni del server FTMO (BCM + 1 h solare USA / + 2 h legale).
Uso: python3 yenzoe_serie.py <cartella R27 estratta>/ <out.pkl>"""
import sys,glob,pickle,numpy as np,pandas as pd
sys.path.insert(0,'/home/user/GITHUB/ea_factory'); import validator as V
B,OUT=sys.argv[1:3]; W=sys.argv[3] if len(sys.argv)>3 else 'W2'
d=pd.read_csv('/tmp/claude-0/fxh1/ABTG_H1_USDJPY.csv',sep=';'); d['t']=pd.to_datetime(d.date,format='%Y.%m.%d %H:%M'); d=d.set_index('t').sort_index()
def off(ts):  # FTMO - BCM: 1 h con ora solare USA, 2 h legale USA (approssimazione: ora legale USA per Roma +-)
    return int(pd.Timestamp(ts.normalize()+pd.Timedelta(hours=12)).tz_localize('Europe/Rome').utcoffset().total_seconds()//3600)
d.index=d.index+pd.to_timedelta([off(x) for x in d.index],unit='h')
d=d[~d.index.duplicated()]; idx=d.index; L=d['low'].values; H=d['high'].values; C=d['close'].values
day_id=idx.normalize(); udays,inv=np.unique(day_id.values,return_inverse=True)
out={}
for prof in ('PROP','MEDIO','ALTO'):
    h=glob.glob(B+f'UBSR27_{prof}F'+W+'_M1_80000_*/**/*.htm',recursive=True); t=V.trades(h[0])
    sgn=np.where(t.lato=='long',1,-1); fx=(t.px_out-t.px_in)*sgn*t.vol*100000.0/t.px_out; rr=(t.lordo/fx).replace([np.inf,-np.inf],np.nan); mk=rr.median()
    KF={i:(float(r) if (r==r and abs(f)>200) else float(mk)) for i,r,f in zip(t.index,rr,fx)}  # fattore di conversione JPY->valuta del conto, per operazione
    fmin=np.zeros(len(idx)); fcl=np.zeros(len(idx)); real=np.zeros(len(idx)); openm=np.zeros(len(idx),bool); n=0
    for x in t.itertuples():
        sg=1 if x.lato=='long' else -1; fa=x.apre+pd.Timedelta(hours=off(x.apre)); fc=x.chiude+pd.Timedelta(hours=off(x.chiude))
        e=idx.searchsorted(fa.floor('h')); j=idx.searchsorted(fc.floor('h'))
        if e>=len(idx): continue
        j=min(j,len(idx)-1); n+=1
        if j>e:
            ex_=(L[e:j] if sg>0 else H[e:j]); k=KF.get(x.Index,1.0); fmin[e:j]+=k*(ex_-x.px_in)*sg*x.vol*100000.0/C[e:j]; fcl[e:j]+=k*(C[e:j]-x.px_in)*sg*x.vol*100000.0/C[e:j]; openm[e:j]=True
        real[j]+=float(x.netto)
    cr=pd.Series(real).groupby(inv).cumsum().values; E=cr+fmin
    D=pd.DataFrame({'E':E,'fc':fcl,'real':real,'op':openm,'g':inv}); g=D.groupby('g'); emin=g.E.min().values; fend=g.fc.last().values; rl=g.real.sum().values; op=g.op.last().values
    # il flottante a fine barra dell'ultima ora del giorno vale solo se la posizione e ancora aperta
    dd={}
    for i,u in enumerate(udays):
        if abs(rl[i])>0 or abs(fend[i])>1e-9 or emin[i]<-1e-9: dd[np.datetime64(u,'D')]=(float(min(emin[i],0.0) if rl[i]==0 else emin[i]),float(fend[i]) if op[i] else 0.0,float(rl[i]),bool(op[i]))
    out[('safe','YenZoe',prof)]=dd
    print(prof,'op',n,'net %.0f'%sum(v[2] for v in dd.values()),'peggior emin %.0f'%min(v[0] for v in dd.values()),'giorni',len(dd),flush=True)
pickle.dump(out,open(OUT,'wb'))
