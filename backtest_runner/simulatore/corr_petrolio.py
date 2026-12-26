#!/usr/bin/env python3
"""Correlazione dei 6 set petrolio (R111) con la flotta + bootstrap a blocchi settimanali.
Uso: python3 -I corr_petrolio.py <cartella_flotta_h> <cartella_r111> <pkl_r111> <out_prefix>"""
import sys,re,glob,datetime as D,collections,os,pickle,random
import numpy as np,pandas as pd
H,R111,PKL,OUT=sys.argv[1:5]
row=re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>\d+</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
num=lambda x: float(x.replace(' ','').replace('\xa0',''))
dt=lambda s: D.datetime.strptime(s,'%Y.%m.%d %H:%M:%S')
def nth_sun(y,m,n):
    d=D.date(y,m,1); d+=D.timedelta(days=(6-d.weekday())%7); return d+D.timedelta(days=7*(n-1))
def dst(d): return nth_sun(d.year,3,2)<=d<nth_sun(d.year,11,1)
def trades(job):
    f=glob.glob(os.path.join(H,job,'**','report','*.htm'),recursive=True)
    if not f: raise SystemExit('manca '+job)
    t=open(f[0],'rb').read().decode('utf-16','replace'); op=[]; out=[]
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
def pick(prefix,pairs):
    tl=[]
    for s,i in pairs:
        for j,isS in ((s,True),(i,False)):
            for x in trades(prefix+'_'+j):
                if dst(x[0].date())==isS: tl.append(x)
    return sorted(tl)
S={};W={}
for n,j in (('GoldenCla','R25_T02B_M1_80000_2020'),('GoldenMax','R25_T04B_M1_80000_2020'),('GoldenTommy','R25_T06B_M1_80000_2020'),('GoldenLory','R25_T08B_M1_80000_2020'),('GoldenNiky','R25_T10B_M1_80000_2020'),('GoldenEmily','R25_T12B_M1_80000_2020'),
            ('ArtuGolden','R37_S1MB_M1_80000_2020'),('ZoeGoldie','R37_S2MB_M1_80000_2020'),('StefyGold','R37_S3MB_M1_80000_2020'),('GoldHarbor','R37_S4MB_M1_80000_2020'),('MaxGold','R37_S5MB_M1_80000_2020'),('ClauOro','R37_S6MB_M1_80000_2020')):
    S[n]=daily(trades('UBS'+j)); W[n]=('2020-01-01','2026-10-31')
S['YenZoe']=daily(trades('UBSR27_MEDIOFW2_M1_80000_2020')); W['YenZoe']=('2020-01-01','2026-10-31')
S['DowCla']=daily(trades('UBSR29_MEDIOF60_M1_80000_2020')); W['DowCla']=('2020-01-01','2026-10-31')
S['ScalpTommy']=daily(trades('UBSR63_MEDIOFW1_M1_80000_2020')+trades('UBSR63_MEDIOFW2_M1_80000_2024')); W['ScalpTommy']=('2020-01-01','2026-10-31')
S['DowMax']=daily(trades('UBSR95_MEDIOFW1_M1_80000_2020')+trades('UBSR95_MEDIOFW2_M1_80000_2024')); W['DowMax']=('2020-01-01','2026-10-31')
S['NasLory']=daily(trades('UBSR33_MEDIOFW_M1_80000_2024')); W['NasLory']=('2024-01-01','2026-08-31')
S['LoryDaq']=daily(trades('UBSR103_MEDIOFX_M1_80000_2020')+trades('UBSR103_MEDIOFW_M1_80000_2024')); W['LoryDaq']=('2020-01-01','2026-08-31')
for fam,nm in (('KIR','KiraTsla'),('ART','ArtuTsla'),('JAC','JackTsla')):
    S[nm]=daily(pick('UBSR68',[(fam+'MAS_M1_80000_2021',fam+'MAI_M1_80000_2021'),(fam+'MBS_M1_80000_2024',fam+'MBI_M1_80000_2024')])); W[nm]=('2021-01-01','2026-10-31')
F=pd.DataFrame(S).fillna(0.0)
# petrolio
P=pickle.load(open(PKL,'rb'))
SETS=['P19','P20','P21','P24','P35','X2']
O={}
for s in SETS:
    tl=[(x['ent'],x['ext'],x['pnl']) for b in ['a','b','c','d','k'] for x in P[s+b]['pos']]
    O[s]=daily(tl)
def fisher(r,n):
    z=np.arctanh(np.clip(r,-.999,.999)); se=1/np.sqrt(max(n-3,1)); return np.tanh(z-1.645*se),np.tanh(z+1.645*se)
WIN={'D':('2021-01-01','2024-08-31'),'K':('2024-09-01','2026-10-31'),'T':('2021-01-01','2026-08-31')}
oro=[c for c in F.columns if c not in('YenZoe','DowCla','ScalpTommy','DowMax','NasLory','LoryDaq','KiraTsla','ArtuTsla','JackTsla')]
nonoro=[c for c in F.columns if c not in oro]
rows=[]
def corr(x,y,st,en,per):
    idx=pd.date_range(st,en,freq='D'); x=x.reindex(idx,fill_value=0).resample(per).sum(); y=y.reindex(idx,fill_value=0).resample(per).sum()
    if x.std()==0 or y.std()==0 or len(x)<6: return None
    r=x.corr(y); lo,hi=fisher(r,len(x)); return r,lo,hi,len(x)
for w,(wst,wen) in WIN.items():
    for s in SETS:
        for g in list(F.columns)+['FLOTTA_TUTTA','FLOTTA_ORO','FLOTTA_NONORO']:
            if g.startswith('FLOTTA'):
                cols={'FLOTTA_TUTTA':list(F.columns),'FLOTTA_ORO':oro,'FLOTTA_NONORO':nonoro}[g]; y=F[cols].sum(axis=1); gst,gen=wst,wen
            else:
                y=F[g]; gst,gen=W[g]; gst=max(gst,wst); gen=min(gen,wen)
            st=max(pd.Timestamp(gst),pd.Timestamp(wst)); en=min(pd.Timestamp(gen),pd.Timestamp(wen))
            if g.startswith('FLOTTA'): st=pd.Timestamp(wst); en=pd.Timestamp(wen)
            for per,lab in (('MS','mensile'),('W','settimanale')):
                c=corr(O[s],y,st,en,per)
                if c: rows.append(dict(win=w,set=s,gamba=g,freq=lab,n=c[3],rho=round(c[0],3),lo=round(c[1],2),hi=round(c[2],2)))
R=pd.DataFrame(rows); R.to_csv(OUT+'_CORR.csv',sep=';',index=False)
print('=== correlazione petrolio vs singole gambe (max/min per finestra e frequenza) ===')
sing=R[~R.gamba.str.startswith('FLOTTA')]
for w in 'DKT':
    for lab in ('mensile','settimanale'):
        g=sing[(sing.win==w)&(sing.freq==lab)]
        a=g.loc[g.rho.idxmax()]; b=g.loc[g.rho.idxmin()]
        print(w,lab,'n %d-%d'%(g.n.min(),g.n.max()),'max %.2f (%s-%s)'%(a.rho,a.set,a.gamba),'min %.2f (%s-%s)'%(b.rho,b.set,b.gamba),'|rho|>=0,5:',int((g.rho.abs()>=.5).sum()),'di',len(g),'| IC alto>=0,5:',int((g.hi>=.5).sum()))
print('\n=== coppie con |rho|>=0,5 ===')
x=sing[sing.rho.abs()>=.5]; print(x.to_string() if len(x) else 'nessuna')
print('\n=== contro la somma della flotta ===')
print(R[R.gamba.str.startswith('FLOTTA')].pivot_table(index=['win','set'],columns=['gamba','freq'],values='rho').round(2).to_string())
# tra i set (mensile e settimanale, 2012-2026)
print('\n=== correlazione fra i 6 set (2012-01..2026-10) ===')
Od=pd.DataFrame(O).fillna(0.0)
for per,lab in (('MS','mensile'),('W','settimanale')):
    m=Od.loc['2012-01-01':'2026-10-31'].resample(per).sum().corr().round(2); print(lab); print(m.to_string())
    v=m.values[np.triu_indices(6,1)]; print('coppie >= 0,5:',int((v>=.5).sum()),'di',len(v),'media %.2f'%v.mean())
# bootstrap
print('\n=== bootstrap a blocchi settimanali (5.000) sulle operazioni a-d + k ===')
def pf(v):
    g=sum(x for x in v if x>0); l=-sum(x for x in v if x<0); return g/l if l else float('inf')
rng=random.Random(20261226); out=[]
for s in SETS:
    tr=[(x['ext'],x['pnl']) for b in ['a','b','c','d','k'] for x in P[s+b]['pos']]
    wk=collections.defaultdict(list)
    for e,p in tr: wk[(e.isocalendar()[0],e.isocalendar()[1])].append(p)
    keys=list(wk); line=[s,len(tr)]
    for c in (0.0,0.1225,0.245):
        base=[p-c for _,p in tr]; pf0=pf(base)
        wkc={k:[p-c for p in v] for k,v in wk.items()}
        res=[]
        for _ in range(5000):
            sample=[]
            for _k in range(len(keys)): sample+=wkc[keys[rng.randrange(len(keys))]]
            res.append(pf(sample))
        res.sort(); p5=res[int(.05*len(res))]; pl1=sum(1 for r in res if r<=1)/len(res)
        line+= [round(pf0,2),round(p5,2),'%.1f%%'%(100*pl1)]
        out.append(dict(set=s,costo=c,n=len(tr),pf=round(pf0,3),pf_p5=round(p5,3),p_pf_le1=round(pl1,4)))
    print(line)
pd.DataFrame(out).to_csv(OUT+'_BOOT.csv',sep=';',index=False)
print('(per ogni costo extra 0 / 0,1225 / 0,245: PF, PF al 5 percentile, P(PF<=1))')
