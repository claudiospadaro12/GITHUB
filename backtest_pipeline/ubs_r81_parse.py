"""R81: PF/operazioni/netto/DD e slippage di ingresso (prezzo di fill del deal in - prezzo dell'ordine stop) per passata.
Uso: python3 ubs_r81_parse.py <cartella_estratta_con_slash/> [prefisso=UBSR81]  (report .htm UTF-16 in <prefisso>_<tag>_*/**/*.htm)"""
import glob, re, sys, statistics as st
B = sys.argv[1]; PRE = sys.argv[2] if len(sys.argv) > 2 else 'UBSR81'
def num(x): return float(x.replace(' ', '').replace('\xa0', '').replace('%', ''))
deal = re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td><td>(-?[\d. ]+)</td>')
orde = re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy stop|sell stop)</td><td colspan="2">([\d.]+) / ([\d.]+)</td><td>([\d.]+)</td>')
REF = {'E': (175, 2.67), 'S': (202, 2.56)}
print(f"{'job':6s} {'n':>4s} {'PF':>6s} {'netto':>9s} {'DDeq%':>6s} {'slip n':>6s} {'slip medio':>10s} {'mediana':>8s} {'max':>6s} {'somma EUR*':>10s}")
for d in sorted(glob.glob(B + PRE + '_*')):
    tag = re.match(PRE + r'_([A-Za-z0-9]+)_', d.split('/')[-1]).group(1)
    hs = glob.glob(d + '/**/*.htm', recursive=True)
    if not hs: continue
    t = open(hs[0], 'rb').read().decode('utf-16'); s = re.sub(r'<[^>]+>', '|', t); s = re.sub(r'[\s|]*\|[\s|]*', '|', s)
    g = lambda k: re.search(re.escape(k) + r'[^|]*\|([^|]*)\|', s).group(1)
    pf = num(g('Fattore di Profitto')); n = int(g('Numero di Operazioni di Trading Totali')); net = num(g('Profitto Totale Netto'))
    dd = num(g('Equità Drawdown Massima').split('(')[1].replace(')', '')) if '(' in g('Equità Drawdown Massima') else 0
    ordp = {}
    for ts, oid, ty, v, v2, px in orde.findall(t): ordp[oid] = (ty, float(px))
    sl = []; cost = 0.0
    for ts, ty, io, vol, price, oid, c, sw, p in deal.findall(t):
        if io == 'in' and oid in ordp:
            o = ordp[oid]; d_ = 1 if o[0].startswith('buy') else -1
            adv = (float(price) - o[1]) * d_; sl.append(adv); cost += adv * float(vol) * 100 * 0.93
    print(f"{tag:6s} {n:4d} {pf:6.2f} {net:9.0f} {dd:6.2f} {len(sl):6d} {st.mean(sl) if sl else 0:10.3f} {st.median(sl) if sl else 0:8.3f} {max(sl) if sl else 0:6.2f} {cost:10.0f}")
print('* slippage di ingresso = prezzo del deal in meno prezzo dell ordine stop (positivo = peggiore), costo = x volume x 100 x 0,93 (oro, EUR approssimati)')
print('Riferimenti controllo: E0 175 op PF 2,67; S0 202 op PF 2,56')
