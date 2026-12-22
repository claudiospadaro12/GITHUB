#!/usr/bin/env python3
"""R93: varianti NOSTRE di UBS-US30-D1-IU03_Short-1 (unico set che passa R92). 6 varianti congiunte +-20% (seed 20261223) sui 10 parametri del motore S/R, clampate al campo [start, stop] del set, >= 5 cambiati. Finestre come R92: W1 US30F_T 1 minuto 2020-23, W2 US30F_T 2024-26.11.20, T tick U30USD_T 2025-01..2026-11.13, T1 1 minuto stessa finestra. Controlli = R92 (S4W1/W2/T/T1, non rifatti). Usa lo zip UBS_R92_SET.zip gia sul Desktop.
Uso: python3 gen_jobs_r93.py -> ../report/UBS_NOTTE/JOBS_R93.csv e R93_VARIANTI_2026-12-23.csv"""
import re, random, zipfile, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
Z = 'UBS_R92_SET.zip'; FN = 'UBS-US30-D1-IU03_Short-1'
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_TrailSL_Start'}
zf = zipfile.ZipFile('../report/UBS_R92_SET.zip')
b = zf.read(FN + '.set'); t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
P = {}
for l in t.splitlines():
    m = re.match(r'(\w+)=(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|([YN])\s*$', l.strip())
    if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(5)))
assert set(P) == set(ATT), set(ATT) - set(P)
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
def val(k, v, lo, hi):
    v = min(max(v, lo), hi)
    return int(round(v)) if (k in INT or k.startswith('Exit_')) else round(v, 2)
W = (('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4'), ('T1', 'U30USD_T', '2025', '2026.11.13', '1'))
rng = random.Random(20261223); V = []
for j in range(6):
    for _ in range(10000):
        imp = []; ch = 0
        for k in ATT:
            v0, lo, hi = P[k]
            nv = val(k, v0 * (1 + rng.uniform(-0.2, 0.2)), lo, hi)
            if nv != val(k, v0, lo, hi): ch += 1
            imp.append(fmt(k, nv))
        if ch >= 5: break
    else: raise SystemExit('variante impossibile')
    V.append('|'.join(imp))
rows = []
for v in range(1, 7):
    for w, sym, anno, fine, mod in W:
        rows.append(';'.join(('V%d%s' % (v, w), Z, FN + '.set', sym, 'D1', anno, fine, 'R93_V%d' % v, V[v - 1], mod)))
with open('../report/UBS_NOTTE/JOBS_R93.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
with open('../report/UBS_NOTTE/R93_VARIANTI_2026-12-23.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('variante;parametri\n'); f.write('V0;%s\n' % '|'.join('%s=%g' % (k, P[k][0]) for k in ATT))
    for j, imp in enumerate(V, 1): f.write('V%d;%s\n' % (j, imp))
print('R93: %d passate' % len(rows)); print('V0', {k: P[k] for k in ATT})
for j, imp in enumerate(V, 1): print('V%d' % j, imp)
