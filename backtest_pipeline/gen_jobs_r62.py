#!/usr/bin/env python3
"""R62: ScalpTommy (US30_1H_Scalp_D V5) nel tester, deposito 80000, lotti dei set. 5 set x 3 finestre = 15 passate.
W1 US30F_T 1 minuto 2020-01..2023-12, W2 US30F_T 1 minuto 2024-01..2026-11-20, T tick reali U30USD_T 2025-01..2026-11-13."""
Z = 'UBS_R62_SET.zip'; rows = []
for j in ('PROP_F', 'MEDIO_F', 'ALTO_F', 'MEDIO_H', 'MEDIO_N'):
    t = j.replace('_', '')
    for w, sym, anno, fine, mod in (('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4')):
        rows.append(';'.join((t + w, Z, 'ScalpTommy_%s.set' % j, sym, 'H1', anno, fine, 'R62_' + j, '', mod)))
with open('../report/UBS_NOTTE/JOBS_R62.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
