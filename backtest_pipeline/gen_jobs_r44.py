#!/usr/bin/env python3
"""R44: NasLory v2 (PROP/MEDIO/ALTO) su NASUSD_F_T (storico NY importato, orologio BCM), H1, 1 minuto, deposito 80000.
Finestre: 2013-15 (rialzo), 2018 (calo Q4), 2020-21 (crollo+rialzo), 2022 (calo) = 12 passate; controllo sulla sovrapposizione: MEDIO su NASUSD_T e NASUSD_F_T 2024-01..2026-07 (2 passate) = 14."""
Z = 'UBS_R33_SET.zip'
rows = []
for anno, fine in (('2013', '2016.01.01'), ('2018', '2019.01.01'), ('2020', '2022.01.01'), ('2022', '2023.01.01')):
    for s in ('PROP', 'MEDIO', 'ALTO'):
        rows.append(';'.join(('%s%s' % (s, anno), Z, 'NasLory_%s.set' % s, 'NASUSD_F_T', 'H1', anno, fine, 'R44_%s' % s, '', '1')))
rows.append(';'.join(('CTRLT', Z, 'NasLory_MEDIO.set', 'NASUSD_T', 'H1', '2024', '2026.08.01', 'R44_CTRL', '', '1')))
rows.append(';'.join(('CTRLF', Z, 'NasLory_MEDIO.set', 'NASUSD_F_T', 'H1', '2024', '2026.08.01', 'R44_CTRL', '', '1')))
with open('../report/UBS_NOTTE/JOBS_R44.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
