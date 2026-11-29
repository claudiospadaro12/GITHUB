#!/usr/bin/env python3
"""ADATTATORE ea_triage_routine: set forex D1 di Wim (UBS) dai report del tester MT5. Unisce 2005-12 (R6 hold-out), 2013-19 (R2) e 2020-26 (R1, 1 minuto) dello STESSO set.
R non e' noto dal report (niente distanza dello stop): unita' R = perdita media dei trade in perdita del set (profitto lordo / unita'); cost_R = -(commissione + swap)/unita' (lo spread e' gia' dentro il prezzo: non separabile).
Uso: wim_forex_trades.py <J035|J036|J030|J004> <out.csv> [ibrido]  (ibrido: 2025-26 dal tick reale di R6 invece che dal 1 minuto di R1)"""
import sys,glob,re
import numpy as np,pandas as pd
B='/tmp/claude-0/-home-user-GITHUB/c2d73886-9ef2-5105-8937-d770bc36d6df/scratchpad/'
def num(x): return float(x.replace(' ','').replace('\xa0',''))
def deals(h):
    t=open(h,'rb').read().decode('utf-16'); rows=[re.findall(r'<td[^>]*>([^<]*)</td>',r) for r in re.findall(r'<tr[^>]*>(?:<td[^>]*>[^<]*</td>)+</tr>',t)]
    dd=[r for r in rows if len(r)>=12 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',r[0]) and r[3] in('buy','sell')]
    out=[]; ap={'buy':[],'sell':[]}
    for r in dd:
        ts=pd.Timestamp(r[0].replace('.','-',2))
        if r[4]=='in': ap[r[3]].append((ts,r[3],num(r[8])))
        else:
            lato='sell' if r[3]=='buy' else 'buy'
            if ap[lato]:
                o,side,cin=ap[lato].pop(0); out.append((o,ts,'long' if side=='buy' else 'short',num(r[10]),-(cin+num(r[8])+num(r[9]))))
    return out
k=sys.argv[1]; n=k[1:]; sym={'J035':'USDJPY','J036':'USDJPY','J030':'USDJPY','J004':'EURUSD'}[k]
fl=[('/tmp/r6/UBSR6_F%sA_*/*/report/*.htm'%n,'2005-12'),(B+'r2/p?/UBSR2_RJ%s_*/*/report/*.htm'%n,'2013-19'),(B+'ubsn/p?/UBSNT_J%s_M1_*/*/report/*.htm'%n,'2020-26')]
IBR=len(sys.argv)>3 and sys.argv[3]=='ibrido'
if IBR: fl.append(('/tmp/r6/UBSR6_F%sB_*/*/report/*.htm'%n,'tick2025-26'))
rows=[]
for pat,tag in fl:
    g=glob.glob(pat)
    if not g: print('MANCA',tag,pat); continue
    d_=deals(g[0])
    if IBR and tag=='2020-26': d_=[x for x in d_ if x[0]<pd.Timestamp('2025-01-01')]
    rows+=[(a,b,sym,s,p,c,tag) for a,b,s,p,c in d_]
df=pd.DataFrame(rows,columns=['ts_open','ts_close','symbol','side','profit','cost','tag']).sort_values('ts_open')
unit=-df.profit[df.profit<0].mean()
df['R_gross']=df.profit/unit; df['cost_R']=df.cost/unit
df[['ts_open','ts_close','symbol','side','R_gross','cost_R','tag']].to_csv(sys.argv[2],index=False)
w=df.profit[df.profit>0].sum(); l=-df.profit[df.profit<0].sum()
print(k,sym,'trade',len(df),'per periodo',df.tag.value_counts().to_dict(),'| unita R %.2f EUR | PF lordo %.2f | costo medio %.3fR'%(unit,w/l,df.cost_R.mean()))
