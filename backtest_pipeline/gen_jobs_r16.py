#!/usr/bin/env python3
"""R16: per i set Dow a, b, c (Wim): controllo + 6 varianti congiunte +-20% sui 7 parametri attivi (TrailTP inerte: start > limite). Seed fisso. Finestre: W1 US30F_T 1 min 2020-2023, W2 US30F_T 1 min 2024-2026, T tick U30USD_T 2025-01..2026-11-13."""
import re, random
LIB = '/tmp/claude-0/libpack/runs/lib-col-20261103-133948/candidates/'
ATT = ['minSize', 'AtrPeriod', 'DevFactor', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'AtrPeriod'}
def params(s):
    t = open(LIB + 'US30_VOL_M15_%s.set' % s, 'rb').read().decode('utf-16'); P = {}
    for l in t.splitlines():
        m = re.match(r'(\w+)=(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|(-?[\d.]+)\|\|Y$', l.strip())
        if m and m.group(1) in ATT: P[m.group(1)] = (float(m.group(2)), float(m.group(4)), float(m.group(5)))
    assert list(P) == ATT, (s, list(P)); return P
def snap(k, v, step, hi):
    v = round(v / step) * step; v = min(max(v, step), hi)
    return int(round(v)) if k in INT else round(v, 4)
def fmt(k, v): return '%s=%s:%s' % (k, ('%d' % v) if k in INT else ('%g' % v), 'i' if k in INT else 'd')
rng = random.Random(20261203)
WIN = [('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']; VAR = {}
for s in 'abc':
    P = params(s); J = []
    for j in range(1, 7):
        while True:
            imp = []; ch = 0
            for k, (v, step, hi) in P.items():
                nv = snap(k, v * (1 + rng.uniform(-0.2, 0.2)), step, hi)
                if nv != (int(round(v)) if k in INT else round(v, 4)): ch += 1
                imp.append(fmt(k, nv))
            if ch >= 5: break
        J.append('|'.join(imp))
    VAR[s] = J
    for j in range(0, 7):
        imp = '' if j == 0 else J[j - 1]
        for w, sym, an, fi, mod in WIN:
            out.append(';'.join(('%s%d%s' % (s.upper(), j, w), 'UBS_LIBPACK_VOL_M15.zip', 'US30_VOL_M15_%s.set' % s, sym, 'M15', an, fi, 'R16_%s_%s' % (s.upper(), 'CTRL' if j == 0 else 'V%d' % j), imp, mod)))
open('../report/UBS_NOTTE/JOBS_R16.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
for s in 'abc':
    print(s, params(s))
    for j, imp in enumerate(VAR[s], 1): print(' V%d' % j, imp)
