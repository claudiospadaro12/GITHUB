#!/usr/bin/env python3
"""R22e: varianti NOSTRE di hangsan_JPYc (USDJPY D1, set community 9637059): controllo + 6 varianti congiunte +-20% sui 10 parametri del motore pivot (stessa lista di R19), seed 20261206.
Finestre: W1 1 minuto 2013-2019, W2 1 minuto 2020-2026, T tick reali 2025-01..2026-11, H hold-out 1 minuto 2005-2012. 7 x 4 = 28 passate. Il set e' quello gia nello zip UBS_R22_SET.zip (nessun file nuovo da mettere sul Desktop)."""
import re, random, zipfile
FN = 'R22_04_USDJPY_D1_9637059_hangsan_JPYc.set'
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_TrailSL_Start'}
b = open('/tmp/claude-0/r22set/' + FN, 'rb').read(); t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
P = {}
for l in t.splitlines():
    m = re.match(r'(\w+)\s*=\s*(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|', l.strip())
    if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))
assert set(P) == set(ATT), set(ATT) - set(P)
def snap(k, v, st, step):
    v = st + round((v - st) / step) * step if step else v
    return int(round(v)) if k in INT else round(v, 2)
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
rng = random.Random(20261206); V = []
for j in range(6):
    while True:
        imp = []; ch = 0
        for k, (v, st, step) in P.items():
            nv = snap(k, v * (1 + rng.uniform(-0.2, 0.2)), st, step)
            if nv != (int(round(v)) if k in INT else round(v, 2)): ch += 1
            imp.append(fmt(k, nv))
        if ch >= 6: break
    V.append('|'.join(imp))
W = (('W1', '2013', '2020.01.01', '1'), ('W2', '2020', '2026.11.01', '1'), ('T', '2025', '2026.11.13', '4'), ('H', '2005', '2013.01.01', '1'))
# V5H di R22d (passata mancante per il LiveUpdate di MT5): stessi parametri di R22d V5
import csv as _c
_d5 = [r for r in _c.DictReader(open('../report/UBS_NOTTE/JOBS_R22D.csv', encoding='utf-8'), delimiter=';') if r['job'] == 'V5H'][0]
_prev = [r['imp'] for r in _c.DictReader(open('../report/UBS_NOTTE/JOBS_R22D.csv', encoding='utf-8'), delimiter=';') if r['imp']]
assert all(v not in _prev for v in V), 'variante uguale a una di R22d'
with open('../report/UBS_NOTTE/JOBS_R22E.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n')
    for v in range(1, 7):
        for w, anno, fine, mod in W:
            f.write(';'.join(('N%d%s' % (v, w), 'UBS_R22_SET.zip', FN, 'USDJPY', 'D1', anno, fine, 'R22E_N%d' % v, V[v - 1], mod)) + '\n')
    f.write(';'.join(('D5H', 'UBS_R22_SET.zip', FN, 'USDJPY', 'D1', '2005', '2013.01.01', 'R22E_D5', _d5['imp'], '1')) + '\n')
print('controllo =', {k: P[k][0] for k in P})
for j, imp in enumerate(V, 1): print(' N%d' % j, imp)
