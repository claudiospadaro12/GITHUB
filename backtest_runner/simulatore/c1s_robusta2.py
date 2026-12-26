import os,sys,numpy as np,pandas as pd
import drive_slip as D
S=pd.read_csv('short.csv'); rows=[]
v=D.valid; idx=np.flatnonzero(v); h1=idx[:len(idx)//2]; h2=idx[len(idx)//2:]
for k in S.k:
    u,z,a=k.split('|'); z=float(z); a=float(a)
    spec=tuple(tuple(x.split(':')) for x in u.split('+')) if u else ()
    Sx=sum(D.F['%s|%s'%x] for x in spec); cl=Sx[D.ends]; mn=np.minimum.reduceat(Sx,D.sidx); prev=np.r_[0.0,cl[:-1]]
    pnl=cl-prev+D.OZ[0]*(z/0.5)+D.OA[0]*(a/0.9); mr=mn-prev+D.OZ[1]*(z/0.5)+D.OA[1]*(a/0.9)
    r={'k':k}
    for mode,tag in ((0,'G'),(1,'GAP'),(2,'NOG')):
        s,d,g=D.simmode(pnl,mr,mode)
        r[tag+'_fail_all']=int((s<0).sum()); r[tag+'_pass_valid']=int((s[v]==1).sum()); r[tag+'_n']=int(v.sum())
        if mode==0:
            for nm,ii in (('h1',h1),('h2',h2)):
                ok=ii[s[ii]==1]; r['med_'+nm]=float(np.median(d[ok])) if len(ok) else np.nan; r['fail_'+nm]=int((s[ii]<0).sum()); r['pass_'+nm]=int((s[ii]==1).sum()); r['n_'+nm]=len(ii)
            ok=idx[s[idx]==1]; r['med']=float(np.median(d[ok])) if len(ok) else np.nan; r['p90']=float(np.percentile(d[ok],90)) if len(ok) else np.nan
    r['wl']=float(-mr.min()/800); cum=np.cumsum(pnl); r['dd']=float((np.maximum.accumulate(np.r_[0.0,cum])[1:]-cum).max()/800)
    rows.append(r)
pd.DataFrame(rows).to_csv('rob_%s.csv'%D.TAG,index=False); print('ok',len(rows))
