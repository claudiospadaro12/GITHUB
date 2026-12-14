#!/usr/bin/env python3
"""Correlazione dei 3 Dow di Sander (R60: US30_1H_Scalp_A=S1, US30_1H_Scalp_D=S2, UBS_US30_Daily_H_P006=S3) con DowCla (R29 MEDIO_F60) e NasLory (R33 MEDIO_FW/FT).
Serie = profitti realizzati (valuta del conto) al giorno di chiusura, dai report del tester. Uso: corr_dow_sander.py <dir_c29> <dir_c33> <dir_c60> <out_csv>. Eseguire con python3 -I."""
import sys,os,re,glob
import numpy as np,pandas as pd
def num(x): return float(x.replace(' ','').replace('\xa0','').replace(',',''))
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
    return pd.Series(out,dtype=float).sort_index()
def rep(base,job):
    g=glob.glob('%s/%s_*/ANNO80K_*/report/*.htm'%(base,job)) or glob.glob('%s/%s/ANNO80K_*/report/*.htm'%(base,job))
    g=[x for x in g if not x.endswith('.png')]
    assert len(g)>=1,(base,job); return deals(g[0])
C29,C33,C60,OUT=sys.argv[1:5]
S={}
S['DowCla_M1']=rep(C29,'UBSR29_MEDIOF60_M1_80000_2020'); S['DowCla_T']=rep(C29,'UBSR29_MEDIOF60T_M4_80000_2025')
S['NasLory_M1']=rep(C33,'UBSR33_MEDIOFW_M1_80000_2024'); S['NasLory_T']=rep(C33,'UBSR33_MEDIOFT_M4_80000_2025')
for k,nm in (('S1','Scalp_A'),('S2','Scalp_D'),('S3','Daily_H')):
    S[nm+'_M1']=pd.concat([rep(C60,'UBSR60_%sW1_M1_100000_2020'%k),rep(C60,'UBSR60_%sW2_M1_100000_2024'%k)]).sort_index()
    S[nm+'_T']=rep(C60,'UBSR60_%sT_M4_100000_2025'%k)
D=pd.DataFrame({k:v.groupby(level=0).sum() for k,v in S.items()}).fillna(0.0)
print({k:(len(v),str(v.index.min().date()),str(v.index.max().date())) for k,v in S.items()})
rows=[]
def corr(a,b,st,en,lab):
    for per,pl in (('MS','mensile'),('W','settimanale'),('D','giornaliero')):
        r=D.loc[st:en,[a,b]]
        if per!='D': r=r.resample(per).sum()
        n=len(r)
        if n<8 or r[a].std()==0 or r[b].std()==0: continue
        c=r[a].corr(r[b]); z=np.arctanh(np.clip(c,-.999,.999)); se=1/np.sqrt(max(n-3,1))
        rows.append(dict(finestra=lab,a=a,b=b,per=pl,n=n,rho=round(c,3),lo=round(np.tanh(z-1.96*se),2),hi=round(np.tanh(z+1.96*se),2),att_a=int((D.loc[st:en,a]!=0).sum()),att_b=int((D.loc[st:en,b]!=0).sum())))
SW=('Scalp_A','Scalp_D','Daily_H')
for s in SW:
    corr(s+'_M1','DowCla_M1','2020-01-01','2026-11-30','2020-26 DowCla 1min')
    corr(s+'_T','DowCla_T','2025-01-01','2026-11-30','2025-26 DowCla tick')
    corr(s+'_M1','NasLory_M1','2024-10-01','2026-11-30','2024-26 NasLory 1min')
    corr(s+'_T','NasLory_T','2025-01-01','2026-11-30','2025-26 NasLory tick')
    for t in SW:
        if t>s: corr(s+'_M1',t+'_M1','2020-01-01','2026-11-30','2020-26 fra i 3 Dow')
for lab,st,en in (('2020-26','2020-01-01','2026-11-30'),):
    corr('DowCla_M1','NasLory_M1','2024-10-01','2026-11-30','2024-26 DowCla-NasLory (rif.)')
R=pd.DataFrame(rows); R.to_csv(OUT,index=False)
pd.set_option('display.width',220); pd.set_option('display.max_rows',300)
print(R.to_string(index=False))
