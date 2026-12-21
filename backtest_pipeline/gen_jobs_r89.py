#!/usr/bin/env python3
"""R89: EURUSD_i (Volatility Breakout M15, set di Wim del pacchetto V9.8_5) SECONDO GIRO dopo R88 (A 1,26 / B 1,83 / tick 2,10 su 39 op, 56-62% weekend).
Sul set: controllo (rifatto solo a tick, C0T), 6 varianti congiunte +-20% sui 10 parametri attivi (minSize, AtrPeriod, DevFactor, Exit_stop, Exit_limit, Exit_TrailSL_size, Exit_TrailSL_Start,
Exit_TrailTP_size, Exit_TrailTP_Start, Exit_BE_start), clampate al campo [start, stop] del set, seed 20261221, >= 5 parametri cambiati; piu la versione F (venerdi 20:30 BCM: UseTradingTimeZones/KillPending/KillOpen true).
Finestre come R88: A 1 minuto 2013-19, B 1 minuto 2020-26.11.13, T tick 2025-26.11.13. 6x3 + F x3 + C0T = 22 passate.
Uso: python3 gen_jobs_r89.py -> ../report/UBS_NOTTE/JOBS_R89.csv, R89_VARIANTI_2026-12-21.csv e ../report/UBS_R89_SET.zip"""
import re, random, zipfile, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = zipfile.ZipFile('../report/UBS_R88_SET.zip'); raw = src.read('EURUSD_i.set')
t = raw.decode('utf-16')
ATT = ['minSize', 'AtrPeriod', 'DevFactor', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start', 'Exit_TrailTP_size', 'Exit_TrailTP_Start', 'Exit_BE_start']
INT = set(ATT) - {'DevFactor'}
P = {}
for l in t.splitlines():
    m = re.match(r'(\w+)=(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|([YN])\s*$', l.strip())
    if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(5)))
assert set(P) == set(ATT), set(ATT) - set(P)
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
def val(k, v, lo, hi):
    v = min(max(v, lo), hi)
    return int(round(v)) if k in INT else round(v, 1)
rng = random.Random(20261221); V = []
for j in range(6):
    for _ in range(10000):
        imp = []; ch = 0
        for k in ATT:
            v0, lo, hi = P[k]; nv = val(k, v0 * (1 + rng.uniform(-0.2, 0.2)), lo, hi)
            if nv != val(k, v0, lo, hi): ch += 1
            imp.append(fmt(k, nv))
        if ch >= 5: break
    else: raise SystemExit('variante impossibile')
    V.append('|'.join(imp))
# versione F: venerdi 20:30
def setv(x, k, v):
    n = len(re.findall(r'(?m)^%s=' % re.escape(k), x)); assert n == 1, (k, n)
    return re.sub(r'(?m)^(%s=)[^|\r\n]*' % re.escape(k), lambda m: m.group(1) + v, x)
tf = t
for k in ('UseTradingTimeZones', 'KillPending', 'KillOpen'): tf = setv(tf, k, 'true')
tf = setv(tf, 'FridayEnd', '20:30')
zp = '../report/UBS_R89_SET.zip'
if os.path.exists(zp): os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as zo:
    zo.writestr('EURUSD_i.set', raw)
    zo.writestr('EURUSD_i_F.set', b'\xff\xfe' + tf.encode('utf-16-le') if not raw.startswith(b'\xff\xfe') else raw[:0] + b'\xff\xfe' + tf.lstrip('\ufeff').encode('utf-16-le'))
W = (('A', '2013', '2020.01.01', '1'), ('B', '2020', '2026.11.13', '1'), ('T', '2025', '2026.11.13', '4'))
Z = 'UBS_R89_SET.zip'; rows = []
rows.append(';'.join(('C0T', Z, 'EURUSD_i.set', 'EURUSD', 'M15', '2025', '2026.11.13', 'R89_C0', '', '4')))
for w, a, f, m in W: rows.append(';'.join(('F%s' % w, Z, 'EURUSD_i_F.set', 'EURUSD', 'M15', a, f, 'R89_F', '', m)))
for v in range(1, 7):
    for w, a, f, m in W: rows.append(';'.join(('V%d%s' % (v, w), Z, 'EURUSD_i.set', 'EURUSD', 'M15', a, f, 'R89_V%d' % v, V[v - 1], m)))
assert len(rows) == 22
open('../report/UBS_NOTTE/JOBS_R89.csv', 'w', encoding='utf-8', newline='\n').write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n' + '\n'.join(rows) + '\n')
with open('../report/UBS_NOTTE/R89_VARIANTI_2026-12-21.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('variante;parametri\nV0;' + '|'.join('%s=%g' % (k, P[k][0]) for k in ATT) + '\n')
    for j, v in enumerate(V, 1): f.write('V%d;%s\n' % (j, v))
print('R89', len(rows), 'passate'); print({k: P[k] for k in ATT})
for j, v in enumerate(V, 1): print('V%d' % j, v)
