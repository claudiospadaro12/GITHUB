# UBS R103 — LoryDaq (B27, Nasdaq H1) nel tester: risultati (24/12/2026)

**Cosa e: la prova nel tester dei set nostri LoryDaq PROP/MEDIO/ALTO (set di terzi B27 con magic 997011-13, StartLots v1 1,6 / 3,2 / 5,3, hard SL 43500, chiusura del venerdi 20:30). Cosa cerchiamo: capire se, con questi lotti e queste protezioni, il DD su 80.000 cade nell'obiettivo 3/6/10% e se i cancelli scritti prima passano.**

Zip `ANNO_ORO_GRADINI_UBSR103_20261224_1147`: **12/12 passate valide**, qualita 98-100% (X su `NASUSD_F_T`, storico importato). Parser `backtest_pipeline/ubs_r103_parse.py` (da r95, collaudato ora sui report veri), dati `report/UBS_NOTTE/RISULTATI_R103_2026-12-24.csv`. Criteri e previsioni scritti prima: `UBS_R103_CRITERI_2026-12-24.md`. Controlli di riferimento = B27 a 0,1 lotti di R100 (W 261 op PF 1,88; T 234 op PF 1,58).

## Numeri (deposito 80.000; DD = equity USD / 80.000)
| Passata | PF | op | netto | DD % | x obiettivo | peggior giorno | lotto reale mediano (x StartLots) |
|---|---|---|---|---|---|---|---|
| W PROP_F | 1,83 | 258 | +8.405 | 3,14 | 1,05 | -1,00% | 1,9 (1,19x) |
| W MEDIO_F | 1,84 | 258 | +17.177 | 6,36 | 1,06 | -2,01% | 3,8 (1,19x) |
| W ALTO_F | 1,84 | 258 | +28.544 | 10,60 | 1,06 | -3,37% | 6,4 (1,21x) |
| W MEDIO_H (solo hard SL) | 1,93 | 261 | +18.801 | 6,08 | — | -2,01% | 3,8 |
| W MEDIO_F21 | 1,83 | 260 | +17.278 | 6,36 | 1,06 | -2,01% | 3,8 |
| T PROP_F | 1,55 | 231 | +5.426 | 3,38 | 1,13 | -1,00% | 1,9 |
| T MEDIO_F | 1,57 | 231 | +11.164 | 6,87 | 1,14 | -2,01% | 3,8 |
| T ALTO_F | 1,57 | 231 | +18.562 | 11,45 | 1,14 | -3,38% | 6,3 |
| T MEDIO_H | 1,59 | 234 | +11.592 | 6,61 | — | -2,01% | 3,8 |
| X PROP_F | 1,57 | 498 | +14.760 | 5,51 | 1,84 | -1,16% | 3,6 (2,25x) |
| X MEDIO_F | 1,56 | 498 | +29.632 | 11,13 | 1,85 | -2,37% | 7,2 (2,25x) |
| X ALTO_F | 1,56 | 498 | +49.183 | 18,49 | 1,85 | -3,94% | 11,9 (2,25x) |

## Cancelli (scritti prima, soglie invariate)
1. **DD W e T dentro 0,8-1,2x, ordine PROP < MEDIO < ALTO: PASSA** (W 1,05-1,06x; T 1,13-1,14x, il piu alto 1,14 vs limite 1,2).
2. **Linearita: PASSA** (MEDIO/PROP 2,04 W / 2,06 T; ALTO/MEDIO 1,66 in entrambe).
3. **Hard SL neutro: PASSA** (MEDIO_H contro controllo a 0,1 lotti: operazioni 261/234 identiche, PF 1,93 vs 1,88 = +0,05 [limite 0,08] e 1,59 vs 1,58).
4. **Venerdi: PASSA** (MEDIO_F contro MEDIO_H: operazioni 99%, PF 0,95x / 0,99x, netto 91% / 96%; **0 posizioni a cavallo del sabato nei set F**, anche festivi; MEDIO_H senza venerdi: 5 in W e 3 in T).
5. **Peggior giorno chiuso: PASSA** (PROP -1,00%, MEDIO -2,01%, ALTO -3,37/-3,38%; limite ALTO 4,0%).
6. **Tick: PASSA** (231 op, PF 1,55-1,57, T/W 0,85).
7. **F21: PASSA** (operazioni 101%, PF 0,99x, netto 101%, 0 weekend): il file `FTMO/` con venerdi 21:30 vale come il 20:30.

## Previsioni (P1-P12 scritte prima)
P1 12/12 valide: **giusta**. P2 DD W in banda (35%): **sbagliata** (si e verificato). P3 DD T in banda (35%): **sbagliata**. P4 linearita: giusta. P5 hard SL neutro: giusta. P6 venerdi: giusta. P7 weekend <= 1: giusta. P8 ALTO <= 4,0%: giusta. P9 tick: giusta. P10 F21: giusta. P11 lotto non costante fra X e W: **giusta** (1,19x contro 2,25x). P12 tutti i cancelli passati (10%): **sbagliata** (si e verificato). **Quadro: 9 giuste su 12**: il DD stimato a spanne (150 USD a 0,1 lotti) era invece buono.

## Cosa NON dice questo risultato (limiti)
- **Il lotto reale scala col PREZZO: 1,19x StartLots nel 2024-26 (Nasdaq 20-26k) ma 2,25x nel 2020-23 (12-16k): il DD per lotto su prezzi bassi e quasi il doppio (X: MEDIO 11,1%, ALTO 18,5%, 1,85x l'obiettivo; lo storico X ha spread fisso e qualita 0-3%, quindi e solo un riferimento relativo, ma il meccanismo del lotto e misurato).** I set sono tarati sul livello di prezzo del 2024-26: se il Nasdaq scende molto, lotto e DD salgono (stessa lezione di NasLory).
- Set di terzi, IS probabile 2020-23, finestre 2024-26 con indici in rialzo; 3 anni positivi su 3 in W, 2/2 in T, 4/4 in X.
- 1 minuto e tick (231 op): nessuno slippage; i set sul Nasdaq (stop veri a 29.000 punti) sono i meno sensibili, ma non e misurato per LoryDaq.
- Stesso mercato di NasLory (corr. mensile 0,40 con NasLory/YenZoe) e probabile correlazione con DowCla: il **giorno peggiore insieme a NasLory/DowCla NON e misurato** (i report R29/R33 non sono nel container).
- FestiviGuard non copre 997011-13 (non nei default); `US100.cash` FTMO e il file `FTMO/` (21:30) non provati sul feed FTMO; margine US100.cash 2% (~494 EUR/lotto: ALTO a 6,4 lotti = ~3.200 EUR).

## Conclusione
Tutti i 7 cancelli passano alla lettera. **LoryDaq e provato nel tester come EA nostro con set PROP/MEDIO/ALTO (lotti v1 tenuti, nessun v2 necessario)**; nessuna promozione a flotta automatica: restano giorno peggiore insieme a NasLory/DowCla, US100.cash FTMO, FestiviGuard con 997011-13 e demo forward. Nessun consiglio su taglie (decide Claudio).
