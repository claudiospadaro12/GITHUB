"""DD flottante insieme GoldenZoe (v1.14 chiusura venerdi V2, FRI=2) + GoldenArtu (cella P3 filtro SL 1 ATR TP 3R), oro M1 FTMO 2014-12..2026-11.
Conto 80.000, rischio % sul saldo corrente, minimi flottanti sommati (stima prudente: i minimi dei due EA nello stesso giorno si sommano)."""
import os,sys,numpy as np,pandas as pd
os.environ['FRI']='2'
src=open('/home/user/GITHUB/backtest_runner/simulatore/gz_venerdi_portafoglio.py').read().split('B0=80000.0')[0]
exec(src)                      # trades Zoe (V2 venerdi), sig_arr, e55, n, idx4 ...
import motore_breakout_d1_v2 as M
M.GAPFIX=True
def nxt(t):
    j=t['j']
    if t['fri']:
        z=np.where(e55[j:]==0)[0]; j=j+int(z[0]) if len(z) else n
    return np.searchsorted(sig_arr,j)
def chain(start):
    p=0
    while p<len(sig_arr) and trades[sig_arr[p]]['tentry']<start: p+=1
    ch=[]
    while p<len(sig_arr):
        t=trades[sig_arr[p]]; ch.append(t); p=nxt(t)
    return ch
# --- GoldenArtu: cella di riferimento con percorso flottante
def artu():
    out=[]; kind,filt,k,m=('P3',1,1.0,3)
    for i in range(70,M.nd-1):
        if M.wd[i]>=5 or np.isnan(M.atr[i-1]): continue
        if filt and not (M.rng_[i-1]<0.8*M.atr[i-1]): continue
        hh,ll=M.levels(kind,i); s,e=M.first[i],M.last[i]; hi=M.H[s:e]; lo=M.L[s:e]
        tb=np.argmax(hi>=hh) if (not np.isnan(hh) and (hi>=hh).any()) else -1
        ts=np.argmax(lo<=ll) if (not np.isnan(ll) and (lo<=ll).any()) else -1
        if tb<0 and ts<0: continue
        if tb>=0 and (ts<0 or tb<=ts): side=1; t=tb; px=hh
        else: side=-1; t=ts; px=ll
        px=max(px,M.O[s+t]) if side==1 else min(px,M.O[s+t])
        sl=k*M.atr[i-1]; slp=px-side*sl; tpp=px+side*m*sl; j0=s+t
        h2=M.H[j0:e]; l2=M.L[j0:e]
        if side==1: hs=np.nonzero(l2<=slp)[0]; ht=np.nonzero(h2>=tpp)[0]
        else: hs=np.nonzero(h2>=slp)[0]; ht=np.nonzero(l2<=tpp)[0]
        a1=hs[0] if len(hs) else 10**9; a2=ht[0] if len(ht) else 10**9
        if a1<=a2 and a1<10**9: ex=slp; q=a1
        elif a2<a1: ex=tpp; q=a2
        else: ex=M.C[e-1]; q=len(h2)-1
        ext=l2[:q+1].min() if side==1 else h2[:q+1].max()
        R=(side*(ex-px)-M.COST)/sl; fmin=min((side*(ext-px)-M.COST)/sl,R)
        out.append((np.datetime64(M.UD[i],'D'),R,fmin))
    return out
A={d:(R,f) for d,R,f in artu()}
print('Artu operazioni',len(A),flush=True)
D0=np.datetime64('2014-12-01')
def sim(start,rg,ra,B0=80000.0):
    ch=[t for t in chain(pd.Timestamp(start)) if t['texit']<=pd.Timestamp('2026-11-13')]
    gd={}
    for ti,t in enumerate(ch):
        for ri,row in enumerate(t['rows']): gd[np.datetime64(row[0],'D')]=(ti,ri)
    s0=np.datetime64(start,'D'); days=sorted(set(gd)|set(d for d in A if d>=s0)); days=[d for d in days if d>=s0]
    Bc=B0; eq_prev=B0; oz=0.0; carry=0.0; peak=B0; rows=[]; open_=False
    for d in days:
        zmin=zend=0.0; zex=None; zp=0.0
        if d in gd:
            ti,ri=gd[d]; t=ch[ti]; _,fmin,fend=t['rows'][ri]
            if ri==0: oz=Bc*rg/100.0/t['risk']
            zmin=oz*fmin; zend=oz*fend; open_=True
            if ri==len(t['rows'])-1: zex=oz*t['freal']
        elif open_: zmin=zend=carry
        amin=0.0; ap=0.0
        if d in A:
            rk=Bc*ra/100.0; R,f=A[d]; amin=rk*f; ap=rk*R
        emin=Bc+zmin+amin
        loss=eq_prev-emin
        if zex is not None: Bc+=zex; zend=0.0; open_=False; zp=zex
        Bc+=ap; carry=zend
        eq_end=Bc+(zend if open_ else 0.0); peak=max(peak,eq_end)
        rows.append((d,loss,B0-emin,peak-emin,eq_end-eq_prev,(zex if zex is not None else 0.0),ap)); eq_prev=eq_end
    r=pd.DataFrame(rows,columns=['d','loss','tot','peak','pnl','zp','ap'])
    yrs=max(float((r.d.iloc[-1]-r.d.iloc[0])/np.timedelta64(1,'D'))/365.25,0.1)
    return dict(worst_day=r.loss.max()/B0*100,d4=int((r.loss>=0.04*B0).sum()),d5=int((r.loss>=0.05*B0).sum()),tot=r.tot.max()/B0*100,peak=r.peak.max()/B0*100,ret=(eq_prev/B0-1)*100/yrs),r
out=['# DD flottante insieme GoldenZoe (v1.14 V2, chiusura venerdi) + GoldenArtu (30/11/2026)','',
'Script `backtest_runner/simulatore/gz_artu_dd_flottante.py`. Oro M1 FTMO, conto 80.000, rischio % sul saldo corrente. GoldenArtu = cella di riferimento (pivot, filtro compressione, SL 1 ATR, TP 3R, gap realistico, costo 0,35). I minimi flottanti dei due EA nello stesso giorno sono SOMMATI (stima prudente: nella realta possono non coincidere). DD "totale" = dal capitale iniziale (statico, come FTMO); DD "dal picco" = dal massimo di equity. Giorni >= 4% / >= 5%: perdita giornaliera (equity minima contro equity di chiusura del giorno prima) in % del capitale iniziale.','',
'| Finestra | Zoe % | Artu % | Peggior giorno | Giorni >= 4% | Giorni >= 5% | DD totale max | DD dal picco max | Rendimento %/anno |','|---|---|---|---|---|---|---|---|---|']
for lab,st in (('2014-12 -> 2026-11','2014-12-01'),('2024-09 -> 2026-11','2024-09-26')):
    for rg in (0.5,0.9,1.3):
        for ra in (0.0,0.25,0.5,0.9):
            m,_=sim(st,rg,ra); out.append(f"| {lab} | {rg} | {ra} | {m['worst_day']:.2f}% | {m['d4']} | {m['d5']} | {m['tot']:.1f}% | {m['peak']:.1f}% | {m['ret']:.1f} |")
_,r=sim('2014-12-01',0.9,0.5)
r['m']=pd.to_datetime(r.d).dt.to_period('M'); mm=r.groupby('m')[['zp','ap']].sum(); w=r.assign(w=pd.to_datetime(r.d).dt.to_period('W')).groupby('w')[['zp','ap']].sum()
out+=['',f"Correlazione profitti chiusi Zoe-Artu (rischio 0,9 / 0,5): mensile {mm.zp.corr(mm.ap):.2f}, settimanale {w.zp.corr(w.ap):.2f}.",
"Nota: nel 2014-26 le due curve condividono il mercato (oro) ma i giorni di perdita grossa non coincidono quasi mai (vedi 'peggior giorno' contro la riga con Artu 0)."]
open('/home/user/GITHUB/report/GOLDENZOE_ARTU_DD_FLOTTANTE_2026-11-30.md','w',encoding='utf-8').write('\n'.join(out)); print('\n'.join(out))
