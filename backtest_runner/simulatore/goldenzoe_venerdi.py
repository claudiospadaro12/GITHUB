#!/usr/bin/env python3
"""GoldenZoe H4 oro long con chiusura il venerdi (criteri: report/GOLDENZOE_VENERDI_CRITERI_2026-11-30.md). Uso: python3 goldenzoe_venerdi.py <ABTG_H1_XAUUSD.csv> <out.md>"""
import sys, numpy as np, pandas as pd
SW=0.055; COST=0.35
d=pd.read_csv(sys.argv[1],sep=';'); d['t']=pd.to_datetime(d['date'],format='%Y.%m.%d %H:%M'); d=d.set_index('t').sort_index()[['open','high','low','close']]
r=d.resample('4h',origin='start_day').agg({'open':'first','high':'max','low':'min','close':'last'}).dropna()
O,H,L,C=[r[k].values for k in ('open','high','low','close')]; T=r.index; n=len(C)
pc=r.close.shift(1); tr=pd.concat([r.high-r.low,(r.high-pc).abs(),(r.low-pc).abs()],axis=1).max(axis=1); atr=tr.ewm(alpha=1/14,adjust=False).mean().values
hh=pd.Series(H).rolling(55).max().shift(1).values
sig=(C>hh)&~np.isnan(atr)
def run(mode,cm=1.0):
    rows=[]; pos=0; blocked=False
    for i in range(120,n-1):
        if mode==2 and blocked and not sig[i]: blocked=False
        if pos==0:
            if not sig[i] or (mode==2 and blocked): continue
            ent=O[i+1]; risk=3*atr[i]; pos=1; stop=ent-risk; ext=ent; st=i+1; wk=0
        if pos==1 and i>=st:
            if T[i].weekday()==0 and i>st and T[i-1].weekday()==4: pass
            fri=(T[i].weekday()==4 and T[i].hour==20)
            if mode>0 and fri:
                px=O[i]; days=(T[i]-T[st]).total_seconds()/86400
                rows.append((T[st],T[i],(px-ent)/risk,cm*(COST+SW/360*days*ent)/risk,wk)); pos=0; blocked=True; continue
            if L[i]<=stop:
                px=min(O[i],stop); days=(T[i]-T[st]).total_seconds()/86400
                rows.append((T[st],T[i],(px-ent)/risk,cm*(COST+SW/360*days*ent)/risk,wk)); pos=0; continue
            if T[i].weekday()==4 and T[i].hour==20: wk=1
            ext=max(ext,H[i]); stop=max(stop,ext-3*atr[i])
    x=pd.DataFrame(rows,columns=['a','b','g','c','wk']); x['net']=x.g-x.c; return x
def stat(x,y0,y1):
    s=x[(x.a.dt.year>=y0)&(x.a.dt.year<=y1)]
    if len(s)==0: return None
    nt=s.net.values; pf=nt[nt>0].sum()/max(-nt[nt<0].sum(),1e-9); cum=np.cumsum(nt); dd=(np.maximum.accumulate(cum)-cum).max()
    yrs=y1-y0+1; return len(s),pf,nt.sum()/yrs,dd
out=['# GoldenZoe con chiusura il venerdi: risultati (30/11/2026)','','Criteri: `GOLDENZOE_VENERDI_CRITERI_2026-11-30.md`. R = multipli del rischio iniziale (stop 3 ATR). DD chiuso in R; a 0,5% di rischio 1 R = 0,5% del conto.','',
'| Variante | Periodo | Operazioni | PF | R/anno | DD chiuso (R) | DD % a 0,5% |','|---|---|---|---|---|---|---|']
res={}
for mode,nm in [(0,'V0 base (weekend tenuto)'),(1,'V1 chiude ven 20:00, rientro col segnale'),(2,'V2 chiude ven 20:00, rientro solo su nuovo breakout')]:
    for cm,tag in [(1.0,''),(2.0,' costi x2')]:
        x=run(mode,cm)
        for lab,(a,b) in [('IS 2004-14',(2004,2014)),('OOS 2015-22',(2015,2022)),('2023-26',(2023,2026)),('2004-26',(2004,2026))]:
            s=stat(x,a,b); res[(mode,cm,lab)]=s
            if s: out.append(f'| {nm}{tag} | {lab} | {s[0]} | {s[1]:.2f} | {s[2]:.2f} | {s[3]:.1f} | {s[3]*0.5:.1f}% |')
x0=run(0); out+=['',f'In V0 {int(x0.wk.sum())} operazioni su {len(x0)} attraversano almeno un venerdi 20:00 ({x0.wk.mean()*100:.0f}%).','']
out.append('## Verdetto sul criterio (R annuo >= 70% base e DD <= 1,3x base, in IS e OOS, costi normali)')
for mode,nm in [(1,'V1'),(2,'V2')]:
    ok=True; det=[]
    for lab in ('IS 2004-14','OOS 2015-22'):
        b=res[(0,1.0,lab)]; v=res[(mode,1.0,lab)]
        r=v[2]/b[2]; dd=v[3]/b[3]; det.append(f'{lab}: R/anno {r*100:.0f}% della base, DD {dd:.2f}x'); ok&=(r>=0.7 and dd<=1.3)
    out.append(f'- {nm}: '+'; '.join(det)+f' -> **{"TOLLERABILE" if ok else "NON tollerabile"}**')
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out)); print('\n'.join(out))
