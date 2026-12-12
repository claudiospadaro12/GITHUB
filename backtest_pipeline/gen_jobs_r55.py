#!/usr/bin/env python3
"""R55: si puo migliorare Oil14 V04 (petrolio, set TMGM/malek, motore S/R)? Leve UNA ALLA VOLTA: ciascuno dei 10 parametri attivi del motore a -20% e +20% (20 leve; MinDist_orders = 0 e TrailTP = 0 sono inerti, esclusi), screening a 1 minuto 2024.01-2026.11.13 su USOIL (W). Piu: C0W e C0T = controlli rifatti (R51: W 212 op PF 1,58; T 190 op PF 1,40), U0W e U0T = Oil14 INVARIATO sul Brent UKOIL (secondo mercato, stessa finestra). Lotto 0,1, deposito 100000. 24 passate.
I valori sono quelli del set (Oil14_UBS91_RESEARCH_V04_CB223_NOBE, dentro UBS_R34_SET.zip, gia sul Desktop)."""
P = {'ST1_HL_strength_L': (8, 'i'), 'ST1_HL_strength_R': (8, 'i'), 'ST1_countback': (223, 'i'),
     'ST1_MinDist_to_HL': (282.35294118, 'd'), 'ST1_UpDiff': (-70.58823529, 'd'), 'ST1_DownDiff': (-23.52941176, 'd'),
     'Exit_stop': (352.94117647, 'd'), 'Exit_limit': (382.35294118, 'd'), 'Exit_TrailSL_size': (117.64705882, 'd'), 'Exit_TrailSL_Start': (58.82352941, 'd')}
FN = 'XTIUSD_Oil14_UBS91_RESEARCH_V04_CB223_NOBE.set'; Z = 'UBS_R34_SET.zip'
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
def J(job, sym, an, fi, mod, gr, imp=''): out.append(';'.join((job, Z, FN, sym, 'H1', an, fi, gr, imp, mod)))
J('C0W', 'USOIL', '2024', '2026.11.13', '1', 'R55_C0'); J('C0T', 'USOIL', '2025', '2026.11.13', '4', 'R55_C0')
J('U0W', 'UKOIL', '2024', '2026.11.13', '1', 'R55_U0'); J('U0T', 'UKOIL', '2025', '2026.11.13', '4', 'R55_U0')
MAP = []; n = 0
for k, (v, ty) in P.items():
    for d in (-0.2, 0.2):
        nv = v * (1 + d)
        nv = int(round(nv)) if ty == 'i' else round(nv, 4)
        n += 1; lid = 'L%02d' % n; MAP.append((lid, k, d, v, nv))
        J(lid + 'W', 'USOIL', '2024', '2026.11.13', '1', 'R55_' + lid, '%s=%s:%s' % (k, nv, ty))
open('../report/UBS_NOTTE/JOBS_R55.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
open('../report/UBS_NOTTE/LEVE_R55.csv', 'w', encoding='utf-8', newline='\n').write('leva;parametro;delta;controllo;valore\n' + '\n'.join('%s;%s;%+.0f%%;%s;%s' % (a, b, d * 100, c, e) for a, b, d, c, e in MAP) + '\n')
print(len(out) - 1, 'job')
for m in MAP: print(m)
