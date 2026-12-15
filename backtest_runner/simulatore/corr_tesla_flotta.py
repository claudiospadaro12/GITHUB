#!/usr/bin/env python3
"""Correlazione dei 5 set Tesla promossi in R66 (BK_TSLA C/D, TSV07, TSV09, SR_H4; chiusura giornaliera, selezione S/I per stagione di ingresso)
con le gambe della flotta di cui ci sono le operazioni vere del tester: DowCla (R29 MEDIO_F60), NasLory (R33 MEDIO FW), ScalpTommy (R63 MEDIO F: W1+W2).
Profitti realizzati (netto con commissioni e swap) al giorno di chiusura, aggregati mensili e settimanali.
Uso (dalla radice del repo): python3 -I backtest_runner/simulatore/corr_tesla_flotta.py <dir_r66/> <dir_r29/> <dir_r33/> <dir_r63/> <out_csv>"""
import sys,re,glob,datetime as D,collections
import numpy as np,pandas as pd
r66,r29,r33,r63,out=sys.argv[1:6]
def num(x):
    x=x.replace(' ','').replace('\xa0','').replace('%','')
    try: return float(x)
    except: return float('nan')
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def trades(htm,sym=None):
    t=open(htm,'rb').read().decode('utf-16','replace'); sec=t[t.find('<b>Affare</b>'):]
    ins=collections.deque(); tl=[]
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>',sec,re.S):
        c=[x.strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',m.group(1),re.S)]
        if len(c)<13 or not re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',c[0]) or c[3] not in('buy','sell'): continue
        if sym and c[2]!=sym: continue
        ts,deal,s,ty,io,vol,price,order,com,swp,pr,bal,cm=c[:13]
        if io=='in': ins.append((P(ts),ty))
        else:
            opp='buy' if ty=='sell' else 'sell'
            for j,x in enumerate(ins):
                if x[1]==opp: a=x; del ins[j]; break
            else: continue
            tl.append((a[0],P(ts),num(com)+num(swp)+num(pr)))
    return tl
def one(pat):
    g=glob.glob(pat); assert len(g)==1,(pat,g); return trades(g[0])
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
def daily(tl):
    s=collections.defaultdict(float)
    for o,c,n in tl: s[pd.Timestamp(c.date())]+=n
    return pd.Series(s).sort_index()
S={}
sets=[('BKC','BK_TSLA_C'),('BKD','BK_TSLA_D'),('V07','TSV07'),('V09','TSV09'),('SH4','SR_H4')]
for k,nm in sets:
    tl=[]
    for w in 'AB':
        for v in 'SI':
            for x in one(r66+'UBSR66_%s%s%s_M1_100000_*/*/report/*.htm'%(k,w,v)):
                if (v=='S')==dst(x[0].date()): tl.append(x)
    S['T_'+nm]=daily(sorted(tl))
S['DowCla']=daily(one(r29+'UBSR29_MEDIOF60_M1_80000_2020/*/report/*.htm'))
S['NasLory']=daily(one(r33+'UBSR33_MEDIOFW_M1_80000_2024/*/report/*.htm'))
S['ScalpTommy']=daily(one(r63+'UBSR63_MEDIOFW1_M1_80000_2020/*/report/*.htm')+one(r63+'UBSR63_MEDIOFW2_M1_80000_2024/*/report/*.htm'))
D_=pd.DataFrame(S).fillna(0.0); print({c:(int((D_[c]!=0).sum()),str(D_[c][D_[c]!=0].index.min().date()),str(D_[c][D_[c]!=0].index.max().date())) for c in D_})
W={'DowCla':('2021-01-01','2026-11-30'),'ScalpTommy':('2021-01-01','2026-11-30'),'NasLory':('2024-01-01','2026-08-31')}
rows=[]
for tn in [c for c in D_ if c.startswith('T_')]:
    for fl,(st,en) in W.items():
        for per,lab in (('MS','mensile'),('W','settimanale')):
            r=D_.loc[st:en,[tn,fl]].resample(per).sum(); n=len(r)
            if r[tn].std()==0 or r[fl].std()==0: continue
            c=r[tn].corr(r[fl]); z=np.arctanh(np.clip(c,-.999,.999)); se=1/np.sqrt(max(n-3,1))
            rows.append(dict(tesla=tn,flotta=fl,per=lab,n=n,rho=round(c,3),lo=round(np.tanh(z-1.96*se),2),hi=round(np.tanh(z+1.96*se),2)))
R=pd.DataFrame(rows); R.to_csv(out,index=False)
pd.set_option('display.width',200)
for per in ('mensile','settimanale'):
    print('\n==',per); print(R[R.per==per].pivot(index='tesla',columns='flotta',values='rho'))
    print(R[R.per==per].pivot(index='tesla',columns='flotta',values='n').iloc[0].to_dict())
print('\nmax |rho| mensile:',R[R.per=='mensile'].rho.abs().max(),' settimanale:',R[R.per=='settimanale'].rho.abs().max())
print('\nIC mensile:'); print(R[R.per=='mensile'].assign(ic=lambda d:d.lo.astype(str)+'/'+d.hi.astype(str)).pivot(index='tesla',columns='flotta',values='ic'))
