#!/usr/bin/env python3
"""R54: conferma STORICA della leva ST1_HL_strength_R su US100_4 (USTEC H1, pacchetto TMGM) sul clone NASUSD_F_T (storico NY importato, orologio BCM), 1 minuto, lotto 0,1, deposito 100000.
Valori: 26 (controllo), 21 (leva di R50), 23 (punto di mezzo). Finestre: 2013-15, 2018, 2020-21, 2022 = 12 passate; piu 4 passate di validita sulla sovrapposizione 2024.01-2026.08 (26 e 21 su NASUSD_T e su NASUSD_F_T) = 16."""
Z = 'UBS_R34_SET.zip'; FN = 'NAS100_US100_4.set'
VAL = {26: '', 21: 'ST1_HL_strength_R=21:i', 23: 'ST1_HL_strength_R=23:i'}
WIN = [('2013', '2016.01.01'), ('2018', '2019.01.01'), ('2020', '2022.01.01'), ('2022', '2023.01.01')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for v, imp in VAL.items():
    for an, fi in WIN:
        out.append(';'.join(('R%d_%s' % (v, an), Z, FN, 'NASUSD_F_T', 'H1', an, fi, 'R54_R%d' % v, imp, '1')))
for v in (26, 21):
    for sym, t in (('NASUSD_T', 'T'), ('NASUSD_F_T', 'F')):
        out.append(';'.join(('G%d%s' % (v, t), Z, FN, sym, 'H1', '2024', '2026.08.01', 'R54_G%d' % v, VAL[v], '1')))
open('../report/UBS_NOTTE/JOBS_R54.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
