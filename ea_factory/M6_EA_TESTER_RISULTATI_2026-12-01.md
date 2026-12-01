# EAF_RSIPB_GBPUSD_H (senza entrate alle 12:00 server) nel tester MT5 BCM (01/12/2026)
Zip `EAF_RUN_m6_gbpusd_h_20261201_1147.zip` (4 passate, deposito 80.000, rischio 0,5%, Shield DD spenti, swap reale). Criteri: `M5_EA_GBPUSD_CRITERI_2026-12-01.md` (stessi cancelli).
| Passata | Tester (n / PF netto) | Simulatore corretto (n / PF) | Senza filtro, tester (n / PF) |
|---|---|---|---|
| IS 2005-14 | 171 / **1,26** | 176 / 1,26 | 190 / 1,08 |
| OOS 2015-22 | 136 / **1,46** | 139 / 1,40 | 153 / 1,36 |
| HO 2023-26 | 56 / **1,40** | 57 / 1,33 | 62 / 1,59 |
| Tick 07/2024-11/2026 | 38 / **1,19** (+1.119) | 38 / 1,11 | 43 / 1,41 |
Qualita storico 99-100%. Ore di ingresso nel tester: 0, 4, 8, 16, 20 (**nessuna entrata alle 12:00: il filtro funziona**). **Cancelli: parita +-20% SI (n entro il 3%); PF >= 1,20 in IS e OOS SI (1,26 / 1,46); tick PF >= 1,15 con >= 20 operazioni SI (1,19 su 38); qualita >= 90% SI.**
**Lettura onesta:** parita simulatore-tester ottima (n e PF quasi identici). Il filtro migliora IS (+0,18) e OOS (+0,10) ma peggiora HO (1,59 -> 1,40) e la corsa a tick 2024-26 (1,41 -> 1,19): vantaggio non uniforme nel tempo, coerente con una leva post hoc. Tick PF 1,19 su 38 operazioni e appena sopra il cancello. Resta candidato in OSSERVAZIONE (categoria B, decisione di Claudio 01/12): da confermare con dati indipendenti e forward demo. Nessun consiglio su taglie.
