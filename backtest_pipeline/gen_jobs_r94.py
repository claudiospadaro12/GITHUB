#!/usr/bin/env python3
"""R94: DowMax (IU03_Short-1 V1 di R93, Dow D1 solo short) nel tester, deposito 80000, lotti dei set. 5 set x 3 finestre = 15 passate.
W1 US30F_T 1 minuto 2020-01..2023-12, W2 US30F_T 1 minuto 2024-01..2026-11-20, T tick reali U30USD_T 2025-01..2026-11-13."""
Z = 'UBS_R94_SET.zip'; rows = []
for j in ('PROP_F', 'MEDIO_F', 'ALTO_F', 'MEDIO_H', 'MEDIO_N'):
    t = j.replace('_', '')
    for w, sym, anno, fine, mod in (('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4')):
        rows.append(';'.join((t + w, Z, 'DowMax_%s.set' % j, sym, 'D1', anno, fine, 'R94_' + j, '', mod)))
with open('../report/UBS_NOTTE/JOBS_R94.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
