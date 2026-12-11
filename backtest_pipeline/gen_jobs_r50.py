#!/usr/bin/env python3
"""R50: si puo migliorare US100_4 (USTEC H1, set di malek/Wim, pacchetto TMGM)? Leve UNA ALLA VOLTA: ciascuno degli 11 parametri del motore S/R a -20% e +20% (arrotondato), gli altri al valore del controllo.
Finestre come R34B: W 1 minuto 2024.01.01-2026.11.13 e T tick reali 2025.01.01-2026.11.13 su NASUSD_T; lotto 0,1, deposito 100000. Controlli rifatti (C0W, C0T) per verificare la riproduzione di R34B (W 157 op PF 1,43; T 136 op PF 1,13).
Il set e NAS100_US100_4.set dentro UBS_R34_SET.zip (gia sul Desktop dopo R34). 11 x 2 leve x 2 finestre + 2 controlli = 46 passate."""
import re
b = open('/tmp/claude-0/r50set/NAS100_US100_4.set', 'rb').read(); t = b.decode('utf-16')
ATT = [('ST1_HL_strength_L', 1), ('ST1_HL_strength_R', 1), ('ST1_countback', 1), ('ST1_MinDist_to_HL', 10), ('ST1_UpDiff', 10), ('ST1_DownDiff', 10), ('MinDist_orders', 10), ('Exit_stop', 100), ('Exit_limit', 100), ('Exit_TrailSL_size', 100), ('Exit_TrailSL_Start', 100)]
P = {}
for l in t.splitlines():
    m = re.match(r'(\w+)=(-?[\d.]+)$', l.strip())
    if m and m.group(1) in dict(ATT): P[m.group(1)] = float(m.group(2))
assert set(P) == {a for a, _ in ATT}, set(P)
WIN = [('W', '2024', '2026.11.13', '1'), ('T', '2025', '2026.11.13', '4')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']; MAP = []
FN = 'NAS100_US100_4.set'
for w, an, fi, mod in WIN: out.append(';'.join(('C0' + w, 'UBS_R34_SET.zip', FN, 'NASUSD_T', 'H1', an, fi, 'R50_C0', '', mod)))
n = 0
for k, q in ATT:
    v = P[k]
    for d in (-0.2, 0.2):
        nv = int(round(v * (1 + d) / q) * q) if q > 1 or True else int(round(v * (1 + d)))
        if q == 1: nv = int(round(v * (1 + d)))
        n += 1; lid = 'L%02d' % n; MAP.append((lid, k, d, int(v), nv))
        for w, an, fi, mod in WIN:
            out.append(';'.join(('%s%s' % (lid, w), 'UBS_R34_SET.zip', FN, 'NASUSD_T', 'H1', an, fi, 'R50_%s' % lid, '%s=%d:i' % (k, nv), mod)))
open('../report/UBS_NOTTE/JOBS_R50.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
open('../report/UBS_NOTTE/LEVE_R50.csv', 'w', encoding='utf-8', newline='\n').write('leva;parametro;delta;controllo;valore\n' + '\n'.join('%s;%s;%+.0f%%;%s;%s' % (a, b_, d * 100, c, e) for a, b_, d, c, e in MAP) + '\n')
print(len(out) - 1, 'job')
for m in MAP: print(m)
