#!/usr/bin/env python3
"""R18: plateau di AtrPeriod sul Dow a (Wim): valori 33, 36, 39, 42, 45 (controllo 49 = R16), altri parametri al valore del controllo. Finestre: W1 US30F_T 1 minuto 2020-2023, W2 US30F_T 1 minuto 2024-2026, T tick U30USD_T 2025-01..2026-11-13."""
WIN = [('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for v in (33, 36, 39, 42, 45):
    for w, sym, an, fi, mod in WIN:
        out.append(';'.join(('A%d%s' % (v, w), 'UBS_LIBPACK_VOL_M15.zip', 'US30_VOL_M15_a.set', sym, 'M15', an, fi, 'R18_A_AT%d' % v, 'AtrPeriod=%d:i' % v, mod)))
open('../report/UBS_NOTTE/JOBS_R18.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
