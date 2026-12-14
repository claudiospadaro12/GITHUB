#!/usr/bin/env python3
"""Correlazione di LoryXau (G50561, set nostro MEDIO con venerdi) e, per confronto, EmilyXau (longterm_O) con la flotta e fra le gambe.
Serie ZoeNikkey: operazioni vere del tester BCM R58 (B = 1 minuto 2020-01..2026-11, T = tick 2025-01..2026-11), euro realizzati al giorno di chiusura.
Flotta: stessi dati di corr_3nuovi.py (R realizzato per Zoe/Artu/ClauBigben/Goldichi, euro per le gambe UBS MEDIO safe). Uso: corr_loryxau.py <cartella r58> <out_csv>"""
import sys,os,re,glob
exec(open('/tmp/ch_head.py').read())
import numpy as np,pandas as pd
def num(x): return float(x.replace(' ','').replace('\xa0',''))
def deals(h):
    b=open(h,'rb').read(); t=b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8','replace')
    rows=[re.findall(r'<td[^>]*>([^<]*)</td>',r) for r in re.findall(r'<tr[^>]*>(?:<td[^>]*>[^<]*</td>)+</tr>',t)]
    dd=[r for r in rows if len(r)>=12 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',r[0]) and r[3] in('buy','sell')]
    out={}; ap={'buy':0,'sell':0}
    for r in dd:
        ts=pd.Timestamp(r[0].replace('.','-',2)).normalize()
        if r[4]=='in': ap[r[3]]+=1
        else:
            lato='sell' if r[3]=='buy' else 'buy'
            if ap[lato]: ap[lato]-=1; out[ts]=out.get(ts,0.0)+num(r[10])+num(r[8])+num(r[9])
    return pd.Series(out).sort_index()
B=sys.argv[1]; S={}
for nm,job in (('LoryXau_B','S1MB_M1'),('LoryXau_T','S1MT_M4'),('EmilyXau_B','S2MB_M1'),('EmilyXau_T','S2MT_M4')):
    g=glob.glob(B+'/UBSR58_%s_*/*/report/*.htm'%job); S[nm]=deals(g[0])
z={}
for t in chain(pd.Timestamp('2014-12-01')):
    dd=pd.Timestamp(t['texit']).normalize(); z[dd]=z.get(dd,0.0)+t['freal']/t['risk']
S['Zoe']=pd.Series(z).sort_index(); S['Artu']=pd.Series({pd.Timestamp(k):v[0] for k,v in A.items()}).sort_index()
g={}
for dy,l in GD.items():
    for (k,fm,fe,R,ex) in l:
        if ex: g[pd.Timestamp(dy)]=g.get(pd.Timestamp(dy),0.0)+R
S['ClauBigben']=pd.Series(g).sort_index()
i_={}
for dy,l in ID.items():
    for (k,fm,fe,R,ex) in l:
        if ex: i_[pd.Timestamp(dy)]=i_.get(pd.Timestamp(dy),0.0)+R
S['GoldichiClau']=pd.Series(i_).sort_index()
keys=sorted({k[1] for k in SER if k[0]=='safe' and k[2]=='MEDIO'})
for nm in keys:
    d={pd.Timestamp(dy):v[2] for dy,v in SER[('safe',nm,'MEDIO')].items() if v[2]!=0}
    if d: S[nm]=pd.Series(d).sort_index()
try:
    O=pd.read_pickle('/tmp/claude-0/r37_altri4_series.pkl')
    for k,dd in O.items():
        if k[0]=='safe' and k[2]=='MEDIO': S[k[1]]=pd.Series({pd.Timestamp(d):v[2] for d,v in dd.items() if v[2]!=0}).sort_index()
except Exception as e: print('altri4',e)
D=pd.DataFrame(S).fillna(0.0); print({c:int((D[c]!=0).sum()) for c in D}); 
rows=[]
W={'_B':('2020-01-01','2026-07-31'),'_T':('2025-01-01','2026-07-31')}
for zn in ('LoryXau_B','LoryXau_T','EmilyXau_B','EmilyXau_T'):
    st,en=W[zn[-2:]]
    for b in [c for c in D if not c.startswith(('LoryXau','EmilyXau'))]+([ 'EmilyXau_B' if zn=='LoryXau_B' else 'EmilyXau_T'] if zn.startswith('Lory') else []):
        if (D.loc[st:en,b]!=0).sum()<3: continue
        for per,lab in (('MS','mensile'),('W','settimanale')):
            r=D.loc[st:en,[zn,b]].resample(per).sum(); n=len(r)
            if r[zn].std()==0 or r[b].std()==0 or n<8: continue
            c=r[zn].corr(r[b]); zz=np.arctanh(np.clip(c,-.999,.999)); se=1/np.sqrt(max(n-3,1))
            rows.append(dict(lory=zn,b=b,per=lab,n=n,rho=round(c,3),lo=round(np.tanh(zz-1.96*se),2),hi=round(np.tanh(zz+1.96*se),2),att_b=int((D.loc[st:en,b]!=0).sum())))
R=pd.DataFrame(rows); R.to_csv(sys.argv[2],index=False)
pd.set_option('display.width',200); pd.set_option('display.max_rows',200)
for zn in ('LoryXau_B','LoryXau_T','EmilyXau_B','EmilyXau_T'):
    print('\n==',zn); t=R[R.lory==zn].pivot(index='b',columns='per',values='rho'); n=R[(R.lory==zn)&(R.per=='mensile')].set_index('b')[['n','lo','hi']]; print(t.join(n).sort_values('mensile'))
