#!/usr/bin/env python3
"""Correlazione dei profitti realizzati (mensile e settimanale) di NasLory, StefyGold, ClauOro (MEDIO) con la flotta riga 4 e fra loro.
Zoe/Artu/ClauBigben/Goldichi: R realizzato per operazione (simulatori FTMO / tester); gambe UBS: euro realizzati al giorno dalle serie (MEDIO). Uso: corr_3nuovi.py <out_csv>"""
import sys,os
src=open('/tmp/ch_head.py').read() if os.path.exists('/tmp/ch_head.py') else None
exec(src)
import numpy as np,pandas as pd
S={}
def add(nm,d): S[nm]=pd.Series(d).sort_index()
# Zoe (chain), Artu (A: dy->(R,f)), GBPUSD_H/ClauBigben (GD), Goldichi (ID): R realizzato per giorno
z={}
for t in chain(pd.Timestamp('2014-12-01')):
    dd=pd.Timestamp(t['texit']).normalize(); z[dd]=z.get(dd,0.0)+t['freal']/t['risk']
add('Zoe',z)
add('Artu',{pd.Timestamp(k):v[0] for k,v in A.items()})
g={}
for dy,l in GD.items():
    for (k,fm,fe,R,ex) in l:
        if ex: g[pd.Timestamp(dy)]=g.get(pd.Timestamp(dy),0.0)+R
add('ClauBigben',g)
i_={}
for dy,l in ID.items():
    for (k,fm,fe,R,ex) in l:
        if ex: i_[pd.Timestamp(dy)]=i_.get(pd.Timestamp(dy),0.0)+R
add('GoldichiClau',i_)
for nm in ['GoldenEmily','YenZoe','DowNostro','StefyGold','ClauOro','NasLory']:
    d={pd.Timestamp(dy):v[2] for dy,v in SER[('safe',nm,'MEDIO')].items() if v[2]!=0}
    add(nm,d)
D=pd.DataFrame(S).fillna(0.0)
print({c:int((D[c]!=0).sum()) for c in D}, D.index.min(), D.index.max())
def corr(a,b,per,start,end):
    x=D.loc[start:end,[a,b]]
    r=x.resample(per).sum()
    n=len(r)
    if n<8 or r[a].std()==0 or r[b].std()==0: return np.nan,n,np.nan,np.nan
    c=r[a].corr(r[b]); z=np.arctanh(np.clip(c,-.999,.999)); se=1/np.sqrt(max(n-3,1))
    return c,n,np.tanh(z-1.96*se),np.tanh(z+1.96*se)
new=['StefyGold','ClauOro','NasLory']; flot=['Zoe','Artu','ClauBigben','GoldichiClau','GoldenEmily','YenZoe','DowNostro']
rows=[]
for a in new:
    others=flot+[x for x in new if x!=a]
    st,en=('2024-10-01','2026-07-31') if a=='NasLory' else ('2020-01-01','2026-07-31')
    for b in others:
        if 'NasLory' in (a,b): st2,en2='2024-10-01','2026-07-31'
        else: st2,en2=st,en
        for per,lab in (('MS','mensile'),('W','settimanale')):
            c,n,lo,hi=corr(a,b,per,st2,en2); rows.append(dict(a=a,b=b,per=lab,rho=c,n=n,lo=lo,hi=hi,finestra=st2[:7]+'..'+en2[:7]))
R=pd.DataFrame(rows); R.to_csv(sys.argv[1],index=False)
pd.set_option('display.width',200)
for a in new:
    print('\n==',a)
    t=R[R.a==a].pivot(index='b',columns='per',values='rho').round(2); n=R[(R.a==a)&(R.per=='mensile')].set_index('b').n
    t['n_mesi']=n; print(t)
