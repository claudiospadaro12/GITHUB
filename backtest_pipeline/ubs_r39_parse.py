#!/usr/bin/env python3
"""R39 pilota NasLory: python3 ubs_r39_parse.py <cartella_estratta_con_slash>  -> PF, operazioni, DD e SOVRAPPOSIZIONE degli ingressi con il controllo (V0).
Sovrapposizione = quota degli ingressi della variante che hanno un ingresso del controllo nella stessa direzione entro 5 minuti (e entro 1 ora); in senso inverso: quota degli ingressi del controllo ritrovati nella variante."""
import glob, re, sys, datetime as dt, csv
B = sys.argv[1]
def num(x): return float(x.replace(' ', '').replace('\xa0', '').replace('%', ''))
rxe = re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Za-z0-9_.]+</td><td>(buy|sell)</td><td>in</td>')
def rd(job):
    d = glob.glob(B + 'UBSR39_%s_*' % job)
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
V = {r['variante']: r['descrizione'] for r in csv.DictReader(open('report/UBS_NOTTE/R39_VARIANTI_2026-12-07.csv'), delimiter=';')}
c = rd('N0W'); assert c, 'manca il controllo N0W'
print('controllo V0: PF %.2f, %d op, DD %.2f%%, qualita %s' % (c['pf'], c['op'], c['dd'], c['qual']))
print('%-4s %-62s %6s %5s %6s | %8s %8s | %s' % ('var', 'descrizione', 'PF', 'op', 'DD%', 'comuni5m', 'comuni1h', 'esito'))
rows = []
for i in range(1, 13):
    r = rd('N%dW' % i)
    if not r: print('V%-3d manca' % i); continue
    o5 = ov(r['ent'], c['ent'], 300); o60 = ov(r['ent'], c['ent'], 3600); inv5 = ov(c['ent'], r['ent'], 300)
    ok_pf = r['pf'] >= 1.20 and r['op'] >= 100; ok_ov = o5 <= 30
    es = ('UNICA+PF' if ok_pf and ok_ov else 'UNICA, PF NO' if ok_ov else 'PF OK, NON unica' if ok_pf else 'ne unica ne PF')
    print('V%-3d %-62s %6.2f %5d %6.2f | %7.0f%% %7.0f%% | %s (controllo ritrovato %.0f%%)' % (i, V['V%d' % i][:62], r['pf'], r['op'], r['dd'], o5, o60, es, inv5))
    rows.append((i, r['pf'], r['op'], r['dd'], o5, o60, es))
print('\nUNICA+PF (PF >= 1,20 con >= 100 op e ingressi comuni entro 5 min <= 30%%): %d su %d' % (sum(r[6] == 'UNICA+PF' for r in rows), len(rows)))
