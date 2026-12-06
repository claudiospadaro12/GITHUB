#!/usr/bin/env python3
"""YenZoe: quante posizioni dei set (R27 MEDIO_F, 1 minuto BCM) erano aperte nei giorni di festa al momento dell'azione di ABTG_FestiviGuard.
Uso: python3 yenzoe_festivi_esposizione.py <cartella estratta R27>/   (ora BCM = GMT+1 fisso; FTMO = BCM +1 h con ora solare USA, +2 h con ora legale USA)"""
import glob, re, sys, datetime as dt
sys.path.insert(0, 'backtest_pipeline')
from gen_calendario_festivi import rules
B = sys.argv[1]
row = re.compile(r'<td>(\d{4}\.\d\d\.\d\d \d\d:\d\d:\d\d)</td><td>\d+</td><td>[A-Z0-9]+</td><td>(buy|sell)</td><td>(in|out)</td>')
def us_dst(d):  # seconda domenica di marzo -> prima domenica di novembre (approssimazione: su date, non su ore)
    m2 = dt.date(d.year, 3, 8); m2 += dt.timedelta((6 - m2.weekday()) % 7)
    n1 = dt.date(d.year, 11, 1); n1 += dt.timedelta((6 - n1.weekday()) % 7)
    return m2 <= d < n1
tot = {}
for w in ('W1', 'W2'):
    h = glob.glob(B + 'UBSR27_MEDIOF%s_*/*/report/*.htm' % w)[0]
    t = open(h, 'rb').read().decode('utf-16'); ins = []; trades = []
    for m in row.finditer(t):
        ts, ty, io = m.groups(); T = dt.datetime.strptime(ts, '%Y.%m.%d %H:%M:%S')
        if io == 'in': ins.append((T, ty))
        elif ins: a = ins.pop(0); trades.append((a[0], T, a[1]))
    y0, y1 = (2013, 2019) if w == 'W1' else (2020, 2026)
    ev = {}
    for y in range(y0, y1 + 1):
        for d, (hh, nota) in rules(y).items():
            if d.weekday() < 5: ev[d] = (hh, nota)
    print('==', w, 'operazioni', len(trades), 'giorni di festa', len(ev))
    for d in sorted(ev):
        hh, nota = ev[d]; off = 2 if us_dst(d) else 1
        az = dt.datetime(d.year, d.month, d.day, int(hh[:2]), int(hh[3:])) - dt.timedelta(hours=off)  # azione in ora BCM
        ap = [(a, b, ty) for a, b, ty in trades if a <= az < b]
        tutti = d.month == 12 or nota.startswith('Giovedi prima')
        if ap: print('%s %-28s azione FTMO %s = BCM %s  APERTE %d  %s' % (d, nota, hh, az.strftime('%H:%M'), len(ap), 'TUTTI' if tutti else 'ORO (forex non toccato)'), [(a.strftime('%m-%d %H:%M'), b.strftime('%m-%d %H:%M')) for a, b, _ in ap][:3])
    tot[w] = (len(trades), sum(1 for d in ev for _ in [0] if any(a <= dt.datetime(d.year, d.month, d.day, int(ev[d][0][:2]), int(ev[d][0][3:])) - dt.timedelta(hours=2 if us_dst(d) else 1) < b for a, b, _ in trades)))
print(tot)
