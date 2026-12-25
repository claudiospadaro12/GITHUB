#!/usr/bin/env python3
"""R110: varianti NOSTRE di P19 (ubs-xti-h1-c-fixedlotMOD02, petrolio USOIL H1, motore S/R), candidato di R109. 6 varianti congiunte +-20% (seed 20261226) sui 10 parametri del motore S/R, clampate al campo del set, >= 5 cambiati. Finestre: T tick 2025-01..2026-11.13 e U 1 minuto stessa finestra su USOIL; piu il set ORIGINALE su UKOIL (Brent) a tick (BKT) e a 1 minuto (BKU) come prova di trasferimento. Controlli su USOIL = R109 (T19, U19, non rifatti). Usa UBS_R109_SET.zip gia sul Desktop.
Uso: python3 gen_jobs_r110.py -> ../report/UBS_NOTTE/JOBS_R110.csv e R110_VARIANTI_2026-12-25.csv"""
import re, random, zipfile, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
Z = 'UBS_R109_SET.zip'; FN = 'P19_ubs-xti-h1-c-fixedlotMOD02'
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'Exit_TrailSL_Start'}
zf = zipfile.ZipFile('../report/UBS_R109_SET.zip')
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
W = (('T', 'USOIL', '2025', '2026.11.13', '4'), ('U', 'USOIL', '2025', '2026.11.13', '1'))
rng = random.Random(20261226); V = []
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
        rows.append(';'.join(('V%d%s' % (v, w), Z, FN + '.set', sym, 'H1', anno, fine, 'R110_V%d' % v, V[v - 1], mod)))
for w, mod in (('T', '4'), ('U', '1')):
    rows.append(';'.join(('BK%s' % w, Z, FN + '.set', 'UKOIL', 'H1', '2025', '2026.11.13', 'R110_BK', '', mod)))
with open('../report/UBS_NOTTE/JOBS_R110.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
with open('../report/UBS_NOTTE/R110_VARIANTI_2026-12-25.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('variante;parametri\n'); f.write('V0;%s\n' % '|'.join('%s=%g' % (k, P[k][0]) for k in ATT))
    for j, imp in enumerate(V, 1): f.write('V%d;%s\n' % (j, imp))
print('R110: %d passate' % len(rows)); print('V0', {k: P[k] for k in ATT})
for j, imp in enumerate(V, 1): print('V%d' % j, imp)
