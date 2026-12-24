#!/usr/bin/env python3
"""R103: LoryDaq (B27 Nasdaq H1) nel tester, deposito 80000. 12 passate: W 1 minuto 2024-26 (5), T tick 2025-26 (4), X NASUSD_F_T 2020-23 (3)."""
Z = 'UBS_R103_SET.zip'; rows = []
def add(job, f, sym, anno, fine, mod, g): rows.append(';'.join((job, Z, 'LoryDaq_%s.set' % f, sym, 'H1', anno, fine, 'R103_' + g, '', mod)))
for f in ('PROP_F', 'MEDIO_F', 'ALTO_F', 'MEDIO_H', 'MEDIO_F21'): add(f.replace('_', '') + 'W', f, 'NASUSD_T', '2024', '2026.11.13', '1', f)
for f in ('PROP_F', 'MEDIO_F', 'ALTO_F', 'MEDIO_H'): add(f.replace('_', '') + 'T', f, 'NASUSD_T', '2025', '2026.11.13', '4', f)
for f in ('PROP_F', 'MEDIO_F', 'ALTO_F'): add(f.replace('_', '') + 'X', f, 'NASUSD_F_T', '2020', '2024.01.01', '1', f)
with open('report/UBS_NOTTE/JOBS_R103.csv', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); fh.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
