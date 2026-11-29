#!/usr/bin/env python3
"""ADATTATORE ea_triage_routine: FAMIGLIA dei set USDJPY D1 di Wim (UBS) non Daytrade Pro: J024-J030, J032-J036 (12 set), 2013-19 (R2) + 2020-26 (R1), 1 minuto.
R: unita' per set = perdita media dei suoi trade in perdita (il report non da' lo stop); cost_R = -(commissione+swap)/unita'. tag = id del set. Uso: <out.csv>"""
import sys,glob,re
import numpy as np,pandas as pd
sys.argv=[sys.argv[0],'J036',sys.argv[1]]
src=open('/home/user/GITHUB/ea_triage_routine/adapters/wim_forex_trades.py').read()
exec(src[:src.index("k=sys.argv[1]")])   # num, deals, B
IDS=['J024','J025','J026','J027','J028','J029','J030','J032','J033','J034','J035','J036']
allr=[]
for k in IDS:
    n=k[1:]; rows=[]
    for pat,per in ((B+'r2/p?/UBSR2_RJ%s_*/*/report/*.htm'%n,'2013-19'),(B+'ubsn/p?/UBSNT_J%s_M1_*/*/report/*.htm'%n,'2020-26')):
        g=glob.glob(pat)
        if not g: print('MANCA',k,per); continue
        rows+=[(a,b,'USDJPY',s,p,c,k) for a,b,s,p,c in deals(g[0])]
    if not rows: continue
    d=pd.DataFrame(rows,columns=['ts_open','ts_close','symbol','side','profit','cost','tag']); u=-d.profit[d.profit<0].mean()
    d['R_gross']=d.profit/u; d['cost_R']=d.cost/u; allr.append(d); print(k,len(d),'operazioni, unita R %.1f'%u)
df=pd.concat(allr).sort_values('ts_open')
df[['ts_open','ts_close','symbol','side','R_gross','cost_R','tag']].to_csv(sys.argv[2],index=False)
w=df.R_gross[df.R_gross>0].sum(); l=-df.R_gross[df.R_gross<0].sum(); print('FAMIGLIA',len(df),'operazioni | PF lordo %.2f | costo medio %.3fR | set %d'%(w/l,df.cost_R.mean(),df.tag.nunique()))
