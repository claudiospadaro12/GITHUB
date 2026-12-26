import os,sys,numpy as np,pandas as pd
sys.path.insert(0,'/tmp/claude-0/stubs'); sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore'); sys.path.insert(0,'/home/user/GITHUB/ea_factory')
src=open('/home/user/GITHUB/backtest_runner/simulatore/gz_artu_dd_flottante.py').read().split("out=['# DD")[0]
import os
TAG=os.environ['TAG']; SLP={'A':0.0,'B':1.95+0.32,'C':4.286+0.745}[TAG]
assert "out.append((np.datetime64(M.UD[i],'D'),R,fmin))" in src and "A={d:(R,f) for d,R,f in artu()}" in src and "amin=rk*f; ap=rk*R" in src and "if ri==0: oz=Bc*rg/100.0/t['risk']" in src
src=src.replace("out.append((np.datetime64(M.UD[i],'D'),R,fmin))","out.append((np.datetime64(M.UD[i],'D'),R,fmin,sl))")
src=src.replace("A={d:(R,f) for d,R,f in artu()}","A={d:(R,f,sl) for d,R,f,sl in artu()}")
src=src.replace("rk=Bc*ra/100.0; R,f=A[d]; amin=rk*f; ap=rk*R","rk=Bc*ra/100.0; R,f,sl_=A[d]; sR=SLP/sl_; amin=rk*(f-sR); ap=rk*(R-sR)")
src=src.replace("if ri==0: oz=Bc*rg/100.0/t['risk']","if ri==0: oz=Bc*rg/100.0/t['risk']; Bc-=oz*SLP")
exec(src)
res={}
for nm,(rg,ra) in {'Zoe05':(0.5,0.0),'Artu09':(0.0,0.9)}.items():
    s,r=sim('2021-10-01',rg,ra)
    r=r.set_index('d'); r.index=pd.to_datetime(r.index)
    r=r[r.index<pd.Timestamp('2023-01-01')]
    r['minrel']=-r.loss
    r[['pnl','minrel']].to_csv('ownbear_%s_%s.csv'%(nm,TAG)); print(nm,s,len(r),float(r.pnl.sum()))
