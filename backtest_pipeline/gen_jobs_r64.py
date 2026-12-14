#!/usr/bin/env python3
"""R64: 7 set di indici USA non-oro di Wim mai misurati (pacchetto V9.8), cosi come consegnati (Risk=0, 0,1 lotti, deposito 100000).
USTEC_M15_e (ORB Master, finestre orarie in ora broker) in due versioni W (originale) e S (-1 ora); gli altri 6 senza finestre orarie (UseTradingTimeZones=false).
Simboli: NASUSD_T (Nasdaq), SPXUSD_T (S&P). Per ogni versione: 1 minuto 2024.01.01-2026.11.13 (M) e tick reali 2025.01.01-2026.11.13 (T). 8 versioni x 2 = 16 passate. Zip: UBS_R64_SET.zip."""
SETS = [('NVD', 'NAS_VOL_M15_D.set', 'NASUSD_T', 'M15'), ('NVE', 'NAS_VOL_M15_E.set', 'NASUSD_T', 'M15'),
        ('V5g', 'VolUS500_g.set', 'SPXUSD_T', 'M15'), ('U5d', 'US500d.set', 'SPXUSD_T', 'H1'),
        ('U1', 'US100_1.set', 'NASUSD_T', 'H1'), ('U2', 'US100_2.set', 'NASUSD_T', 'H1'),
        ('UEW', 'USTEC_M15_e_W.set', 'NASUSD_T', 'M15'), ('UES', 'USTEC_M15_e_S.set', 'NASUSD_T', 'M15')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for k, fn, sym, tf in SETS:
    out.append(';'.join((k + 'M', 'UBS_R64_SET.zip', fn, sym, tf, '2024', '2026.11.13', 'R64_' + k, '', '1')))
    out.append(';'.join((k + 'T', 'UBS_R64_SET.zip', fn, sym, tf, '2025', '2026.11.13', 'R64_' + k + '_T', '', '4')))
open('../report/UBS_NOTTE/JOBS_R64.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
