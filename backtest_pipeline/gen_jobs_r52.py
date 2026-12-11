#!/usr/bin/env python3
"""R52: 4 set Bitcoin del pacchetto TMGM (UBS_R34_SET.zip) su BTCUSD FTMO importato (BTCUSD_F_T con swap -30% annuo, BTCUSD_F0_T swap 0), SOLO 1 minuto.
Finestre (data fine esclusa): X1 2022.01.01-2024.01.01, X2 2024.01.01-2026.11.21, X3 2022.01.01-2026.11.21 con swap, Z 2022.01.01-2026.11.21 senza swap (BTCUSD_F0_T), X4 2018.01.01-2022.01.01 (informativa: nei dati il weekend manca quasi del tutto fino a settembre 2021). La finestra parte sempre il 1 gennaio dell'anno (limite del tester script).
0,1 lotti, deposito 100000, ForceSymbol imposto. 4 set x 5 finestre = 20 passate."""
SETS = [('B1', 'BTCUSD_BTC_Reaper_Aggr_5.set', 'H1'), ('B2', 'BTCUSD_H1_H.set', 'H1'), ('B3', 'BTCUSD_ScalpCLike_1H_A.set', 'H1'), ('B4', 'BTCUSD_ScalpCLike_4H_A.set', 'H4')]
WIN = [('X1', '2022', '2024.01.01', 'BTCUSD_F_T'), ('X2', '2024', '2026.11.21', 'BTCUSD_F_T'), ('X3', '2022', '2026.11.21', 'BTCUSD_F_T'), ('Z', '2022', '2026.11.21', 'BTCUSD_F0_T'), ('X4', '2018', '2022.01.01', 'BTCUSD_F_T')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for tag, fn, tf in SETS:
    for w, an, fi, sym in WIN:
        out.append(';'.join((tag + w, 'UBS_R34_SET.zip', fn, sym, tf, an, fi, 'R52_' + tag, '', '1')))
open('../report/UBS_NOTTE/JOBS_R52.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
