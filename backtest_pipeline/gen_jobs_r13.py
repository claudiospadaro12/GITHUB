#!/usr/bin/env python3
"""R13: 6 varianti congiunte +-20% del set US30_VOL_M15_g (Wim) + controllo, a tick 2025-26 e hold-out 2024. Seed fisso. Valori e passi dal set DowRaptor_g.set."""
import re, random
b = open('../forward_demo/DowRaptor_g.set', 'rb').read()
t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8', 'replace')
ATT = ['minSize', 'AtrPeriod', 'DevFactor', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'AtrPeriod'}
P = {}
for l in t.splitlines():
    m = re.match(r'(\w+)=(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|Y$', l.strip())
    if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(4)), float(m.group(5)), float(m.group(3)))  # valore, passo, massimo, minimo-start
# nel set: 'valore||start||passo||max||Y' -> campo2=start(min-iniziale), campo3=passo, campo4=max
P = {}
for l in t.splitlines():
    m = re.match(r'(\w+)=(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|Y$', l.strip())
    if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(4)), float(m.group(5)))
assert set(P) == set(ATT), P.keys()
def snap(k, v, step, hi):
    v = round(v / step) * step; v = min(max(v, step), hi)
    return int(round(v)) if k in INT else round(v, 4)
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
rng = random.Random(20261202); rows = []
for win, (anno, fine, suf) in {'A': ('2025', '2026.11.13', 'A'), 'H': ('2024', '2025.01.01', 'H')}.items():
    rows.append(('DG0' + suf, 'g_CONTROLLO', ''))
J = []
for j in range(1, 7):
    while True:
        imp = []; ch = 0
        for k, (v, step, hi) in P.items():
            nv = snap(k, v * (1 + rng.uniform(-0.2, 0.2)), step, hi)
            if nv != (int(round(v)) if k in INT else round(v, 4)): ch += 1
            imp.append(fmt(k, nv))
        if ch >= 5: break
    J.append('|'.join(imp))
with open('../report/UBS_NOTTE/JOBS_R13.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp\n')
    for suf, anno, fine in (('A', '2025', '2026.11.13'), ('H', '2024', '2025.01.01')):
        f.write(';'.join(('DG0' + suf, 'UBS_LIBPACK_VOL_M15.zip', 'US30_VOL_M15_g.set', 'U30USD_T', 'M15', anno, fine, 'R13_CTRL_g', '')) + '\n')
        for j, imp in enumerate(J, 1):
            f.write(';'.join(('DGJ%d%s' % (j, suf), 'UBS_LIBPACK_VOL_M15.zip', 'US30_VOL_M15_g.set', 'U30USD_T', 'M15', anno, fine, 'R13_JOINT_%d' % j, imp)) + '\n')
print(P)
for j, imp in enumerate(J, 1): print(j, imp)
