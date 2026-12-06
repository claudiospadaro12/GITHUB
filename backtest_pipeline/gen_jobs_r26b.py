#!/usr/bin/env python3
"""R26b: varianti NOSTRE +-20% di C10 e C37 (EURUSD M15 Volatility Breakout di Wim, i 2 set utilizzabili di R26). Per ciascuno 6 varianti congiunte sui 9 parametri continui
(minSize, AtrPeriod, DevFactor, Exit_stop, Exit_limit, Exit_TrailSL_size/Start, Exit_TrailTP_size/Start; VolCandles e VolMaxTrades restano fissi: interi 1-3), seed 20261206/20261207,
>= 5 dei 7 parametri 'attivi' (esclusi i TrailTP, inerti perche il loro start e oltre il TP) cambiati. Finestre: A 1 minuto 2004-11, B 2012-19, C 2020-26, T tick reali 2025-26.
2 set x 6 varianti x 4 finestre = 48 passate. I controlli NON si rifanno (valori di R26). Set in UBS_R26_SET.zip (gia sul Desktop da R26)."""
import re, random
ATT = ['minSize', 'AtrPeriod', 'DevFactor', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start', 'Exit_TrailTP_size', 'Exit_TrailTP_Start']
CORE = ATT[:7]
INT = {'minSize', 'AtrPeriod', 'Exit_TrailSL_Start'}
GRID = {'minSize': 1}   # la griglia di Wim (passo 5, minimo 10) renderebbe C10/C63 inerti: passo 1
def load(s):
    b = open('/tmp/claude-0/r26x/EURUSD_M15_VolBrk_%s.set' % s, 'rb').read(); t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
    P = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)\s*=\s*(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|', l.strip())
        if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))
    assert set(P) == set(ATT), set(ATT) - set(P)
    return P
def snap(k, v, st, step):
    step = GRID.get(k, step); v = st + round((v - st) / step) * step if step else v
    v = max(v, 0.0)
    return int(round(v)) if k in INT else round(v, 2)
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
W = (('A', '2004', '2012.01.01', '1'), ('B', '2012', '2020.01.01', '1'), ('C', '2020', '2026.10.16', '1'), ('T', '2025', '2026.11.13', '4'))
rows = []; info = {}
for si, s in enumerate(['C10', 'C37']):
    P = load(s); rng = random.Random(20261206 + si); V = []
    for j in range(6):
        while True:
            imp = []; ch = 0; vals = {}
            for k, (v, st, step) in P.items():
                nv = snap(k, v * (1 + rng.uniform(-0.2, 0.2)), st, step); vals[k] = nv
                if k in CORE and nv != (int(round(v)) if k in INT else round(v, 2)): ch += 1
                imp.append(fmt(k, nv))
            if ch >= 5 and '|'.join(imp) not in V: break
        V.append('|'.join(imp))
    info[s] = (P, V)
    for j, imp in enumerate(V, 1):
        for w, anno, fine, mod in W:
            rows.append(';'.join(('%sN%d%s' % (s, j, w), 'UBS_R26_SET.zip', 'EURUSD_M15_VolBrk_%s.set' % s, 'EURUSD', 'M15', anno, fine, 'R26B_%sN%d' % (s, j), imp, mod)))
with open('../report/UBS_NOTTE/JOBS_R26B.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
for s, (P, V) in info.items():
    print(s, 'controllo', {k: P[k][0] for k in P})
    for j, imp in enumerate(V, 1): print(' N%d' % j, imp)
