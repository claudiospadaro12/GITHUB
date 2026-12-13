#!/usr/bin/env python3
"""R56: completamento dei blocchi storici A (2004-2011) e B (2012-2019), 1 minuto, XAUUSD H1, per i 4 set oro DEL PACCHETTO TMGM (UBS_R34_SET.zip) che in R34C non coincidevano con le misure precedenti. Lotto 0,1, deposito 100000. 8 passate."""
Z = 'UBS_R34_SET.zip'
SETS = [('S1', 'XAUUSD_G80388.set'), ('S2', 'XAUUSD_G80482.set'), ('S3', 'XAUUSD_G50561.set'), ('S4', 'XAUUSD_Zairex_MT5_longterm_O.set')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for s, f in SETS:
    gr = 'R56_' + f.replace('.set', '')
    out.append(';'.join((s + 'A', Z, f, 'XAUUSD', 'H1', '2004', '2012.01.01', gr, '', '1')))
    out.append(';'.join((s + 'B', Z, f, 'XAUUSD', 'H1', '2012', '2020.01.01', gr, '', '1')))
open('../report/UBS_NOTTE/JOBS_R56.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
