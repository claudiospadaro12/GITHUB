#!/usr/bin/env python3
"""R36: NasLory v2 (PROP/MEDIO/ALTO) su NASUSD_EXT_T H1, deposito 80000, 1 minuto: 2022 (Nasdaq in forte calo) e 2018 (ribasso del 4 trimestre) = 6 passate."""
Z = 'UBS_R33_SET.zip'
rows = []
for anno, fine in (('2022', '2023.01.01'), ('2018', '2019.01.01')):
    for s in ('PROP', 'MEDIO', 'ALTO'):
        rows.append(';'.join(('%s%s' % (s, anno), Z, 'NasLory_%s.set' % s, 'NASUSD_EXT_T', 'H1', anno, fine, 'R36_%s' % s, '', '1')))
with open('../report/UBS_NOTTE/JOBS_R36.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
