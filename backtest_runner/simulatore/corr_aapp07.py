#!/usr/bin/env python3
"""Correlazione dei profitti realizzati di AAPP07 (Apple, R105, selezione A/B per ora legale USA) con le gambe della flotta (report del tester a 1 minuto).
Uso: python3 -I corr_aapp07.py <cartella_h/> <out_prefix>   (cartella con UBSR*_<job>.htm gia estratti)"""
import sys,re,datetime as D,collections,os
import numpy as np,pandas as pd
H,OUT=sys.argv[1:3]
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
num=lambda x: float(x.replace(' ','').replace('\xa0',''))
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
def trades(job):
    t=open(os.path.join(H,job+'.htm'),'rb').read().decode('utf-16','replace'); op=[]; out=[]
    for m in row.finditer(t):
        ts,dl,ty,io,vol,px,c,sw,p=m.groups(); v=num(c)+num(sw)+num(p)
        if io=='in': op.append((dt(ts),ty))
        else:
            if not op: continue
            a=op.pop(0); out.append((a[0],dt(ts),v))
    return out
def daily(tl):
    s=collections.defaultdict(float)
    for o,c,v in tl: s[pd.Timestamp(c.date())]+=v
    return pd.Series(s).sort_index()
def pick(prefix,pairs):  # pairs: lista di (job_S,job_I) per finestre; S = ora legale USA
    tl=[]
    for s,i in pairs:
        for j,isS in ((s,True),(i,False)):
            for x in trades(prefix+'_'+j): 
                if dst(x[0].date())==isS: tl.append(x)
    return sorted(tl)
S={};W={}
# gambe oro UBS 2020-26
for n,j in (('GoldenCla','R25_T02B_M1_80000_2020'),('GoldenMax','R25_T04B_M1_80000_2020'),('GoldenTommy','R25_T06B_M1_80000_2020'),('GoldenLory','R25_T08B_M1_80000_2020'),('GoldenNiky','R25_T10B_M1_80000_2020'),('GoldenEmily','R25_T12B_M1_80000_2020'),
            ('ArtuGolden','R37_S1MB_M1_80000_2020'),('ZoeGoldie','R37_S2MB_M1_80000_2020'),('StefyGold','R37_S3MB_M1_80000_2020'),('GoldHarbor','R37_S4MB_M1_80000_2020'),('MaxGold','R37_S5MB_M1_80000_2020'),('ClauOro','R37_S6MB_M1_80000_2020')):
    S[n]=daily(trades('UBS'+j)) if False else daily(trades('UBS'+j.split('_',1)[0]+'_'+j.split('_',1)[1])); W[n]=('2020-01-01','2026-10-31')
S['YenZoe']=daily(trades('UBSR27_MEDIOFW2_M1_80000_2020')); W['YenZoe']=('2020-01-01','2026-10-31')
S['DowCla']=daily(trades('UBSR29_MEDIOF60_M1_80000_2020')); W['DowCla']=('2020-01-01','2026-10-31')
S['ScalpTommy']=daily(trades('UBSR63_MEDIOFW1_M1_80000_2020')+trades('UBSR63_MEDIOFW2_M1_80000_2024')); W['ScalpTommy']=('2020-01-01','2026-10-31')
S['DowMax']=daily(trades('UBSR95_MEDIOFW1_M1_80000_2020')+trades('UBSR95_MEDIOFW2_M1_80000_2024')); W['DowMax']=('2020-01-01','2026-10-31')
S['NasLory']=daily(trades('UBSR33_MEDIOFW_M1_80000_2024')); W['NasLory']=('2024-01-01','2026-08-31')
S['LoryDaq']=daily(trades('UBSR103_MEDIOFX_M1_80000_2020')+trades('UBSR103_MEDIOFW_M1_80000_2024')); W['LoryDaq']=('2020-01-01','2026-08-31')
for fam,nm in (('KIR','KiraTsla'),('ART','ArtuTsla'),('JAC','JackTsla')):
    S[nm]=daily(pick('UBSR68',[(fam+'MAS_M1_80000_2021',fam+'MAI_M1_80000_2021'),(fam+'MBS_M1_80000_2024',fam+'MBI_M1_80000_2024')])); W[nm]=('2021-01-01','2026-10-31')
# AAPP07
A={}
for sp in ('5','10'):
    tl=[]
    for b in 'ABC':
        for ver in 'AB':
            for x in trades('UBSR105_P%s%s%s_M1_80000_%s'%(sp,b,ver,{'A':'2017','B':'2020','C':'2023'}[b])):
                if (ver=='B')==dst(x[0].date()): tl.append(x)
    A[sp]=daily(sorted(tl))
print('AAPP07 operazioni',{k:int((v!=0).sum()) for k,v in A.items()}, 'range',A['5'].index.min().date(),A['5'].index.max().date())
D_=pd.DataFrame(S).fillna(0.0)
def fisher(r,n):
    z=np.arctanh(np.clip(r,-.999,.999)); se=1/np.sqrt(max(n-3,1)); return np.tanh(z-1.645*se),np.tanh(z+1.645*se)
rows=[]
for sp in ('5','10'):
    a=A[sp]
    for g in D_.columns:
        st,en=W[g]
        for per,lab in (('MS','mensile'),('W','settimanale')):
            x=a.loc[st:en] if False else a[(a.index>=st)&(a.index<=en)]
            y=D_[g][(D_.index>=st)&(D_.index<=en)]
            idx=pd.date_range(st,en,freq='D'); x=x.reindex(idx,fill_value=0).resample(per).sum(); y=y.reindex(idx,fill_value=0).resample(per).sum()
            n=len(x)
            if x.std()==0 or y.std()==0: continue
            r=x.corr(y); lo,hi=fisher(r,n)
            rows.append(dict(spread=sp,gamba=g,freq=lab,n=n,rho=round(r,3),ic90_lo=round(lo,2),ic90_hi=round(hi,2)))
R=pd.DataFrame(rows); R.to_csv(OUT+'.csv',sep=';',index=False)
# aggregato flotta (somma di tutte le gambe MEDIO, solo 2021-01..2026-08 comune) 
st,en='2021-01-01','2026-08-31'
agg=D_[(D_.index>=st)&(D_.index<=en)].sum(axis=1)
oro=[c for c in D_.columns if c not in('YenZoe','DowCla','ScalpTommy','DowMax','NasLory','LoryDaq','KiraTsla','ArtuTsla','JackTsla')]
nonoro=[c for c in D_.columns if c in('YenZoe','DowCla','ScalpTommy','DowMax','NasLory','LoryDaq','KiraTsla','ArtuTsla','JackTsla')]
print('\n=== spread 0,05% per frequenza: max/min/media rho su tutte le gambe')
for sp in ('5','10'):
    for lab in ('mensile','settimanale'):
        g=R[(R.spread==sp)&(R.freq==lab)]
        print(sp,lab,'n=',int(g.n.min()),'-',int(g.n.max()),'max %.2f (%s)'%(g.rho.max(),g.loc[g.rho.idxmax(),'gamba']),'min %.2f (%s)'%(g.rho.min(),g.loc[g.rho.idxmin(),'gamba']),'media %.2f'%g.rho.mean(),'|rho|>=0.5:',int((g.rho.abs()>=.5).sum()))
a=A['5']
for nm,cols in (('tutta la flotta',list(D_.columns)),('gambe oro (12)',oro),('non-oro (9)',nonoro)):
    y=D_[(D_.index>=st)&(D_.index<=en)][cols].sum(axis=1)
    x=a[(a.index>=st)&(a.index<=en)]
    idx=pd.date_range(st,en,freq='D'); x=x.reindex(idx,fill_value=0); y=y.reindex(idx,fill_value=0)
    out=[]
    for per in ('MS','W'):
        xx=x.resample(per).sum(); yy=y.resample(per).sum(); r=xx.corr(yy); lo,hi=fisher(r,len(xx)); out.append('%s rho %.2f [%.2f;%.2f] n=%d'%(per,r,lo,hi,len(xx)))
    print('AAPP07 0,05% contro',nm,'|',' | '.join(out))
# giorni peggiori: AAPP07 perdente contro flotta perdente
x=a.reindex(pd.date_range(st,en,freq='D'),fill_value=0); y=D_[cols].sum(axis=1).reindex(x.index,fill_value=0)
tot=D_.sum(axis=1).reindex(x.index,fill_value=0)
dd=x[x<0].index
print('giorni AAPP07 in perdita',len(dd),'di cui flotta in perdita lo stesso giorno',int((tot[dd]<0).sum()),'; giorno peggiore AAPP07',round(x.min(),1),x.idxmin().date(),'flotta quel giorno',round(tot[x.idxmin()],1))
print('peggior giorno flotta (somma gambe MEDIO)',round(tot.min(),1),tot.idxmin().date(),'AAPP07 quel giorno',round(x[tot.idxmin()],1))
print('AAPP07 giorni con operazioni nel periodo',int((x!=0).sum()),'giorni flotta con operazioni',int((tot!=0).sum()),'giorni in comune',int(((x!=0)&(tot!=0)).sum()))
print('\n=== tabella 0,05% mensile/settimanale per gamba')
p=R[R.spread=='5'].pivot(index='gamba',columns='freq',values='rho'); print(p.sort_values('mensile').to_string())
