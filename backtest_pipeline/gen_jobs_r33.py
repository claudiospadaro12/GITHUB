#!/usr/bin/env python3
"""R33: set v2 NasLory (lotti corretti 2,1/4,2/7,0; hard SL 34500, venerdi 20:30) nel tester su NASUSD_T H1, deposito 80000: W 1 minuto 2024.01.01-2026.11.13 (3 passate) e T tick reali 2025.01.01-2026.11.13 (3 passate) = 6."""
Z = 'UBS_R33_SET.zip'
rows = []
for s in ('PROP', 'MEDIO', 'ALTO'):
    rows.append(';'.join(('%sFW' % s, Z, 'NasLory_%s.set' % s, 'NASUSD_T', 'H1', '2024', '2026.11.13', 'R33_%sF' % s, '', '1')))
for s in ('PROP', 'MEDIO', 'ALTO'):
    rows.append(';'.join(('%sFT' % s, Z, 'NasLory_%s.set' % s, 'NASUSD_T', 'H1', '2025', '2026.11.13', 'R33_%sF' % s, '', '4')))
with open('../report/UBS_NOTTE/JOBS_R33.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
