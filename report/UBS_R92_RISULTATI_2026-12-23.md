# R92 risultato: 8 set Dow non misurati (zip `ANNO_ORO_GRADINI_UBSR92_20261221_2312`)

Parser `backtest_pipeline/ubs_r92_parse.py` (da R60), dati `report/UBS_NOTTE/RISULTATI_R92_2026-12-23.csv`. Criteri e previsioni scritti prima: `UBS_R92_CRITERI_2026-12-23.md`. Set di terzi cosi come consegnati, 0,1 lotti, deposito 100.000, motore 9.5. **32/32 passate valide** (qualita 98-100%).

| Set | W1 2020-23 PF/op | W2 2024-26 PF/op | Tick PF/op | T1 PF | T/T1 | Esito |
|---|---|---|---|---|---|---|
| IND_US30_1 (D1) | 1,78 / 195 | 1,10 / 159 | 0,75 / 102 | 0,89 | 0,84 | NO (tick) |
| IND_US30_2 (D1) | 1,39 / 255 | 0,75 / 184 | 0,52 / 108 | 0,53 | 0,98 | NO |
| IND_US30_4 (D1) | 1,16 / 584 | 0,97 / 471 | 0,85 / 287 | 0,90 | 0,94 | NO |
| **IU03_Short-1 (D1, solo short)** | 1,49 / 90 | 1,41 / 61 | **6,01 / 32** | 6,51 | 0,92 | **PASSA** |
| US30_1H_Scalp_C | 1,25 / 309 | 1,44 / 212 | 1,11 / 145 | 1,30 | 0,85 | NO (tick 1,11) |
| US30_1H_Scalp_E | 1,24 / 1340 | 1,20 / 937 | 1,06 / 595 | 1,23 | 0,86 | NO (tick 1,06) |
| US30_M15_E P006 | 1,46 / 1809 | 1,35 / 1252 | 0,99 / 798 | 1,30 | 0,76 | NO (tick 0,99) |
| UBS-US30-M15-U3V08 | 1,64 / 155 | 1,27 / 170 | 1,02 / 103 | 1,16 | 0,88 | NO (tick 1,02) |

**Lettura:** 1 set su 8 passa i cancelli: `UBS-US30-D1-IU03_Short-1` (Till, D1, solo short). **Non e un candidato forte:** il netto a tick e +141 su 100.000 a 0,1 lotti (32 operazioni, 88% vincenti con target piccoli contro stop grande: 4 perdenti), senza i 3 migliori trade PF tick 3,78 ma W2 senza top3 1,07; il 2024 e negativo (-59), il vantaggio e quasi tutto 2026; durata mediana circa 35 minuti (nonostante il D1), quota di operazioni sotto 2 minuti 25-28%; a cavallo del sabato 1-3%.

**I set veloci scalper (Scalp_C, Scalp_E, M15_E P006, U3V08) hanno PF 1 minuto 1,2-1,6 su 2020-26 ma a tick 0,99-1,11:** conferma il bias del 1 minuto sui set veloci (T1 sulla stessa finestra 1,16-1,30). **I tre Indicement D1 (dichiarati 1,21-1,60) non si riproducono sul 2025-26** (tick 0,52-0,85; IND_US30_2 anche W2 0,75).

**Previsioni (5 giuste su 8):** P1 tutte partono e ogni set apre operazioni: GIUSTA. P2 almeno 1 passa (35%): SBAGLIATA (passa 1). P3 almeno 3 passano (8%): giusta. P4 almeno 3 con T/T1 < 0,75 (50%): SBAGLIATA (nessuno, minimo 0,76). P5 E_P006 tick < 1,15 (65%): giusta (0,99). P6 Scalp_C e _E entrambi >= 1,15 (40%): giusta (1,11 e 1,06). P7 U3V08 tick >= 1,15 (25%): giusta (1,02). P8 i tre Indicement > 10% weekend (75%): SBAGLIATA (solo IND_US30_2: 11-19%; gli altri 3-5%).

**Limiti:** set di terzi in gran parte in campione; W1 = FTMO importato (spread riempito 2020-21); tick solo 23 mesi con indici USA in rialzo; nessuna chiusura del venerdi ne hard SL; campione del solo set che passa 32 operazioni. Passare = candidato per varianti nostre (R61-style) e correlazione con DowCla, NON promozione. Contatore campagna +32.
