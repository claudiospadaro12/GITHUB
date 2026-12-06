#!/usr/bin/env python3
"""R26: 6 set EURUSD M15 Volatility Breakout di Wim (C10 C20 C35 C37 C55 C63, UBS Optimizer 15/10/2026, pacchetto 'new EURUSD VolBreakout') cosi come consegnati
(nessuna variante: prima si misura la replica). Finestre: D 1 minuto 2025-01..2026-11 e T tick reali stessa finestra (rapporto tick/1 minuto), C 1 minuto 2020-2026,
B 1 minuto 2012-2019, A 1 minuto 2004-2011. 6 x 5 = 30 passate. Lotto 0,1, Risk=0, deposito 100000. Set in UBS_R26_SET.zip (6 file, NON nel repo: sono di Wim)."""
SETS = ['C10', 'C20', 'C35', 'C37', 'C55', 'C63']
W = (('T', '2025', '2026.11.13', '4'), ('D', '2025', '2026.11.13', '1'), ('C', '2020', '2026.10.16', '1'), ('B', '2012', '2020.01.01', '1'), ('A', '2004', '2012.01.01', '1'))
with open('../report/UBS_NOTTE/JOBS_R26.csv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod\n')
    for w, anno, fine, mod in W:
        for s in SETS:
            f.write(';'.join(('%s%s' % (s, w), 'UBS_R26_SET.zip', 'EURUSD_M15_VolBrk_%s.set' % s, 'EURUSD', 'M15', anno, fine, 'R26_' + s, '', mod)) + '\n')
print(len(SETS) * len(W), 'passate')
