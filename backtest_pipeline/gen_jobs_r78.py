#!/usr/bin/env python3
"""R78: ScalpTommy MEDIO_F, controllo C0 + Exit_BE_start 500/1000/1500/2000 x 3 finestre = 15 passate, deposito 80000."""
Z = 'UBS_R78_SET.zip'; rows = []
for tag, imp in (('C0', ''), ('B5', 'Exit_BE_start=500:i'), ('B10', 'Exit_BE_start=1000:i'), ('B15', 'Exit_BE_start=1500:i'), ('B20', 'Exit_BE_start=2000:i')):
    for w, sym, anno, fine, mod in (('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4')):
        rows.append(';'.join((tag + w, Z, 'ScalpTommy_MEDIO_F.set', sym, 'H1', anno, fine, 'R78_' + tag, imp, mod)))
with open('../report/UBS_NOTTE/JOBS_R78.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
