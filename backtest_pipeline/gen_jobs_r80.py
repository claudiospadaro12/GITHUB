#!/usr/bin/env python3
"""R80: ScalpTommy MEDIO_F, plateau del break-even: Exit_BE_start 1750/2000/2250/2500/3000/4000 x 3 finestre = 18 passate, deposito 80000."""
Z = 'UBS_R78_SET.zip'; rows = []
for tag, v in (('B175', 1750), ('B20', 2000), ('B225', 2250), ('B25', 2500), ('B30', 3000), ('B40', 4000)):
    for w, sym, anno, fine, mod in (('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4')):
        rows.append(';'.join((tag + w, Z, 'ScalpTommy_MEDIO_F.set', sym, 'H1', anno, fine, 'R80_' + tag, 'Exit_BE_start=%d:i' % v, mod)))
with open('../report/UBS_NOTTE/JOBS_R80.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
