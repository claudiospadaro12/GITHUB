import glob,re,sys
import numpy as np,pandas as pd
def num(x): return float(x.replace(' ','').replace('\xa0',''))
def deals(h):
    t=open(h,'rb').read().decode('utf-16'); rows=[re.findall(r'<td[^>]*>([^<]*)</td>',r) for r in re.findall(r'<tr[^>]*>(?:<td[^>]*>[^<]*</td>)+</tr>',t)]
    d=[r for r in rows if len(r)>=12 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',r[0]) and r[3] in('buy','sell')]
    out=[]; aperte={'buy':[],'sell':[]}
    for r in d:
        ts=pd.Timestamp(r[0].replace('.','-',2))
        if r[4]=='in': aperte[r[3]].append(ts)
        elif r[4]=='out':
            lato='sell' if r[3]=='buy' else 'buy'   # un 'out buy' chiude una posizione sell
            if aperte[lato]: out.append((aperte[lato].pop(0),ts,lato,num(r[10])+num(r[8])+num(r[9])))
    return pd.DataFrame(out,columns=['t0','t1','lato','pnl'])
def wk(a,b):  # il trade attraversa un sabato (weekend di mercato)
    return any(d.day_of_week==5 for d in pd.date_range(a.normalize(),b.normalize(),freq='D'))
def stat(nome,df):
    d=(df.t1-df.t0).dt.total_seconds()/86400; w=np.array([wk(a,b) for a,b in zip(df.t0,df.t1)])
    n=len(df); print('%-34s n=%3d | durata giorni: mediana %.2f media %.2f p90 %.2f max %.1f | >1 giorno %2.0f%% | >5 giorni %2.0f%% | attraversa weekend %2.0f%% (%d) | PnL di quelli col weekend %.0f%% del totale'%(nome,n,d.median(),d.mean(),d.quantile(.9),d.max(),100*(d>1).mean(),100*(d>5).mean(),100*w.mean(),w.sum(),100*df.pnl[w].sum()/df.pnl.sum() if df.pnl.sum()!=0 else np.nan))
    return df.assign(giorni=d,weekend=w)
S={}
for nome,pat in (('n.4 2004-12 (R4)','/tmp/r4/UBSR4_RO04A_*/*/report/*.htm'),('n.4 2025-26 tick (R4)','/tmp/r4/UBSR4_RO04B_*/*/report/*.htm'),('n.4 hold-out 2023-24 (R5)','/tmp/r5b/UBSR5_RP00H_*/*/report/*.htm')):
    S[nome]=stat(nome,deals(glob.glob(pat)[0]))
a=S['n.4 2004-12 (R4)']; print('\n2004-12: anni:'); print(a.groupby(a.t0.dt.year).giorni.median().round(1).to_dict())
b=S['n.4 hold-out 2023-24 (R5)']; print('distribuzione giorni hold-out:',np.histogram(b.giorni,[0,0.25,1,2,5,10,60])[0],'(bin <6h,<1g,<2g,<5g,<10g,>10g)')
