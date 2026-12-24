# Correlazione dei profitti realizzati di B27 e V3h (R100) con la flotta. Uso: python3 -I corr_b27_v3h.py <cartella_report_en> <TRADES_R100.csv> <out_prefix>
import re,sys,glob,os,math,datetime as dt
from collections import defaultdict
import pandas as pd
SRC,TR,OUT=sys.argv[1:4]
def leggi(n):
    t=open(os.path.join(SRC,n+".htm"),encoding="utf-16",errors="replace").read()
    day=defaultdict(float); nome=None
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>",t,re.S):
        c=[re.sub(r"<[^>]+>","",x).strip().replace("&nbsp;"," ") for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>",r,re.S)]
        if len(c)>=13 and re.match(r"\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d",c[0]) and c[4] in("in","out"):
            f=lambda s: float(s.replace(" ","").replace("\xa0","") or 0)
            day[c[0][:10].replace('.','-')]+=f(c[8])+f(c[9])+f(c[10])
            if c[4]=="in" and not nome: nome=re.sub(r"\s*(PROP|MEDIO|ALTO).*","",c[12]).strip() or n
    return nome or n,pd.Series(day)
T=pd.read_csv(TR,sep=';',parse_dates=['exit'])
T['d']=T['exit'].dt.strftime('%Y-%m-%d')
leg={}
# 1 minuto 2020-26 (usati solo dal 2024-09-26) e tick 2025-26
M1=["R25_T02B_2020","R25_T04B_2020","R25_T06B_2020","R25_T08B_2020","R25_T10B_2020","R25_T12B_2020","R37_S1MB_2020","R37_S2MB_2020","R37_S3MB_2020","R37_S4MB_2020","R37_S5MB_2020","R37_S6MB_2020","R27_MEDIOFW2_2020","R29_MEDIOF60_2020","R33_MEDIOFW_2024","R63_MEDIOFW2_2024"]
TK=["R27_MEDIOFT1_2025","R29_MEDIOF60T_2025","R33_MEDIOFT_2025","R37_S3MT_2025","R70_C0T_2025","R63_MEDIOFT_2025"]
def per(s,k):
    idx=pd.to_datetime(s.index)
    if k=='w': g=idx.to_period('W')
    else: g=idx.to_period('M')
    return s.groupby(g).sum()
def fisher(r,n):
    if n<5 or abs(r)>=1: return (float('nan'),float('nan'))
    z=math.atanh(r); se=1/math.sqrt(n-3); return (math.tanh(z-1.645*se),math.tanh(z+1.645*se))
rows=[]
for mod,lista,lab in (('M',M1,'1 minuto 2024-09..2026-11'),('T',TK,'tick 2025-26')):
    leg={}
    for n in lista:
        nome,s=leggi(n); leg[nome if nome not in leg else nome+"_"+n]=s
    for st in ('B27','V3h'):
        x=T[(T.set==st)&(T['mod']==mod)].groupby('d').net.sum()
        lo=x.index.min(); 
        for nome,s in leg.items():
            s2=s[s.index>=lo]
            for k,kl in (('w','settimanale'),('m','mensile')):
                a=per(x,k); b=per(s2,k); ix=pd.period_range(min(a.index.min(),b.index.min()),max(a.index.max(),b.index.max()),freq='W' if k=='w' else 'M')
                a=a.reindex(ix,fill_value=0); b=b.reindex(ix,fill_value=0)
                r=a.corr(b); n=len(ix); lo90,hi90=fisher(r,n)
                rows.append(dict(set=st,mod=mod,finestra=lab,gamba=nome,freq=kl,n=n,rho=r,ic90_lo=lo90,ic90_hi=hi90))
R=pd.DataFrame(rows); R.to_csv(OUT+'.csv',sep=';',index=False)
pd.set_option('display.width',200)
for (st,mod,fr),g in R.groupby(['set','mod','freq']):
    g=g.sort_values('rho'); print(st,mod,fr,'n=',int(g.n.iloc[0]),'max %.2f (%s)'%(g.rho.max(),g.loc[g.rho.idxmax(),'gamba']),'min %.2f (%s)'%(g.rho.min(),g.loc[g.rho.idxmin(),'gamba']),'media %.2f'%g.rho.mean(),'|rho|>=0.5:',int((g.rho.abs()>=.5).sum()))
