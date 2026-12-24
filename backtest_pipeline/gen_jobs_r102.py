#!/usr/bin/env python3
"""R102: varianti NOSTRE di B27 (ustec h1 basa-2-7702, Nasdaq H1, motore S/R) e V3h (US30_VOL_M15_h, Dow M15, motore volatility), i due set promossi da R100 con regola scritta prima. 6 varianti congiunte +-20% per set (seed 20261224 / 20261225), parametri attivi del motore, clampate al campo del set, >= 5 cambiati.
Uso: python3 gen_jobs_r102.py -> ../report/UBS_NOTTE/JOBS_R102.csv e R102_VARIANTI_2026-12-24.csv"""
import re, random, zipfile, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
zf = zipfile.ZipFile('../report/UBS_R100_SET.zip')
SETS = {
 'B27': dict(f='B27.set', att=['ST1_HL_strength_L','ST1_HL_strength_R','ST1_countback','ST1_MinDist_to_HL','ST1_UpDiff','ST1_DownDiff','Exit_stop','Exit_limit','Exit_TrailSL_size','Exit_TrailSL_Start'],
             W=(('M','NASUSD_T','H1','2024','2026.11.13','1'),('T','NASUSD_T','H1','2025','2026.11.13','4'),('X','NASUSD_F_T','H1','2020','2024.01.01','1')), seed=20261224),
 'V3h': dict(f='V3h.set', att=['minSize','AtrPeriod','DevFactor','Exit_stop','Exit_limit','Exit_TrailSL_size','Exit_TrailSL_Start'],
             W=(('M','U30USD_T','M15','2024','2026.11.13','1'),('T','U30USD_T','M15','2025','2026.11.13','4'),('W1','US30F_T','M15','2020','2024.01.01','1')), seed=20261225)}
INT = {'ST1_HL_strength_L','ST1_HL_strength_R','ST1_countback','ST1_MinDist_to_HL','ST1_UpDiff','ST1_DownDiff','Exit_TrailSL_Start','minSize','AtrPeriod'}
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
def val(k, v, lo, hi):
    v = min(max(v, lo), hi)
    if k in INT or k.startswith('Exit_'): return int(round(v))
    return round(v, 1)
rows = []; VAR = []
for s, c in SETS.items():
    b = zf.read(c['f']); t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
    P = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)=(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|([YN])\s*$', l.strip())
        if m and m.group(1) in c['att']: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(5)))
    assert set(P) == set(c['att']), (s, set(c['att']) - set(P))
    rng = random.Random(c['seed']); V = []
    for j in range(6):
        for _ in range(10000):
            imp = []; ch = 0
            for k in c['att']:
                v0, lo, hi = P[k]
                nv = val(k, v0 * (1 + rng.uniform(-0.2, 0.2)), min(lo, hi), max(lo, hi))
                if nv != val(k, v0, min(lo, hi), max(lo, hi)): ch += 1
                imp.append(fmt(k, nv))
            if ch >= 5: break
        else: raise SystemExit('variante impossibile')
        V.append('|'.join(imp))
    for v in range(1, 7):
        for w, sym, tf, anno, fine, mod in c['W']:
            rows.append(';'.join(('%sV%d%s' % (s, v, w), 'UBS_R100_SET.zip', c['f'], sym, tf, anno, fine, 'R102_%s_V%d' % (s, v), V[v-1], mod)))
    w, sym, tf, anno, fine, mod = c['W'][2]
    rows.append(';'.join(('%sV0%s' % (s, w), 'UBS_R100_SET.zip', c['f'], sym, tf, anno, fine, 'R102_%s_V0' % s, '', mod)))
    VAR.append('%s;V0;%s' % (s, '|'.join('%s=%g' % (k, P[k][0]) for k in c['att'])))
    for j, imp in enumerate(V, 1): VAR.append('%s;V%d;%s' % (s, j, imp))
with open('../report/UBS_NOTTE/JOBS_R102.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
with open('../report/UBS_NOTTE/R102_VARIANTI_2026-12-24.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('set;variante;parametri\n'); f.write('\n'.join(VAR) + '\n')
print('R102: %d passate' % len(rows)); print('\n'.join(VAR))
