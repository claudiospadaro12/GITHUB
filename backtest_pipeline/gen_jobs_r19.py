#!/usr/bin/env python3
"""R19: varianti NOSTRE del bundle community oro H1: G80388, G80482, G80480 (regola: min(PF 2004-19 a 1 minuto, PF tick 2025-26) di R3, i 3 piu alti). 6 varianti congiunte +-20% su 10 parametri del motore pivot + controllo, finestra A 1 minuto 2004-2019 e B tick 2025-26. Seed fisso."""
import re, random, zipfile, csv
SETS = [('C07_XAUUSD_H1_UBS-XAUUSD-H1-G80388.set', 'G80388'), ('C10_XAUUSD_H1_UBS-XAUUSD-H1-G80482.set', 'G80482'), ('C09_XAUUSD_H1_UBS-XAUUSD-H1-G80480.set', 'G80480')]
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_TrailSL_Start'}
z = zipfile.ZipFile('/tmp/claude-0/-home-user-GITHUB/c2d73886-9ef2-5105-8937-d770bc36d6df/scratchpad/UBS_COMM_SET.zip')
def params(fn):
    b = z.read(fn); t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
    P = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)\s*=\s*(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|', l.strip())
        if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))  # valore, start, passo
    assert set(P) == set(ATT), (fn, set(ATT) - set(P)); return P
def snap(k, v, st, step):
    v = st + round((v - st) / step) * step if step else v
    return int(round(v)) if k in INT else round(v, 2)
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
rng = random.Random(20261203); J = {}; rows = []
for fn, nm in SETS:
    P = params(fn); J[nm] = []
    for j in range(6):
        while True:
            imp = []; ch = 0
            for k, (v, st, step) in P.items():
                nv = snap(k, v * (1 + rng.uniform(-0.2, 0.2)), st, step)
                if nv != (int(round(v)) if k in INT else round(v, 2)): ch += 1
                imp.append(fmt(k, nv))
            if ch >= 6: break
        J[nm].append('|'.join(imp))
with open('../report/UBS_NOTTE/JOBS_R19.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp\n')
    for si, (fn, nm) in enumerate(SETS, 1):
        for suf, anno, fine in (('A', '2004', '2020.01.01'), ('B', '2025', '2026.11.01')):
            f.write(';'.join(('S%d0%s' % (si, suf), 'UBS_COMM_SET.zip', fn, 'XAUUSD', 'H1', anno, fine, 'R19_CTRL_' + nm, '')) + '\n')
            for j, imp in enumerate(J[nm], 1):
                f.write(';'.join(('S%dV%d%s' % (si, j, suf), 'UBS_COMM_SET.zip', fn, 'XAUUSD', 'H1', anno, fine, 'R19_V%d_%s' % (j, nm), imp)) + '\n')
for nm in J:
    print(nm)
    for j, imp in enumerate(J[nm], 1): print(' V%d' % j, imp)
