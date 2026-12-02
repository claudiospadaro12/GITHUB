"""Stress degli stop virtuali Daytrade Pro (R11): costo extra per operazione in pips (slippage uscita+ingresso), PF e netto. Dai report del tester a tick (uscite al livello SL esatto)."""
import re,glob,numpy as np,pandas as pd,sys
def num(x): return float(x.replace(' ','').replace('\xa0',''))
def deals(h):
    t=open(h,'rb').read().decode('utf-16','replace')
    rows=[re.findall(r'<td[^>]*>([^<]*)</td>',r) for r in re.findall(r'<tr[^>]*>(?:<td[^>]*>[^<]*</td>)+</tr>',t)]
    dd=[r for r in rows if len(r)>=12 and re.match(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d',r[0]) and r[3] in('buy','sell')]
    out=[];ap={'buy':[],'sell':[]}
    for r in dd:
        ts=pd.Timestamp(r[0].replace('.','-',2))
        if r[4]=='in': ap[r[3]].append((ts,num(r[6])))
        else:
            l='sell' if r[3]=='buy' else 'buy'
            if ap[l]:
                a,pa=ap[l].pop(0); out.append((a,ts,l,pa,num(r[6]),num(r[10])+num(r[8])+num(r[9]),r[12] if len(r)>12 else ''))
    return pd.DataFrame(out,columns=['t_in','t_out','lato','p_in','p_out','pl','cmt'])
L=['# Stress degli stop virtuali, Daytrade Pro R11 (02/12/2026)','Script `backtest_runner/simulatore/dtp_stress_stop.py`. Dai report a tick R11 (0,1 lotti, EUR). Nel tester il 96% (EURUSD V2) / 86% (USDJPY V3) delle uscite avviene al livello SL a meno di 0,3 pips (esecuzione perfetta). Stress: costo extra per operazione (slippage ingresso+uscita) di S pips, applicato a TUTTE le operazioni; valore del pip ricavato dal rapporto profitto/pips delle operazioni (EUR a 0,1 lotti).','']
for k,nome in (('QEJ2B','EURUSD V2'),('QEJ3B','EURUSD V3'),('QEJ4B','EURUSD V4'),('QUJ3B','USDJPY V3'),('QUJ5B','USDJPY V5')):
    d=deals(glob.glob('/tmp/claude-0/r11/UBSR11_%s_*/**/report/*.htm'%k,recursive=True)[0])
    pip=0.0001 if k[1]=='E' else 0.01
    d['pips']=np.where(d.lato=='buy',d.p_out-d.p_in,d.p_in-d.p_out)/pip
    big=d[d.pips.abs()>10]; vp=float(np.median(big.pl/big.pips))
    d['wk']=[any(x.weekday()>=5 for x in pd.date_range(a.normalize(),b.normalize())) for a,b in zip(d.t_in,d.t_out)]
    L.append('## %s: %d operazioni, valore pip %.2f EUR, %.0f%% attraversano il weekend, durata mediana %.0f ore'%(nome,len(d),vp,100*d.wk.mean(),((d.t_out-d.t_in).dt.total_seconds()/3600).median()))
    L.append('| Costo extra per operazione (pips) | PF | Netto EUR | Operazioni in perdita |'); L.append('|---|---|---|---|')
    for S in (0,0.5,1,2,3,5):
        p=d.pl-S*vp; g=p[p>0].sum(); l=-p[p<0].sum()
        L.append('| %s | %.2f | %.0f | %d/%d |'%(S,g/l if l>0 else float('inf'),p.sum(),(p<0).sum(),len(p)))
    # pareggio: S che porta PF a 1,15 e a 1,0
    f=lambda S:(lambda p:(p[p>0].sum()/max(-p[p<0].sum(),1e-9)))(d.pl-S*vp)
    s1=next((S for S in np.arange(0,30,0.1) if f(S)<1.15),None); s0=next((S for S in np.arange(0,30,0.1) if f(S)<1.0),None)
    L.append('PF scende sotto 1,15 a %s pips extra per operazione, sotto 1,0 a %s pips.'%(round(s1,1) if s1 is not None else '>30',round(s0,1) if s0 is not None else '>30')); L.append('')
L+=['**Lettura:** vedi la sezione conclusioni nel messaggio; limiti: lo stress e uniforme (uno slippage vero e concentrato su gap, news e weekend), non include la disconnessione dell\'EA ne il rifiuto di ordini; nessuna misura con stop veri nel tester finche non gira R12.']
open('/home/user/GITHUB/report/DTP_STRESS_STOP_VIRTUALI_2026-12-02.md','w').write('\n'.join(L)); print('\n'.join(L))
