#!/usr/bin/env python3
"""Correlazione di UBS-US30-D1-IU03_Short-1 (R92 S4) con DowCla (R29 MEDIO_F60), NasLory (R33) e i 2 Dow di Sander gia misurati (R60 S2 Scalp_D, S3 Daily_H).
Serie = profitti realizzati al giorno di chiusura dai report del tester. Uso (python3 -I): corr_iu03.py <c29> <c33> <c60> <r92> <out_csv>"""
import sys,re,glob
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
    assert g,(base,job); return deals(g[0])
C29,C33,C60,R92,OUT=sys.argv[1:6]
S={}
S['DowCla_M1']=rep(C29,'UBSR29_MEDIOF60_M1_80000_2020'); S['DowCla_T']=rep(C29,'UBSR29_MEDIOF60T_M4_80000_2025')
S['NasLory_M1']=rep(C33,'UBSR33_MEDIOFW_M1_80000_2024'); S['NasLory_T']=rep(C33,'UBSR33_MEDIOFT_M4_80000_2025')
S['IU03_M1']=pd.concat([rep(R92,'UBSR92_S4W1_M1_100000_2020'),rep(R92,'UBSR92_S4W2_M1_100000_2024')]).sort_index()
S['IU03_T']=rep(R92,'UBSR92_S4T_M4_100000_2025')
S['Scalp_D_M1']=pd.concat([rep(C60,'UBSR60_S2W1_M1_100000_2020'),rep(C60,'UBSR60_S2W2_M1_100000_2024')]).sort_index()
S['Scalp_D_T']=rep(C60,'UBSR60_S2T_M4_100000_2025')
S['Daily_H_M1']=pd.concat([rep(C60,'UBSR60_S3W1_M1_100000_2020'),rep(C60,'UBSR60_S3W2_M1_100000_2024')]).sort_index()
S['Daily_H_T']=rep(C60,'UBSR60_S3T_M4_100000_2025')
D=pd.DataFrame({k:v.groupby(level=0).sum() for k,v in S.items()}).fillna(0.0)
print({k:(len(v),str(v.index.min().date()),str(v.index.max().date()),round(v.sum(),1)) for k,v in S.items()})
rows=[]
def corr(a,b,st,en,lab):
    for per,pl in (('MS','mensile'),('W','settimanale'),('D','giornaliero')):
        r=D.loc[st:en,[a,b]]
        if per!='D': r=r.resample(per).sum()
        n=len(r)
        if n<8 or r[a].std()==0 or r[b].std()==0: continue
        c=r[a].corr(r[b]); z=np.arctanh(np.clip(c,-.999,.999)); se=1/np.sqrt(max(n-3,1))
        rows.append(dict(finestra=lab,a=a,b=b,per=pl,n=n,rho=round(c,3),lo=round(np.tanh(z-1.96*se),2),hi=round(np.tanh(z+1.96*se),2),att_a=int((D.loc[st:en,a]!=0).sum()),att_b=int((D.loc[st:en,b]!=0).sum())))
corr('IU03_M1','DowCla_M1','2020-01-01','2026-11-30','2020-26 DowCla 1min')
corr('IU03_T','DowCla_T','2025-01-01','2026-11-30','2025-26 DowCla tick')
corr('IU03_M1','NasLory_M1','2024-10-01','2026-11-30','2024-26 NasLory 1min')
corr('IU03_T','NasLory_T','2025-01-01','2026-11-30','2025-26 NasLory tick')
corr('IU03_M1','Scalp_D_M1','2020-01-01','2026-11-30','2020-26 ScalpTommy(Scalp_D)')
corr('IU03_M1','Daily_H_M1','2020-01-01','2026-11-30','2020-26 Daily_H')
R=pd.DataFrame(rows); R.to_csv(OUT,index=False)
pd.set_option('display.width',220)
print(R.to_string(index=False))
