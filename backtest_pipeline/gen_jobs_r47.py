#!/usr/bin/env python3
"""R47: 5 set del pacchetto di Ba Sa (2o posto novembre) mai misurati: JP225 H1 C01/C11/C15, DE40 M15 Range C03x, EURUSD D1 C16 (BTC escluso: swap FTMO).
Set CONSEGNATI com'e (nessuna variante), unico override = StartLots (JP225 1, DE40 1, EURUSD 0,1: il PF non dipende dal lotto, i set originali sono dimensionati con Risk=123 = max risk per strategy). Deposito 80000 (fissato dal generatore della riga).
Simboli BCM: JP225 -> 225JPY nativo (dal 26/09/2024) e 225JPY_EXT (2019-2020, spread 0, solo relativo); DE40 -> clone D30EUR_T (tick); EURUSD nativo.
DE40 in due versioni di orologio: W = originale, S = RNG_CheckHour/RNG_CloseHour -1 ora (stesso problema di R30: BCM e GMT+1 fisso). Zip: UBS_R47_SET.zip."""
JP = ['JP225_H1_SupRes_C01.set', 'JP225_H1_SupRes_C11.set', 'JP225_H1_SupRes_C15.set']
DE = 'DE40_M15_Range_C03x_p10_pass10.set'; EU = 'EURUSD_Daily_SupRes_C16.set'
Z = 'UBS_R47_SET.zip'; L = []
def add(job, f, sym, tf, anno, fine, mod, imp, g): L.append(';'.join((job, Z, f, sym, tf, anno, fine, g, imp, mod)))
for i, f in enumerate(JP, 1):
    add('J%dA' % i, f, '225JPY', 'H1', '2024', '2026.11.13', '1', 'StartLots=1:d', 'R47_J%d' % i)
    add('J%dT' % i, f, '225JPY', 'H1', '2025', '2026.11.13', '4', 'StartLots=1:d', 'R47_J%d' % i)
    add('J%dX' % i, f, '225JPY_EXT', 'H1', '2019', '2021.01.01', '1', 'StartLots=1:d', 'R47_J%d' % i)
add('DEWA', DE, 'D30EUR_T', 'M15', '2024', '2026.11.13', '1', 'StartLots=1:d', 'R47_DE')
add('DEWT', DE, 'D30EUR_T', 'M15', '2025', '2026.11.13', '4', 'StartLots=1:d', 'R47_DE')
add('DESA', DE, 'D30EUR_T', 'M15', '2024', '2026.11.13', '1', 'StartLots=1:d|RNG_CheckHour=7:i|RNG_CloseHour=18:i', 'R47_DE')
add('DEST', DE, 'D30EUR_T', 'M15', '2025', '2026.11.13', '4', 'StartLots=1:d|RNG_CheckHour=7:i|RNG_CloseHour=18:i', 'R47_DE')
add('E1', EU, 'EURUSD', 'D1', '2004', '2012.01.01', '1', 'StartLots=0.1:d', 'R47_EU')
add('E2', EU, 'EURUSD', 'D1', '2012', '2020.01.01', '1', 'StartLots=0.1:d', 'R47_EU')
add('E3', EU, 'EURUSD', 'D1', '2020', '2026.11.13', '1', 'StartLots=0.1:d', 'R47_EU')
add('ET', EU, 'EURUSD', 'D1', '2025', '2026.11.13', '4', 'StartLots=0.1:d', 'R47_EU')
with open('../report/UBS_NOTTE/JOBS_R47.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); f.write('\n'.join(L) + '\n')
print(len(L), 'job')
