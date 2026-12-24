"""Abbinamento ingresso/uscita dei report del tester robusto a deal fuori ordine e posizioni sovrapposte (vedi worstday_flotta_fase3.py)."""
import sys
import numpy as np,pandas as pd
sys.path.insert(0,"/home/user/GITHUB/ea_factory"); import validator as V
def pair_sorted(p,kind='pts'):
    """Come V.trades ma (1) ordina i deal per orario (in prima di out a pari orario): alcuni report del tester li elencano fuori ordine
    (es. R37 S3MB 07-08/04/2026) e (2) con piu posizioni aperte dello stesso lato e volume abbina l'uscita all'ingresso il cui profitto atteso
    (K x movimento) e piu vicino al profitto del deal di uscita (il FIFO puro scambia posizioni sovrapposte: es. R63 12/02/2025 14:30)."""
    dl=sorted(V.deals(p),key=lambda d:(d[0],0 if d[2]=='in' else 1))
    def run(K):
        ap={'buy':[],'sell':[]}; out=[]
        for ts,tp,dr,vol,px,com,sw,pr in dl:
            if dr=='in': ap[tp].append((ts,vol,px,com)); continue
            lato='sell' if tp=='buy' else 'buy'; sg=1 if lato=='buy' else -1
            c=[k for k,a in enumerate(ap[lato]) if abs(a[1]-vol)<1e-9] or list(range(len(ap[lato])))
            if not c: continue
            if len(c)>1 and K:
                def err(k):
                    a=ap[lato][k]; f=(px-a[2])*sg*a[1]*(100000.0/px if kind=='jpy' else 1.0); return abs(pr-K*f)
                k=min(c,key=err)
            else: k=c[0]
            a=ap[lato].pop(k)
            out.append(dict(apre=a[0],chiude=ts,lato='long' if lato=='buy' else 'short',vol=a[1],px_in=a[2],px_out=px,netto=pr+com+a[3]+sw,lordo=pr,comm=com+a[3],swap=sw))
        return pd.DataFrame(out)
    t=run(None); sg=np.where(t.lato=='long',1,-1)
    f=(t.px_out-t.px_in)*sg*t.vol*((100000.0/t.px_out) if kind=='jpy' else 1.0); r=(t.lordo/f).replace([np.inf,-np.inf],np.nan)
    r=r[(f.abs()>200)] if kind=='jpy' else r[(f.abs()>1)]
    K=float(r.median()) if len(r) else 1.0
    return run(K)
