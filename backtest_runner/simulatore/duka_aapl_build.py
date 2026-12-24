#!/usr/bin/env python3
"""Costruisce i CSV M1 di AAPL (Dukascopy, UTC, non aggiustati per gli split) nel formato
atteso da ABTG_ImportM1NY.mq5: Time,Open,High,Low,Close,Volume con l'ora di NEW YORK (con
ora legale USA); l'importer la riporta al server BCM (GMT+1 fisso) = UTC+1.
Split: 4 a 1 il 31/08/2020 (nessun altro split nel periodo 2017-2026) -> prezzi dopo l'ultimo split = valore reale.
Uso: python3 -I duka_tsla_build.py <cartella_csv_dukascopy> <cartella_uscita>"""
import csv, glob, os, sys, datetime as dt, collections

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)

def nth_sunday(y, m, n):
    d = dt.date(y, m, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(days=7 * (n - 1))

def is_dst(d):  # data (UTC) di una barra di sessione USA: ora legale dalla 2a dom. di marzo alla 1a dom. di novembre (esclusa)
    return nth_sunday(d.year, 3, 2) <= d < nth_sunday(d.year, 11, 1)

SPLIT1 = dt.date(2020, 8, 31)   # 4:1 (verificato sui dati: 502,5 -> 131,8 fra il 28/08 e il 01/09/2020)

def factor(d):
    if d < SPLIT1: return 4.0
    return 1.0

rows = []
for f in sorted(glob.glob(os.path.join(src, '*.csv'))):
    for r in csv.DictReader(open(f)):
        t = dt.datetime.fromtimestamp(int(r['timestamp']) / 1000, dt.timezone.utc).replace(tzinfo=None)
        rows.append((t, float(r['open']), float(r['high']), float(r['low']), float(r['close'])))
rows.sort()
byyear = collections.defaultdict(list)
stat = collections.defaultdict(lambda: [1e9, 0, 0])
last = None
for t, o, h, l, c in rows:
    if last is not None and t <= last: continue
    last = t
    fa = factor(t.date())
    o, h, l, c = (round(x / fa, 2) for x in (o, h, l, c))
    if o <= 0 or h < l: continue
    h = max(h, o, c); l = min(l, o, c)
    ny = t - dt.timedelta(hours=4 if is_dst(t.date()) else 5)
    byyear[ny.year].append((ny, o, h, l, c))
    s = stat[ny.year]; s[0] = min(s[0], l); s[1] = max(s[1], h); s[2] += 1
for y, v in sorted(byyear.items()):
    p = os.path.join(out, 'AAPL_M1_%d.csv' % y)
    with open(p, 'w', newline='') as fo:
        fo.write('Time,Open,High,Low,Close,Volume\n')
        for ny, o, h, l, c in v:
            fo.write('%s,%.2f,%.2f,%.2f,%.2f,0\n' % (ny.strftime('%Y.%m.%d %H:%M:%S'), o, h, l, c))
    s = stat[y]
    print('%d: %d barre, prezzo adj %.2f - %.2f, primo %s, ultimo %s' % (y, s[2], s[0], s[1], v[0][0], v[-1][0]))
