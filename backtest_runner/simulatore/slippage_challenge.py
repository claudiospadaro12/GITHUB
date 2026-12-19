"""Slippage ordini stop/SL/TP sul ReportHistory FTMO (sola lettura). Uso: python3 slippage_challenge.py <xlsx>"""
import sys, warnings, statistics as st, collections
warnings.filterwarnings("ignore")
import openpyxl
rows = list(openpyxl.load_workbook(sys.argv[1], data_only=True).active.iter_rows(values_only=True))
def sect(name):
    i = next(k for k, r in enumerate(rows) if r[0] == name); return i
ip, io, ia = sect('Posizioni'), sect('Ordini'), sect('Affari')
pos = [r for r in rows[ip+2:io] if isinstance(r[1], int)]
ords = {r[1]: r for r in rows[io+2:ia] if isinstance(r[1], int)}
deals = [r for r in rows[ia+2:] if isinstance(r[1], int)]
CONTR = {'XAUUSD':100,'USDJPY':100000,'US30.cash':1,'US100.cash':1,'TSLA':1}
# fattore valuta -> EUR per simbolo, dal profitto reale
fac = {}
for p in pos:
    s=p[2]; v=float(p[4]); d=1 if p[3]=='buy' else -1
    raw=(p[9]-p[5])*d*v*CONTR.get(s,1)
    if abs(raw)>5 and s in CONTR: fac.setdefault(s,[]).append(p[12]/raw)
fac={s:st.median(v) for s,v in fac.items()}
# deal 'in' e 'out' per posizione
din = {d[7]: d for d in deals if d[4]=='in'}      # ordine -> deal in
dout = {d[7]: d for d in deals if d[4]=='out'}    # ordine -> deal out
# EA = commento dell'ordine di apertura (ticket posizione = ticket ordine)
def ea(t):
    o=ords.get(t); c=(o[11] if o else None) or 'MANUALE/SENZA COMMENTO'
    return c.replace(' Buy','').replace(' Sell','')
out=[]
for p in pos:
    t=p[1]; s=p[2]; v=float(p[4]); d=1 if p[3]=='buy' else -1; f=fac.get(s)
    o=ords.get(t)
    # ENTRATA a stop
    if o and 'stop' in o[3] and o[9]=='filled':
        fill=din[t][6]; px=o[5]
        adv=(fill-px)*d   # >0 sfavorevole
        out.append(('ENTRY_STOP',ea(t),s,p[0],px,fill,adv,adv*v*CONTR[s]*f if f else None))
# USCITE su ordini sl/tp
for oid,dd in dout.items():
    o=ords.get(oid)
    if not o or not o[11] or not o[11].startswith('['): continue
    kind=o[11][1:3]; lvl=o[5]; fill=dd[6]; v=float(dd[5]); s=dd[2]
    d_close=1 if dd[3]=='sell' else -1       # chiusura sell = posizione long
    # sfavorevole per SL se fill peggiore del livello; per TP se peggiore
    adv=(lvl-fill)*(1 if d_close==1 else -1)   # long: livello>fill = sfavorevole
    # trova EA: posizione con stessa uscita
    pp=[p for p in pos if p[2]==s and p[8]==dd[0] and abs(float(p[4])-v)<1e-9]
    e=ea(pp[0][1]) if pp else '?'
    out.append((('EXIT_'+kind.upper()),e,s,dd[0],lvl,fill,adv,adv*v*CONTR[s]*fac[s] if s in fac else None))
import csv
w=csv.writer(open('slippage_challenge_dati.csv','w',newline='')); w.writerow(['tipo','EA','simbolo','ora','livello','fill','slippage_sfav_prezzo','slippage_sfav_EUR'])
for r in out: w.writerow(r)
print('fattori EUR per unita quote:',{k:round(v,4) for k,v in fac.items()})
def summ(tipo):
    sel=[r for r in out if r[0]==tipo and r[7] is not None]
    if not sel: return
    tot=sum(r[7] for r in sel); n=len(sel); zero=sum(1 for r in sel if abs(r[6])<1e-9)
    print(f'\n{tipo}: n={n}, a livello esatto={zero}, somma sfav={tot:.1f} EUR (sfavorevole>0)')
    per=collections.defaultdict(list)
    for r in sel: per[r[1]].append(r)
    for e,l in sorted(per.items(), key=lambda x:-sum(r[7] for r in x[1])):
        print(f'  {e:26s} n={len(l):2d} somma={sum(r[7] for r in l):8.1f} EUR  medio={st.mean(r[7] for r in l):7.1f}  peggiore={max(r[7] for r in l):7.1f}')
for t in ('ENTRY_STOP','EXIT_SL','EXIT_TP'): summ(t)
print('\nDETTAGLIO ENTRY_STOP / EXIT_SL con |slip|>0:')
for r in out:
    if r[0] in('ENTRY_STOP','EXIT_SL','EXIT_TP') and r[7] is not None and abs(r[6])>1e-9:
        print(f'{r[0]:10s} {r[1]:22s} {r[2]:10s} {str(r[3])[5:16]} lvl {r[4]} fill {r[5]} slip {r[6]:+.3f} = {r[7]:+.1f} EUR')
