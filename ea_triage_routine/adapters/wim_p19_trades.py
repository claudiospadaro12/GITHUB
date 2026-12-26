#!/usr/bin/env python3
"""ADATTATORE ea_triage_routine: P19 petrolio (R109, USOIL H1). Uso: wim_p19_trades.py <C19|T19|U19|F19> <cartella_zip_estratto> <out.csv>
Unita R = perdita media dei trade in perdita; cost_R = -(commissione+swap)/unita'."""
import sys,glob,re
import pandas as pd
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
                o,side,cin=ap[lato].pop(0); out.append((o,ts,r[2],'long' if side=='buy' else 'short',num(r[10]),-(cin+num(r[8])+num(r[9]))))
    return out
job,B,out=sys.argv[1:4]
g=glob.glob(f'{B}/UBSR109_{job}_*/*/report/*.htm')
if not g: sys.exit('MANCA '+job)
df=pd.DataFrame(deals(g[0]),columns=['ts_open','ts_close','symbol','side','profit','cost']).sort_values('ts_open')
unit=-df.profit[df.profit<0].mean(); df['R_gross']=df.profit/unit; df['cost_R']=df.cost/unit
df[['ts_open','ts_close','symbol','side','R_gross','cost_R']].to_csv(out,index=False)
w=df.profit[df.profit>0].sum(); l=-df.profit[df.profit<0].sum()
print(job,'trade',len(df),'| unita R %.2f | PF lordo %.2f | costo medio %.3fR'%(unit,w/l,df.cost_R.mean()))
