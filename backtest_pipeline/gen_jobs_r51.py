#!/usr/bin/env python3
"""R51: i 3 set petrolio del pacchetto TMGM (R34B falliti per simbolo XTIUSD assente su BCM) rieseguiti su USOIL (WTI di BCM), cosi come consegnati, ForceSymbol=USOIL.
Finestre: W 1 minuto 2024.01.01-2026.11.13, T tick reali 2025.01.01-2026.11.13 (storico BCM del petrolio dal 2024-09). 0,1 lotti, deposito 100000. 3 set x 2 finestre = 6 passate. Set dentro UBS_R34_SET.zip (gia sul Desktop)."""
SETS = [('O1', 'XTIUSD_Oil14_UBS91_RESEARCH_V04_CB223_NOBE.set'), ('O2', 'XTIUSD_youknowho_strat04.set'), ('O3', 'XTIUSD_youknowho_strat05.set')]
WIN = [('W', '2024', '2026.11.13', '1'), ('T', '2025', '2026.11.13', '4')]
out = ['job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod']
for tag, fn in SETS:
    for w, an, fi, mod in WIN:
        out.append(';'.join((tag + w, 'UBS_R34_SET.zip', fn, 'USOIL', 'H1', an, fi, 'R51_' + tag, '', mod)))
open('../report/UBS_NOTTE/JOBS_R51.csv', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 1, 'job')
