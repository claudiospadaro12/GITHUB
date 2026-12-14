#!/usr/bin/env python3
"""R61: varianti NOSTRE dei 3 set Dow di Sander che passano R60 (US30_1H_Scalp_A, US30_1H_Scalp_D, UBS_US30_Daily_H_P006).
Per ogni set 6 varianti congiunte +-20% (seed 20261214+indice) sui 10 parametri del motore S/R (stessa lista di R19/R22d/R31/R57), CLAMPATE al campo [start, stop] del set (il campo ottimizzatore); >= 5 parametri cambiati per variante.
Finestre come R60: W1 US30F_T 1 minuto 2020-2023, W2 US30F_T 1 minuto 2024-26.11.20, T tick U30USD_T 2025-26.11.13. Controlli = R60 (stesse condizioni, stesso zip).
Uso: python3 gen_jobs_r61.py -> ../report/UBS_NOTTE/JOBS_R61.csv e R61_VARIANTI_2026-12-14.csv"""
import re, random, zipfile, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
Z = 'UBS_R60_SET.zip'
SETS = [('S1', 'US30_1H_Scalp_A', 'H1'), ('S2', 'US30_1H_Scalp_D', 'H1'), ('S3', 'UBS_US30_Daily_H_P006', 'D1')]
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_TrailSL_Start'}
zf = zipfile.ZipFile('../report/UBS_R60_SET.zip')
def load(name):
    b = zf.read(name + '.set')
    t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
    P = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)=(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|([YN])\s*$', l.strip())
        if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(5)))
    assert set(P) == set(ATT), (name, set(ATT) - set(P))
    return P
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
def val(k, v, lo, hi):
    v = min(max(v, lo), hi)
    return int(round(v)) if (k in INT or k.startswith('Exit_')) else round(v, 2)
W = (('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4'))
rows = []; log = []
for si, (sid, fn, tf) in enumerate(SETS):
    P = load(fn); rng = random.Random(20261214 + si)
    V = []
    for j in range(6):
        for _ in range(10000):
            imp = []; ch = 0
            for k in ATT:
                v0, lo, hi = P[k]
                nv = val(k, v0 * (1 + rng.uniform(-0.2, 0.2)), lo, hi)
                if nv != val(k, v0, lo, hi): ch += 1
                imp.append(fmt(k, nv))
            if ch >= 5: break
        else: raise SystemExit('variante impossibile ' + fn)
        V.append('|'.join(imp))
    for v in range(1, 7):
        for w, sym, anno, fine, mod in W:
            rows.append(';'.join(('%sV%d%s' % (sid, v, w), Z, fn + '.set', sym, tf, anno, fine, 'R61_%s_V%d' % (sid, v), V[v - 1], mod)))
    log.append((sid, fn, {k: P[k][0] for k in ATT}, V))
with open('../report/UBS_NOTTE/JOBS_R61.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
with open('../report/UBS_NOTTE/R61_VARIANTI_2026-12-14.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('set;file;variante;parametri\n')
    for sid, fn, P, V in log:
        f.write('%s;%s;V0;%s\n' % (sid, fn, '|'.join('%s=%g' % (k, P[k]) for k in ATT)))
        for j, imp in enumerate(V, 1): f.write('%s;%s;V%d;%s\n' % (sid, fn, j, imp))
print('R61: %d passate' % len(rows))
for sid, fn, P, V in log:
    print(' ', sid, fn, P)
    for j, imp in enumerate(V, 1): print('    V%d' % j, imp)
