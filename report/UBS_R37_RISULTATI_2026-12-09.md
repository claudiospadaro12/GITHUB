# UBS R37 — risultati (09/12/2026, zip `ANNO_ORO_GRADINI_UBSR37_20261209_0242` in 2 pezzi)

**Cosa:** i set NOSTRI PROP/MEDIO/ALTO v1 di 8 set oro nel tester BCM, XAUUSD, deposito 80.000, motore UBS 9.5: A 2013-2015 e B 2020-2026.11 a 1 minuto (PROP/MEDIO/ALTO con chiusura del venerdi 20:30 + hard SL), MEDIO_H (solo hard SL, senza venerdi) e MEDIO a tick reali 2025-26. 72/72 passate valide (qualita 98% a 1 minuto, 100% tick). Parser `backtest_pipeline/ubs_r37_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R37_2026-12-09.csv` e `ANALISI_R37_2026-12-09.csv`. Criteri e previsioni scritti prima: `UBS_R37_CRITERI_2026-12-07.md`.

| Set (nome) | TF | DD/obiettivo P / M / A | PF MEDIO A / B | Weekend MEDIO (non festivi) | Tick MEDIO PF / op | Peggior giorno ALTO | Cancelli 1,2,3,5 |
|---|---|---|---|---|---|---|---|
| ArtuGolden | D1 | 1,08 / 1,08 / 1,09 | 1,93 / 1,89 | 1 (0) | 2,18 / 73 | -4,23% | PASSA |
| GoldNewC (provv.) | D1 | 1,01 / 1,01 / 1,02 | 1,53 / 2,13 | 3 (0) | 3,26 / 81 | -3,41% | PASSA |
| StefyGold | H1 | 0,87 / 0,85 / 0,85 | 1,39 / 1,70 | 1 (0) | 2,53 / 202 | -3,16% | PASSA |
| LiveportD (provv.) | D1 | 1,01 / 0,99 / 1,00 | 1,53 / 2,19 | 1 (0) | 2,76 / 77 | -3,82% | PASSA* |
| MaxGold | H1 | 1,01 / 1,01 / 1,00 | 1,28 / 1,81 | 1 (0) | 2,34 / 222 | -2,02% | PASSA |
| ClauOro | D1 | 0,98 / 1,03 / 1,03 | 1,58 / 1,41 | 0 (0) | 1,91 / 118 | -3,71% | PASSA |
| GoldReap05 (provv.) | H1 | 0,86 / 0,86 / 0,84 | **1,10** / 2,00 | 1 (0) | 1,97 / 208 | -2,66% | **NO** (PF A < 1,15) |
| DtpMain (provv.) | D1 | 1,06 / 1,06 / 1,05 | 1,67 / 1,93 | 0 (0) | 2,76 / 90 | -4,07% | PASSA (Daytrade Pro: fuori flotta) |

Lettura dei cancelli (DD = peggiore fra A e B, equity USD / 80.000, rapporto con 3/6/10%):
1. **DD:** 8/8 fra 0,84 e 1,09 dell'obiettivo, ordine PROP < MEDIO < ALTO rispettato: i lotti v1 non vanno corretti (diverso da R23). Il lotto reale = StartLots in 7 set su 8; solo ClauOro scala (mediana 0,43, massimo 0,99 contro StartLots 0,27) e il DD resta comunque entro 0,98-1,03.
2. **PF MEDIO >= 1,15 in A e B:** 7/8; cade GoldReap05 (A 1,10). Il confronto col 70% di R34A non e fatto alla lettera (finestre diverse).
3. **Venerdi:** 0 posizioni nel weekend fuori dalle festivita: i residui con venerdi sono Venerdi Santo 2024, giorno dopo Thanksgiving 2014, 31/12/2021 (copre FestiviGuard). Senza venerdi (MEDIO_H) 3-47 casi per set nel 2020-26: la regola serve.
4. **Costo del venerdi:** PF -1,5% / -8% (nessun cancello), netto B da +1,9% a -14,5%.
5. **Tick:** 8/8 con PF >= 1,15 e operazioni >= 15 (D1) / 30 (H1); il rapporto col 1 minuto della stessa finestra NON misurato (non e stata lanciata); su H1 il 1 minuto gonfia (R1b), quindi il tick va letto da solo.
6. **Peggior giorno ALTO** (informativo): massimo -4,23% (ArtuGolden), sotto il 5% ma vicino.

**Previsioni:** P1 sbagliata (lotto diverso da StartLots in 1 set su 8, non 3), P2 giusta (8/8), P3 meta (venerdi costa meno del 10% anche su GoldNewC; i tre H1 perdono meno del 10%: giusta), P4 giusta (3 set D1 con residui festivi), P5 sbagliata (nessun ALTO sopra il 5%), P6 giusta (7/8), P7 non verificabile. 3 giuste su 6 valutabili.

**Limiti:** set di Wim/community in campione (IS di Wim 2012-2023: fuori campione solo 2004-11 e 2025-26, non testati qui); tutti oro (stesso rischio di mercato); tick 2025-26 contaminato dalla scelta di malek; weekend contati su 1 minuto; (*) LiveportD non e stato promosso in R35A (2/6 varianti); DtpMain e Daytrade Pro, fuori flotta. Nomi provvisori (GoldNewC, LiveportD, GoldReap05, DtpMain): Claudio sceglie PRIMA dell'uso; commento e magic non si cambiano a set attivo. `FTMO/` 21:30 non provato. Nessun consiglio su taglie.
