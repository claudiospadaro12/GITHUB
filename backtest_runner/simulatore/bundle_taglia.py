"""Bundle community oro H1 (10 set, R3): cosa succede alla taglia vista su Telegram (0,42 lotti per set a ~3.700 su un conto da 15.000).
Legge i report R3 (A = 1 minuto 2004-2019, B = tick 2025-26, lotto 0,1 di test) e ricalcola: DD sul chiuso, peggior giorno, posizioni aperte insieme e perdita se TUTTE le posizioni aperte vanno allo stop nello stesso momento."""
import re,glob,sys,numpy as np,pandas as pd
def num(s):
    s=s.replace(' ','').replace('\xa0','').replace(',','.')
    try: return float(s)
    except: return 0.0
def rep(job):
    h=glob.glob(f'/tmp/claude-0/r3x/UBSR3_{job}_*/*/report/*.htm')[0]
    t=open(h,'rb').read().decode('utf-16')
    rows=[re.findall(r'<td[^>]*>([^<]*)</td>',r) for r in re.findall(r'<tr[^>]*>(?:<td[^>]*>[^<]*</td>)+</tr>',t)]
    ts=re.compile(r'\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d')
    orders={r[1]:r for r in rows if len(r)==11 and ts.match(r[0])}
    deals=[r for r in rows if len(r)==13 and ts.match(r[0]) and r[3] in('buy','sell')]
    openp={}; out=[]
    for r in deals:
        T=pd.Timestamp(r[0].replace('.','-',2))
        if r[4]=='in':
            o=orders.get(r[7]); sl=num(o[6]) if o else 0.0
            openp.setdefault(r[3],[]).append(dict(t0=T,side=r[3],vol=num(r[5]),px=num(r[6]),sl=sl))
        else:
            lato='sell' if r[3]=='buy' else 'buy'
            if openp.get(lato):
                p=openp[lato].pop(0); p['t1']=T; p['pl']=num(r[10])+num(r[8])+num(r[9]); out.append(p)
    return out
W={'A':'2004-2019 (1 minuto)','B':'2025-26 (tick)'}
names={'RC01':'G50449','RC02':'G50455','RC03':'G50482','RC04':'G50561','RC05':'G50601','RC06':'G80381','RC07':'G80388','RC08':'G80449','RC09':'G80480','RC10':'G80482'}
DATA={w:{n:rep(j+w) for j,n in names.items()} for w in 'AB'}
# lotto di riferimento a ~3.700: volume mediano dei trade B con prezzo 3.650-3.800
v=[p['vol'] for s in DATA['B'].values() for p in s if 3650<=p['px']<=3800]
v0=float(np.median(v)) if v else float('nan'); print('trade B vicino a 3700:',len(v),'volume mediano nel test',v0)
if not v:
    px=[p['px'] for s in DATA['B'].values() for p in s]; print('prezzo max B',max(px)); sys.exit()
def analizza(w,sets,k,conto):
    tr=[p for n in sets for p in DATA[w][n]]
    d=pd.DataFrame(tr); d['pl']*=k; d['rs']=(d['px']-d['sl']).abs()*d['vol']*100*k
    d['day']=d['t1'].dt.normalize()
    day=d.groupby('day')['pl'].sum()
    idx=pd.date_range(day.index.min(),day.index.max()); x=day.reindex(idx,fill_value=0.0).values
    c=np.cumsum(x); pk=np.maximum.accumulate(np.concatenate([[0],c]))[1:]; dd=float((pk-c).max())
    # posizioni aperte insieme
    ev=[(r.t0,1,r.rs) for r in d.itertuples()]+[(r.t1,-1,r.rs) for r in d.itertuples()]
    ev.sort(key=lambda e:(e[0],e[1])); n=0; rs=0.0; mn=0; mr=0.0
    for t,s,r in ev:
        n+=s; rs+=s*r; mn=max(mn,n); mr=max(mr,rs)
    return dict(ops=len(d),netto=float(x.sum()),dd=dd,dd_pct=100*dd/conto,peggior_giorno=float(x.min()),pg_pct=100*float(x.min())/conto,max_aperte=mn,stop_insieme=mr,stop_pct=100*mr/conto)
def f0(x): return f"{x:,.0f}".replace(',','.')
def riga(etich,r): return f"| {etich} | {r['ops']} | {f0(r['netto'])} | {f0(r['dd'])} ({r['dd_pct']:.0f}%) | {f0(r['peggior_giorno'])} ({r['pg_pct']:.0f}%) | {r['max_aperte']} | {f0(r['stop_insieme'])} ({r['stop_pct']:.0f}%) |"
out=['# Bundle community oro H1 (10 set) alla taglia vista su Telegram, conto 15.000 (03/12/2026)','',f'Metodo: report R3 (lotto di test 0,1; volume mediano nel test vicino a 3.700 = {v0:.2f}); i lotti del set scalano col prezzo, quindi si scala il profitto di k = lotto desiderato / {v0:.2f}. DD sul saldo CHIUSO, "stop insieme" = perdita se TUTTE le posizioni aperte nello stesso momento vanno allo stop (da S/L degli ordini).','']
for w in 'AB':
    out+=[f'## Finestra {W[w]}','','| Taglia per set a 3.700 | Operazioni | Netto | DD chiuso | Peggior giorno | Max posizioni insieme | Stop tutte insieme |','|---|---|---|---|---|---|---|']
    for lot in (0.10,0.21,0.42):
        k=lot/v0
        out.append(riga(f'10 set a {lot:.2f} lotti (k={k:.2f})',analizza(w,list(names.values()),k,15000.0)))
    for s in ('G80388','G80381','G80482'):
        out.append(riga(f'solo {s} a 0,42 lotti',analizza(w,[s],0.42/v0,15000.0)))
    out.append('')
open('/home/user/GITHUB/report/BUNDLE_TAGLIA_15K_2026-12-03.md','w').write('\n'.join(out)); print('\n'.join(out))
