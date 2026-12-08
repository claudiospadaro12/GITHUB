#!/usr/bin/env python3
"""R40 YenZoe: python3 ubs_r40_parse.py <cartella_estratta_con_slash>/ -> per ogni variante e finestra PF, op, DD e ingressi in comune con il controllo (5 min / 1 h)."""
import glob, re, sys, datetime as dt, csv
B = sys.argv[1]
def num(x): return float(x.replace(' ', '').replace('\xa0', '').replace('%', ''))
rxe = re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>in</td>')
def rd(job):
    d = glob.glob(B + 'UBSR40_%s_*' % job)
    if not d: return None
    h = glob.glob(d[0] + '/*/report/*.htm')
    if not h: return None
    t = open(h[0], 'rb').read().decode('utf-16'); s = re.sub(r'<[^>]+>', '|', t); s = re.sub(r'[\s|]*\|[\s|]*', '|', s)
    g = lambda k: re.search(re.escape(k) + r'\|([^|]*)\|', s).group(1)
    ent = [(dt.datetime.strptime(a, '%Y.%m.%d %H:%M:%S'), b) for a, b in rxe.findall(t)]
    return dict(pf=num(g('Fattore di Profitto:')), op=int(g('Numero di Operazioni di Trading Totali:')), netto=num(g('Profitto Totale Netto:')),
                dd=num(g('Equità Drawdown Massima:').split('(')[1].rstrip(')')), qual=g('Qualità dello Storico:'), ent=ent)
def ov(a, b, tol):
    return (100.0 * sum(any(db == da and abs((tb - ta).total_seconds()) <= tol for tb, db in b) for ta, da in a) / len(a)) if a else float('nan')
V = {r['variante']: r['descrizione'] for r in csv.DictReader(open('/tmp/claude-0/-home-user-GITHUB/c2d73886-9ef2-5105-8937-d770bc36d6df/scratchpad/g1/YenZoe_MEDIO__VARIANTI.csv'), delimiter=';')}
rows = []
for w in ('W1', 'W2'):
    c = rd('Y0' + w); assert c, 'manca il controllo ' + w
    print('\n%s controllo V0: PF %.2f, %d op, DD %.2f%%, netto %.0f, qualita %s' % (w, c['pf'], c['op'], c['dd'], c['netto'], c['qual']))
    print('%-4s %-58s %6s %5s %6s | %8s %8s %8s' % ('var', 'descrizione', 'PF', 'op', 'DD%', 'comuni5m', 'comuni1h', 'orig.ritr'))
    for i in range(1, 10):
        r = rd('Y%d%s' % (i, w))
        if not r: print('V%d manca' % i); continue
        o5 = ov(r['ent'], c['ent'], 300); o60 = ov(r['ent'], c['ent'], 3600); inv = ov(c['ent'], r['ent'], 300)
        print('V%-3d %-58s %6.2f %5d %6.2f | %7.0f%% %7.0f%% %7.0f%%' % (i, V['V%d' % i][:58], r['pf'], r['op'], r['dd'], o5, o60, inv))
        rows.append((w, i, r['pf'], r['op'], r['dd'], r['netto'], o5, o60, inv))
print('\nESITO (unica: <=30%% ingressi comuni 5 min E PF>=1,20 con >=60 op, in ENTRAMBE le finestre)')
for i in range(1, 10):
    a = [x for x in rows if x[1] == i]
    if len(a) < 2: continue
    ok = all(x[6] <= 30 and x[2] >= 1.20 and x[3] >= 60 for x in a)
    print('V%d: %s' % (i, 'UNICA+PF' if ok else 'no') + ' | ' + ' ; '.join('%s PF %.2f op %d comuni %.0f%%' % (x[0], x[2], x[3], x[6]) for x in a))
with open('/home/user/GITHUB/report/UBS_NOTTE/RISULTATI_R40_2026-12-08.csv', 'w', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['finestra', 'variante', 'pf', 'op', 'dd', 'netto', 'comuni5m', 'comuni1h', 'orig_ritrovati5m'])
    for x in rows: w.writerow(x)
