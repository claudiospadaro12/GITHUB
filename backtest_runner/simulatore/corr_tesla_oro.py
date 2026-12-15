#!/usr/bin/env python3
"""Correlazione dei 3 EA Tesla (KiraTsla, ArtuTsla, JackTsla; R68 MEDIO, S/I per stagione di ingresso) con le gambe ORO e gli EA nostri.
Profitti realizzati (netto con commissioni e swap, EUR) al giorno di chiusura, aggregati mensili e settimanali, IC di Fisher.
Gambe: R25 (Cla/Max/Tommy/Lory/Niky/Emily MEDIO_F B), R27 (YenZoe MEDIO_F W2), R37 (S1-S6 MEDIO B), e gli zip di test degli EA nostri
(GoldenArtu v1.03 tick, GoldichiClau v3.10 1 minuto lungo + tick, ClauBigben tick/HO, GoldenZoe orig. HO). Uso:
python3 -I backtest_runner/simulatore/corr_tesla_oro.py <dir_r68/> <dir_zip_corr/> <out_csv>"""
import sys,re,glob,datetime as D,collections
import numpy as np,pandas as pd
r68,cz,out=sys.argv[1:4]
def num(x):
    x=x.replace(' ','').replace('\xa0','').replace('%','')
    try: return float(x)
    except: return float('nan')
P=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def trades(htm):
    t=open(htm,'rb').read().decode('utf-16','replace'); i=t.find('<b>Affare</b>'); sec=t[i:] if i>=0 else t
    ins=collections.deque(); tl=[]
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>',sec,re.S):
        c=[x.strip() for x in re.findall(r'<td[^>]*>(.*?)</td>',m.group(1),re.S)]
        if len(c)<13 or not re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',c[0]) or c[3] not in('buy','sell'): continue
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
for k,nm in (('KIR','KiraTsla'),('ART','ArtuTsla'),('JAC','JackTsla')):
    tl=[]
    for w in 'AB':
        for v in 'SI':
            for x in one(r68+'UBSR68_%sM%s%s_M1_80000_*/*/report/*.htm'%(k,w,v)):
                if (v=='S')==dst(x[0].date()): tl.append(x)
    S['T_'+nm]=daily(sorted(tl))
G={}
for j,nm in (('T02B','GoldenCla'),('T04B','GoldenMax'),('T06B','GoldenTommy'),('T08B','GoldenLory'),('T10B','GoldenNiky'),('T12B','GoldenEmily')):
    G[nm]=daily(one(cz+'UBSR25/UBSR25_%s_M1_80000_2020/*/report/*.htm'%j))
G['YenZoe']=daily(one(cz+'UBSR27/UBSR27_MEDIOFW2_M1_80000_2020/*/report/*.htm'))
for j,nm in (('S1MB','ArtuGolden'),('S2MB','ZoeGoldie'),('S3MB','StefyGold'),('S4MB','GoldHarbor'),('S5MB','MaxGold'),('S6MB','ClauOro')):
    G[nm]=daily(one(cz+'UBSR37/UBSR37_%s_M1_80000_2020/*/report/*.htm'%j))
N={}
N['GoldenArtu(tick24-26)']=daily(trades(glob.glob(cz+'EA_GOLDENARTU_*/GOLDENARTU_TICK_*.htm')[0]))
ich=daily(trades(glob.glob(cz+'EA_ICHIMOKUVEN_*/ICHIMOKUVEN_M1LUNGO_*.htm')[0]))
ict=daily(trades(glob.glob(cz+'EA_ICHIMOKUVEN_*/ICHIMOKUVEN_TICK_*.htm')[0]))
cut=ict.index.min()
N['GoldichiClau(2021-26)']=pd.concat([ich[ich.index<cut],ict]).sort_index()
N['ClauBigben(tick24-26)']=daily(trades(glob.glob(cz+'EA_EAF_RUN_m6*/M6G_TICK_*.htm')[0]))
N['ClauBigben(1m HO)']=daily(trades(glob.glob(cz+'EA_EAF_RUN_m6*/M6G_M1_HO.htm')[0]))
N['GoldenZoe(orig HO)']=daily(trades(glob.glob(cz+'EA_EAF_RUN_pilota1_*/P1_ORIG_HO.htm')[0]))
ALL={**S,**G,**N}
cov={k:(v[v!=0].index.min(),v[v!=0].index.max(),int((v!=0).sum())) for k,v in ALL.items()}
for k,v in cov.items(): print(k.ljust(26),str(v[0].date()),str(v[1].date()),v[2])
D_=pd.DataFrame(ALL).fillna(0.0)
tes=[c for c in D_ if c.startswith('T_')]; leg=[c for c in D_ if not c.startswith('T_')]
rows=[]
for tn in tes:
    for fl in leg:
        a0=max(cov[tn][0],cov[fl][0]); a1=min(cov[tn][1],cov[fl][1])
        a0=a0.replace(day=1); a1=min(a1,pd.Timestamp('2026-10-31'))
        for per,lab in (('MS','mensile'),('W','settimanale')):
            r=D_.loc[a0:a1,[tn,fl]].resample(per).sum(); n=len(r)
            if n<10 or r[tn].std()==0 or r[fl].std()==0: continue
            c=r[tn].corr(r[fl]); z=np.arctanh(np.clip(c,-.999,.999)); se=1/np.sqrt(max(n-3,1))
            rows.append(dict(tesla=tn[2:],gamba=fl,per=lab,n=n,da=str(a0.date()),a=str(a1.date()),rho=round(c,3),lo=round(np.tanh(z-1.96*se),2),hi=round(np.tanh(z+1.96*se),2)))
R=pd.DataFrame(rows); R.to_csv(out,index=False)
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
for per in ('mensile','settimanale'):
    print('\n==',per); pv=R[R.per==per].pivot(index='gamba',columns='tesla',values='rho'); nn=R[R.per==per].groupby('gamba').n.first(); pv['n']=nn; print(pv)
m=R[R.per=='mensile']; print('\nmax mensile',m.rho.max(),m.loc[m.rho.idxmax(),['tesla','gamba']].tolist(),' min',m.rho.min())
w=R[R.per=='settimanale']; print('max settimanale',w.rho.max(),w.loc[w.rho.idxmax(),['tesla','gamba']].tolist())
print('oltre 0,5 mensile:',m[m.rho>0.5][['tesla','gamba','rho','n','lo','hi']].to_string())
# paniere oro (somma delle 12 gambe R25/R27/R37 e delle 6 R37+R25 oro) vs Tesla
oro=[c for c in G if c!='YenZoe']; D_['PANIERE_ORO']=D_[oro].sum(axis=1)
for tn in tes:
    for per,lab in (('MS','mensile'),('W','settimanale')):
        r=D_.loc['2021-01-01':'2026-10-31',[tn,'PANIERE_ORO']].resample(per).sum(); print('paniere oro (%d gambe) vs %s %s n=%d rho=%.3f'%(len(oro),tn[2:],lab,len(r),r[tn].corr(r['PANIERE_ORO'])))
