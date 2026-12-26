# Tabella unica del PF per regime (21/12/2026)

Unisce: set oro nostri (round R25/R37/R58/R38/R20, finestre 2013-15 e 2020-26, 1 minuto), set non oro (R27, R29, R33, R49, R63, R67-68; vedi `ALLINEA_TEST_RISULTATI_2026-12-21.md`), set di Wim con lotti nostri (Reaper, MaxBotOro, Phantom: un anno per regime) e le repliche Python ripesate di GoldenZoe, GoldichiClau, GoldenArtu (`ALLINEA_PF_RIPESATI_RISULTATI_2026-12-21.md`, oro 2004-26). Regimi dal rendimento annuo del mercato di ciascun EA (rialzo >= +10%, ribasso <= -10%, laterale in mezzo). Colonna esito: ribasso e laterale entrambi >= 1,10 con >= 30 operazioni (n/g = regime non coperto). File: `ALLINEA_TABELLA_UNICA_PER_REGIME_2026-12-21.csv`, script `backtest_runner/simulatore/allinea_tabella_unica.py`; nel PDF `PIANO_TRADING_PER_EMILIANO_2026-12-21.pdf` (sezione 11, senza i set di Wim e quelli fuori flotta).

| EA | Mercato | Rialzo PF (n) | Ribasso PF (n) | Laterale PF (n) | Ostili |
|---|---|---|---|---|---|
| ArtuGolden | XAUUSD H1/D1 | 2.29 (160) | 2.30 (91) | 1.33 (141) | regge |
| ClauOro | XAUUSD H1/D1 | 1.29 (291) | 2.01 (151) | 1.21 (239) | regge |
| DayGoldie (fuori flotta) | XAUUSD H1/D1 | 1.45 (238) | 2.02 (118) | 1.74 (207) | regge |
| EmilyXau | XAUUSD H1/D1 | 1.93 (509) | 1.66 (317) | 2.37 (475) | regge |
| GinoLeoPro | XAUUSD H1/D1 | 2.23 (195) | 1.78 (109) | 1.57 (177) | regge |
| GinoLeoRush | XAUUSD H1/D1 | 1.71 (250) | 1.68 (128) | 1.81 (231) | regge |
| GoldHarbor | XAUUSD H1/D1 | 1.97 (194) | 1.75 (112) | 1.64 (178) | regge |
| GoldenArtu P3 | XAUUSD | 1.96 (175) | 2.18 (31) | 1.83 (123) | regge |
| GoldenCla | XAUUSD H1/D1 | 2.81 (355) | 2.07 (188) | 1.73 (293) | regge |
| GoldenEmily | XAUUSD H1/D1 | 1.91 (396) | 1.45 (213) | 1.69 (342) | regge |
| GoldenLory | XAUUSD H1/D1 | 1.76 (358) | 1.46 (193) | 1.64 (293) | regge |
| GoldenMax | XAUUSD H1/D1 | 2.30 (475) | 2.24 (235) | 4.99 (398) | regge |
| GoldenNiky | XAUUSD H1/D1 | 2.16 (354) | 1.53 (178) | 1.34 (279) | regge |
| GoldenTommy | XAUUSD H1/D1 | 1.92 (221) | 2.12 (118) | 1.76 (186) | regge |
| LoryXau | XAUUSD H1/D1 | 2.03 (488) | 1.23 (237) | 1.38 (390) | regge |
| MaxBotOro v2 | XAUUSD | 2.10 (475) | 2.59 (287) | 1.15 (299) | regge |
| MaxGold | XAUUSD H1/D1 | 1.55 (548) | 1.22 (260) | 1.53 (426) | regge |
| Phantom v2 | XAUUSD | 2.25 (1454) | 1.53 (818) | 1.32 (881) | regge |
| Reaper v1 (Wim) | XAUUSD | 2.14 (949) | 1.59 (491) | 1.39 (542) | regge |
| StefyGold | XAUUSD H1/D1 | 1.34 (506) | 1.39 (276) | 1.60 (405) | regge |
| YenZoe | USDJPY | 2.29 (96) | 1.16 (49) | 1.73 (147) | regge |
| ZoeGoldie | XAUUSD H1/D1 | 2.73 (178) | 1.78 (106) | 1.21 (163) | regge |
| GoldReap05 | XAUUSD H1/D1 | 1.80 (526) | 1.03 (263) | 1.70 (420) | NO |
| GoldenZoe V2 (venerdi) | XAUUSD | 1.70 (325) | 1.35 (26) | 0.84 (144) | NO |
| GoldichiClau v3.10 | XAUUSD | 1.35 (1155) | 1.00 (155) | 1.11 (614) | NO |
| KiraTsla | TSLAD_T | 1.40 (227) | 0.82 (39) | 1.70 (48) | NO |
| NasLory | NASUSD_F_T | 1.24 (497) | 1.64 (91) | 1.00 (194) | NO |
| LoryDaq (R106) | NASUSD_F_T | 1.28 (243); 2013-15 0.72 (507) | 1.40 (132) | 0.76 (284) | NO (ostili 0,94) |
| ArtuTsla | TSLAD_T | 1.49 (316) | 1.23 (67) | 1.72 (58) | regge (entrambi >= 1,10) |
| DowCla | US30F_T | 3.48 (173) | 2.75 (97) [2022: 0.82 (30)] | 1.82 (72) | regge con riserva |
| JackTsla | TSLAD_T | 1.73 (158) | 1.49 (48) | 0.81 (46) | NO (sotto 1,10) |
| ScalpTommy | US30F_T | 1.20 (639) | 1.46 (299) [2022: 1.39 (122)] | 1.68 (303) | regge |
| DowMax | US30F_T | 1.36 (86) | 1.41 (41) [2022: 0.65 (17)] | 1.97 (33) | regge con riserva |
| ClauBigben | GBPUSD | 1.31 (39) | 1.46 (66) | 1.32 (244) | si |
| ZoeNikkey | 225JPY | 0.83 (91) | 2.46 (88) | 2.62 (64) | n/g |

## Letture e limiti
- 21 su 32 righe reggono i regimi ostili; **tutte oro**: sono lo stesso mercato (correlazioni 0,4-0,6), quindi il numero non misura diversificazione.
- Cadono: GoldReap05 (ribasso 1,03), GoldenZoe V2 (laterale 0,84), GoldichiClau (ribasso 1,00, ostili 1,09), KiraTsla (ribasso 2022 0,82), JackTsla (laterale 2018 0,81, 46 operazioni), NasLory (laterale 1,00).
- **Ribasso del Dow (aggiornamento 26/12):** il Dow non ha anni solari <= -10% nel periodo testato, quindi il ribasso e definito per EPISODIO (caduta >= 10% su chiusure Dukascopy): 2020 Covid, 2022, 12/2024-04/2025, 02-03/2026, 08-12/2026 (operazioni dei report R29/R63/R95) piu il Q4 2018 (R114, feed Dukascopy, G0 dell'orologio fallito: informativo). Celle: DowCla 2,75 su 97 operazioni, ScalpTommy 1,46 su 299, DowMax 1,41 su 41. **Riserva: nel ribasso lungo del 2022 DowCla fa 0,82 (30 operazioni) e DowMax 0,65 (17; Q4 2018 0,52 su 6): i totali sono portati dai cali brevi dal 2024.** ScalpTommy regge in ogni episodio (1,31-2,65). Dettagli `DOW_STRESS_RIBASSO_RISULTATI_2026-12-26.md`, `UBS_R114_RISULTATI_2026-12-26.md`.
- n/g: ZoeNikkey (R86: ribasso 2022 e laterale 2021 solo relativi, storico 0-3% e spread 0), i Tesla nel laterale ora sono coperti da R87 (2018, stops level azzerato): Kira 1,70 (48), Artu 1,72 (58), Jack 0,81 (46). YenZoe ora copre il ribasso (2008+2010, 1,16 su 49 op) e regge.
- Finestre non identiche fra righe (oro 2013-15/2020-26, repliche 2004-26, Tesla 2021-26, Nasdaq importato), 1 minuto, slippage reale non incluso (oro intraday ~2,5 USD/oz in ingresso, dello stesso ordine del guadagno medio di Emily/Stefy), set in parte scelti su periodi coincidenti con le finestre. Il drawdown per regime NON e in tabella.
- Non e una promozione: nessun cancello modificato.
