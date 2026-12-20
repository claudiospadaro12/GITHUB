"""R82: PF/operazioni/netto/DD e slippage di ingresso (punti) per passata, 4 set x 4 ritardi.
Uso: python3 -I backtest_pipeline/ubs_r82_parse.py <cartella_estratta_con_slash/>"""
import glob, re, sys, statistics as st
B = sys.argv[1]; PRE = 'UBSR82'
def num(x): return float(x.replace(' ', '').replace('\xa0', '').replace('%', ''))
deal = re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>(in|out)</td><td>([\d.]+)</td><td>([\d.]+)</td><td>(\d+)</td>')
orde = re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>(\d+)</td><td>[A-Za-z0-9_.]+</td><td>(buy stop|sell stop)</td><td colspan="2">([\d.]+) / ([\d.]+)</td><td>([\d.]+)</td>')
REF = {'Y': ('YenZoe', 35, 2.14), 'D': ('DowCla', 103, 2.00), 'N': ('NasLory', 158, 1.25), 'T': ('ScalpTommy', 273, 1.47)}
EX = {'0': '0', '250': '250', '1000': '1000', 'R': 'casuale'}
res = {}
print(f"{'job':7s} {'set':11s} {'ritardo':>8s} {'op':>4s} {'PF':>6s} {'netto':>9s} {'DDeq%':>6s} {'slip n':>6s} {'medio':>7s} {'mediana':>8s} {'max':>6s}")
for d in sorted(glob.glob(B + PRE + '_*')):
    tag = re.match(PRE + r'_([A-Za-z0-9]+)_', d.split('/')[-1]).group(1)
    hs = glob.glob(d + '/**/*.htm', recursive=True)
    if not hs: continue
    t = open(hs[0], 'rb').read().decode('utf-16'); s = re.sub(r'<[^>]+>', '|', t); s = re.sub(r'[\s|]*\|[\s|]*', '|', s)
    g = lambda k: re.search(re.escape(k) + r'[^|]*\|([^|]*)\|', s).group(1)
    pf = num(g('Fattore di Profitto')); n = int(g('Numero di Operazioni di Trading Totali')); net = num(g('Profitto Totale Netto'))
    ddr = g('Equità Drawdown Massima'); dd = num(ddr.split('(')[1].replace(')', '')) if '(' in ddr else 0
    ordp = {oid: (ty, float(px)) for ts, oid, ty, v, v2, px in orde.findall(t)}
    sl = []
    for ts, ty, io, vol, price, oid in deal.findall(t):
        if io == 'in' and oid in ordp:
            o = ordp[oid]; sl.append((float(price) - o[1]) * (1 if o[0].startswith('buy') else -1))
    k, e = tag[0], tag[1:]
    res[tag] = (pf, n)
    print(f"{tag:7s} {REF[k][0]:11s} {EX[e]:>8s} {n:4d} {pf:6.2f} {net:9.0f} {dd:6.2f} {len(sl):6d} {st.mean(sl) if sl else 0:7.3f} {st.median(sl) if sl else 0:8.3f} {max(sl) if sl else 0:6.2f}")
print()
for k, (nm, rn, rpf) in REF.items():
    if k + '0' in res:
        pf0, n0 = res[k + '0']
        c1 = abs(n0 - rn) <= max(0.03 * rn, 1) and abs(pf0 - rpf) <= (0.15 if k == 'Y' else 0.05)
        print(f"{nm}: controllo {n0} op PF {pf0:.2f} contro {rn} / {rpf:.2f} -> C1 {'OK' if c1 else 'KO'}; " + ', '.join(f"{e}: {res[k+e][0]/pf0*100-100:+.0f}%" for e in ('250', '1000', 'R') if k + e in res))
