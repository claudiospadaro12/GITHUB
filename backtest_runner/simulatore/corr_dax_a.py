#!/usr/bin/env python3
"""Correlazione dei profitti realizzati di DAX_a (R121, versione per stagione, DAXD14_T+DAXD_T) con le gambe della flotta.
Fonte flotta: FLOTTA_CORRELAZIONI_E_CURVE_DATI_2026-12-23.zip (curve cumulative per gamba, A 2020-26 con 14 gambe, B 2025-26 con 6 gambe).
Uso: python3 -I corr_dax_a.py <repo_root>"""
import sys,io,zipfile,numpy as np,pandas as pd
R=sys.argv[1]
t=pd.read_csv(R+'/report/UBS_NOTTE/TRADES_R121_2026-12-27.csv',sep=';'); t=t[t.set=='a'].copy()
t['d']=pd.to_datetime(t.exit.str[:10]); dax=t.groupby('d').net.sum()
z=zipfile.ZipFile(R+'/report/FLOTTA_CORRELAZIONI_E_CURVE_DATI_2026-12-23.zip')
def curva(n):
    c=pd.read_csv(io.BytesIO(z.read(n)),sep=';',encoding='utf-8-sig'); c['data']=pd.to_datetime(c['data'],format='%Y.%m.%d'); c=c.set_index('data').drop(columns='portafoglio_cumulato')
    return c.diff().fillna(c.iloc[0])
def fisher(r,n):
    if n<=3: return (np.nan,np.nan)
    zz=np.arctanh(np.clip(r,-.999,.999)); se=1/np.sqrt(n-3); return float(np.tanh(zz-1.645*se)),float(np.tanh(zz+1.645*se))
out=[]
for win,fn,da,a in (('A 2020-26 (curva fino al 31/10/2026; DAX_a fino al 2025)','A_2020_26_curva.csv','2020-01-01','2025-12-31'),('B 2025','B_2025_26_curva.csv','2025-01-01','2025-12-31')):
    c=curva(fn); c=c.loc[da:a]
    idx=pd.date_range(da,a,freq='D')
    df=c.reindex(idx).fillna(0.0); df['DAX_a']=dax.reindex(idx).fillna(0.0)
    for per,rule in (('giornaliera',None),('settimanale','W-SUN'),('mensile','MS')):
        x=df if rule is None else df.resample(rule).sum()
        if rule is None: x=x[x.index.dayofweek<5]
        for g in c.columns:
            r=x['DAX_a'].corr(x[g]); n=len(x); lo,hi=fisher(r,n) if r==r else (np.nan,np.nan)
            out.append((win.split(' ')[0]+' '+win.split(' ')[1],per,g,n,round(r,3) if r==r else np.nan,round(lo,3),round(hi,3)))
        s=x[[g for g in c.columns]].sum(axis=1); r=x['DAX_a'].corr(s); lo,hi=fisher(r,len(x))
        out.append((win.split(' ')[0]+' '+win.split(' ')[1],per,'SOMMA gambe',len(x),round(r,3),round(lo,3),round(hi,3)))
res=pd.DataFrame(out,columns=['finestra','per','gamba','n','rho','ic90_lo','ic90_hi'])
res.to_csv(R+'/report/CORR_DAX_A_DATI_2026-12-27.csv',sep=';',index=False)
pd.set_option('display.width',200); pd.set_option('display.max_rows',500)
for f in res.finestra.unique():
    print('==',f)
    p=res[res.finestra==f].pivot(index='gamba',columns='per',values='rho')[['giornaliera','settimanale','mensile']]
    print(p.round(2))
    print('n',res[res.finestra==f].groupby('per').n.first().to_dict())
    r=res[(res.finestra==f)&(res.gamba!='SOMMA gambe')]
    print('max |rho| mensile/sett:',r[r.per=='mensile'].rho.abs().max(),r[r.per=='settimanale'].rho.abs().max(),'  >=0.5:',int((r[r.per!='giornaliera'].rho.abs()>=0.5).sum()))
