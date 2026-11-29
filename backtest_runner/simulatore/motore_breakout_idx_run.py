import sys; sys.path.insert(0,'/home/user/GITHUB/backtest_runner/simulatore')
from motore_breakout_idx import *
from multiprocessing import Pool
def job(n):
    d=load(n); e=E(d); rows=[]
    for c in CELLS:
        r=e.cell(*c,cost=0.0002); r0=e.cell(*c,cost=0.0); r5=e.cell(*c,cost=0.0005)
        rows.append(dict(m=n,cell=str(c),n=len(r),pf=pf(r.R),pf0=pf(r0.R),pf5=pf(r5.R),ann=(r.groupby('y').R.sum()>0).mean(),ref=(c==REF)))
    rng=np.random.default_rng(7); rr=e.cell(*REF); real=pf(rr.R)
    nl=[pf(e.cell(*REF,null=rng).R) for _ in range(100)]
    return n,rows,real,(np.array(nl)<real).mean()*100,np.nanmedian(nl),rr
if __name__=='__main__':
    with Pool(4) as p: out=p.map(job,['NAS','SPX','DOW','DAX','ESTX'])
    allr=[]
    for n,rows,real,rk,nm,rr in out:
        R=pd.DataFrame(rows); allr.append(R); ref=R[R.ref].iloc[0]
        print('%-5s REF n %3d PF %.2f (costo0 %.2f, 0,05%% %.2f) anni+ %.0f%% | rango casuale %.0f (null mediano %.2f) | 45 celle: PF mediano %.2f, >=1,15: %d/45, >1,0: %d/45 | costo0 mediano %.2f | n mediano %d'%(n,ref.n,ref.pf,ref.pf0,ref.pf5,100*ref.ann,rk,nm,R.pf.median(),(R.pf>=1.15).sum(),(R.pf>1).sum(),R.pf0.median(),R.n.median()))
        rr['long']=rr.side; 
        print('      REF per lato: long PF %.2f (n %d) short PF %.2f (n %d)'%(pf(rr[rr.side==1].R),(rr.side==1).sum(),pf(rr[rr.side==-1].R),(rr.side==-1).sum()),'| meta1 PF %.2f meta2 PF %.2f'%(pf(rr.R[:len(rr)//2]),pf(rr.R[len(rr)//2:])))
    pd.concat(allr).to_csv('/home/user/GITHUB/report/MOTORE_BREAKOUT_TRASFERIMENTO_INDICI_GRIGLIA_2026-11-29.csv',index=False)
