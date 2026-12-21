#!/usr/bin/env python3
"""R88: 6 set non-oro mai misurati (EURUSD_i M15, USDJPY_H1_SL30 H1, GER40_VT_S5 x 2 orologi, US500 U5W10 M15, XT207 H2, XTO06 H1) cosi come consegnati
(Risk=0, StartLots=0,1, deposito 100000). 18 passate: EURUSD/USDJPY A 1 minuto 2013-19, B 2020-26.11, T tick 2025-26, T1 1 minuto 2025-26; DE40, US500, petrolio: M 1 minuto 2024-26, T tick 2025-26."""
Z = 'UBS_R88_SET.zip'; rows = []
def add(job, f, sym, tf, anno, fine, mod): rows.append(';'.join((job, Z, f, sym, tf, anno, fine, 'R88_' + job.rstrip('0123456789').rstrip('ABMT') , '', mod)))
for tag, f, sym, tf in (('EU', 'EURUSD_i.set', 'EURUSD', 'M15'), ('UJ', 'USDJPY_H1_SL30.set', 'USDJPY', 'H1')):
    add(tag + 'A', f, sym, tf, '2013', '2020.01.01', '1'); add(tag + 'B', f, sym, tf, '2020', '2026.11.13', '1')
    add(tag + 'T', f, sym, tf, '2025', '2026.11.13', '4'); add(tag + 'T1', f, sym, tf, '2025', '2026.11.13', '1')
for v in ('A', 'B'):
    f = 'GER40_VT_S5_%s.set' % v
    add('DE' + v + 'M', f, 'D30EUR_T', 'M15', '2024', '2026.11.13', '1'); add('DE' + v + 'T', f, 'D30EUR_T', 'M15', '2025', '2026.11.13', '4')
add('USM', 'US500_M15_U5W10.set', 'SPXUSD_T', 'M15', '2024', '2026.11.13', '1'); add('UST', 'US500_M15_U5W10.set', 'SPXUSD_T', 'M15', '2025', '2026.11.13', '4')
add('X2M', 'XTI_H2_XT207.set', 'USOIL', 'H1', '2024', '2026.11.13', '1'); add('X2T', 'XTI_H2_XT207.set', 'USOIL', 'H1', '2025', '2026.11.13', '4')
add('X6M', 'XTI_H1_XTO06.set', 'USOIL', 'H1', '2024', '2026.11.13', '1'); add('X6T', 'XTI_H1_XTO06.set', 'USOIL', 'H1', '2025', '2026.11.13', '4')
assert len(rows) == 18
with open('../report/UBS_NOTTE/JOBS_R88.csv', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n'); fh.write('\n'.join(rows) + '\n')
print(len(rows), 'passate')
