#!/usr/bin/env python3
"""R115: si puo migliorare GoldReap05 (kp_goldreaper_8005, oro H1)? Leve UNA ALLA VOLTA: 10 parametri del motore S/R a -20% e +20% (20 leve), gli altri al valore del set GoldReap05_MEDIO (venerdi 20:30, hard SL 7950, StartLots 0,36); finestre A 1 minuto 2012-2019 (la debole) e B 1 minuto 2020-2026.10; 2 controlli. 20 x 2 + 2 = 42 passate."""
import re
Z = 'UBS_R115_SET.zip'; FN = 'GoldReap05_MEDIO.set'
t = open('../forward_demo/R37_SET_NOSTRI/GoldReap05_MEDIO.set', 'rb').read().decode('utf-16')
ATT = ['ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_stop', 'Exit_limit', 'Exit_TrailSL_size', 'Exit_TrailSL_Start']
INT = {'ST1_HL_strength_L', 'ST1_HL_strength_R', 'ST1_countback', 'ST1_MinDist_to_HL', 'ST1_UpDiff', 'ST1_DownDiff', 'Exit_TrailSL_Start'}
P = {}
for l in t.splitlines():
    m = re.match(r'(\w+)=(-?[\d.]+)\s*$', l.strip())
    if m and m.group(1) in ATT: P[m.group(1)] = float(m.group(2))
assert set(P) == set(ATT)
W = (('A', '2012', '2020.01.01'), ('B', '2020', '2026.11.01'))
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']; MAP = []
for w, an, fi in W: out.append(';'.join(('C0' + w, Z, FN, 'XAUUSD', 'H1', an, fi, 'R115_C0', '', '1')))
n = 0
for k in ATT:
    for d in (-0.2, 0.2):
        v = P[k] * (1 + d); nv = int(round(v)) if k in INT else round(v, 2)
        n += 1; lid = 'L%02d' % n; MAP.append((lid, k, d, P[k], nv))
        for w, an, fi in W:
            out.append(';'.join(('%s%s' % (lid, w), Z, FN, 'XAUUSD', 'H1', an, fi, 'R115_' + lid, '%s=%s:%s' % (k, nv, 'i' if k in INT else 'd'), '1')))
assert len(out) - 1 == 42
open('../report/UBS_NOTTE/JOBS_R115.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
open('../report/UBS_NOTTE/LEVE_R115.csv', 'w', encoding='utf-8', newline='\n').write('leva;parametro;delta;controllo;valore\n' + '\n'.join('%s;%s;%+.0f%%;%s;%s' % (a, b, d * 100, c, e) for a, b, d, c, e in MAP) + '\n')
print(len(out) - 1, 'job')
for m in MAP: print(m)
