#!/usr/bin/env python3
"""R17: leve una alla volta sui Dow a e c (Wim): ciascuno dei 7 parametri attivi a -20% e +20% (agganciato al passo), gli altri al valore del controllo. Finestre: W1 US30F_T 1 minuto 2020-2023 e T tick U30USD_T 2025-01..2026-11-13. I controlli sono quelli di R16 (A0, C0)."""
import re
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
WIN = [('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']; MAP = []
for s in 'ac':
    P = params(s); n = 0
    for k, (v, step, hi) in P.items():
        base = int(round(v)) if k in INT else round(v, 4)
        for d in (-0.2, 0.2):
            nv = snap(k, v * (1 + d), step, hi); n += 1; lid = '%s%02d' % (s.upper(), n)
            MAP.append((lid, s, k, d, base, nv))
            for w, sym, an, fi, mod in WIN:
                out.append(';'.join(('%s%s' % (lid, w), 'UBS_LIBPACK_VOL_M15.zip', 'US30_VOL_M15_%s.set' % s, sym, 'M15', an, fi, 'R17_%s_%s' % (s.upper(), lid), fmt(k, nv), mod)))
open('../report/UBS_NOTTE/JOBS_R17.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
open('../report/UBS_NOTTE/LEVE_R17.csv', 'w', encoding='utf-8', newline='\n').write('leva;set;parametro;delta;controllo;valore\n' + '\n'.join('%s;%s;%s;%+.0f%%;%s;%s' % (a, b, c, d * 100, e, f) for a, b, c, d, e, f in MAP) + '\n')
print(len(out) - 1, 'job'); inerti = [m for m in MAP if m[4] == m[5]]; print('leve inerti (valore = controllo):', inerti)
for m in MAP: print(m)
