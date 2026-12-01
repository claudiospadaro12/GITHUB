# Dow volatility M15 (b, c, a, g) a tick sul clone U30USD_T: risultati gia' disponibili + correlazioni (01/12/2026)
**CORREZIONE:** ieri ho scritto che `b` e `c` non erano mai stati misurati: **e' sbagliato**. Le passate CT4 (22/11, tick reali BCM 2025-01..2026-11-13) e HO (2024-09..12) dei 6 set US30 esistono (`UBS_NOTTE/RISULTATI_DOW_VOL_CT4_HO_2026-12-01.csv`); non le avevo riportate nel documento del 30/11. Nessuna riga R12 serve per questo.
| Set | Dichiarato (Vantage 2020-26) | Tick 2025-26: PF / op / netto 0,1 lotti / DD | Hold-out 2024-09..12 |
|---|---|---|---|
| **b** | 5,06 / 178 op | **1,90** / 73 / +148,6 / 0,22% | PF 20 su **4 op** (non giudicabile) |
| **g** | 4,23 / 319 op | **1,88** / 113 / +270,7 / 0,15% | 4,50 su 14 op |
| **a** | n.d. | **1,60** / 94 / +382,3 / 0,12% | 2,31 su 9 op |
| c | 1,87 / 324 op | 1,18 / 110 / +69,6 / 0,15% | **0,75** su 15 op |
| U3V12 / U3V08 | | 0,99 / 1,01 | 3,22 / 2,31 (15/14 op) |
**Correlazioni** (profitti per mese, 23 mesi 2025-01..2026-11): con Zoe b 0,21 / g -0,13 / a -0,23 / c 0,27; con Artu b 0,08 / g -0,14 / a -0,29 / c -0,11; con GBPUSD_H tutti fra -0,20 e 0,19; con Daytrade Pro EURUSD 0,05-0,29 e USDJPY -0,10..0,34. **Per settimana (94) tutto fra -0,14 e 0,06.** Tutti sotto la soglia 0,5: il Dow resta l'unica famiglia davvero scorrelata dall'oro.
**Lettura:** il PF a tick 2025-26 (1,6-1,9) e' ben sotto il dichiarato (4-5), come per gli altri set; `b`, `g`, `a` reggono (>= 1,6, DD < 0,3%), `c` no. Le operazioni sono poche (73-113 in 22 mesi, ~40-60/anno). **Limite grosso: storico Dow BCM solo dal 2024: nessun hold-out vero prima.** Un secondo periodo indipendente richiederebbe il Dow FTMO 2019-2023 (CSV importati sul PC) come simbolo personalizzato con tick size 0,01: lavoro non fatto. 'Invalid stops': aggirato con il clone `U30USD_T`, ma sul simbolo vero BCM/FTMO resta da risolvere.
