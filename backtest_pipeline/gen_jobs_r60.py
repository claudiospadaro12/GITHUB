#!/usr/bin/env python3
"""R60: 4 set non-oro del portafoglio live di Sander (UBS), cosi come consegnati (0,1 lotti, Risk=0, deposito 100000).
Dow: US30_1H_Scalp_A, US30_1H_Scalp_D, UBS_US30_Daily_H_P006 su US30F_T (1 minuto 2020-23 = W1, 2024-26.11 = W2), U30USD_T (tick 2025-26.11 = T, 1 minuto stessa finestra = T1).
USDJPY H1 SPD (991009): USDJPY BCM 1 minuto 2013-19 (A), 2020-26.11 (B), tick 2025-26.11 (T), 1 minuto 2025-26.11 (T1). 16 passate. Zip dei set: UBS_R60_SET.zip."""
DOW = [('S1', 'US30_1H_Scalp_A.set', 'H1'), ('S2', 'US30_1H_Scalp_D.set', 'H1'), ('S3', 'UBS_US30_Daily_H_P006.set', 'D1')]
WD = [('W1', 'US30F_T', '2020', '2024.01.01', '1'), ('W2', 'US30F_T', '2024', '2026.11.20', '1'), ('T', 'U30USD_T', '2025', '2026.11.13', '4'), ('T1', 'U30USD_T', '2025', '2026.11.13', '1')]
WJ = [('A', 'USDJPY', '2013', '2020.01.01', '1'), ('B', 'USDJPY', '2020', '2026.11.13', '1'), ('T', 'USDJPY', '2025', '2026.11.13', '4'), ('T1', 'USDJPY', '2025', '2026.11.13', '1')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for tag, fn, tf in DOW:
    for w, sym, an, fi, mod in WD:
        out.append(';'.join((tag + w, 'UBS_R60_SET.zip', fn, sym, tf, an, fi, 'R60_' + tag, '', mod)))
for w, sym, an, fi, mod in WJ:
    out.append(';'.join(('S4' + w, 'UBS_R60_SET.zip', 'UBS-USDJPY-H1-SPD-20260903-02.set', sym, 'H1', an, fi, 'R60_S4', '', mod)))
open('../report/UBS_NOTTE/JOBS_R60.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
