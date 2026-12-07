# UBS R33 - risultati: set NasLory v2 (lotti corretti) nel tester (07/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR33_20261207_1031`, 6/6 passate valide (qualita 100% al minuto, 99% tick reali). Parser `backtest_pipeline/ubs_r33_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R33_2026-12-07.csv`. Criteri e previsioni `UBS_R33_CRITERI_2026-12-07.md` (non modificati). Deposito 80.000, NASUSD_T H1, 1 minuto 2024-26 (W) e tick reali 2025-26 (T).

| Passata | PF | Op | Netto | DD equity USD | DD su 80k | Obiettivo | Lotto med / max | Peggior giorno chiuso |
|---|---|---|---|---|---|---|---|---|
| PROP W | 1,56 | 184 | 6.837 | 2.331 | 2,91% | 3% (0,97x) | 2,5 / 3,4 | -1,02% |
| MEDIO W | 1,56 | 184 | 13.706 | 4.727 | 5,91% | 6% (0,98x) | 5,1 / 6,9 | -2,09% |
| ALTO W | 1,56 | 184 | 22.976 | 7.919 | 9,90% | 10% (0,99x) | 8,5 / 11,5 | -3,50% |
| PROP T | 1,25 | 158 | 2.886 | 2.343 | 2,93% | 3% | 2,5 / 3,4 | -1,03% |
| MEDIO T | 1,25 | 158 | 5.729 | 4.752 | 5,94% | 6% | 5,0 / 6,9 | -2,11% |
| ALTO T | 1,25 | 158 | 9.593 | 7.959 | 9,95% | 10% | 8,4 / 11,5 | -3,53% |

## Cancelli
1. DD W dentro 0,8x-1,2x e ordine PROP < MEDIO < ALTO: **PASSA** (0,97 / 0,98 / 0,99x).
2. Coerenza con R32: PF 1,56 = 1,56 (entro +-0,06), operazioni 184 = 184, netto x0,747 / 0,735 / 0,738 e DD x0,74 (attesi x0,75 +-15%): **PASSA.**
3. Peggior giorno chiuso: ALTO -3,50% (< 4,0%), MEDIO -2,09% (< 3,0%): **PASSA** (flottante non incluso).
4. Tick: 158 op, PF 1,25 (>= 1,15), DD su 80k 2,93 / 5,94 / 9,95% nella banda: **PASSA.**
5. Weekend: 1 solo caso per passata = Black Friday 28/11/2025 (aperta ven 15:41, chiusa lun 01:04; volume 2,4 / 4,9 / 8,3 lotti), festivita: **PASSA** (<= 1, solo festivita).

## Previsioni
P1 giusta, P2 giusta, P3 giusta, P4 giusta (5,94%), P5 giusta, P6 giusta, P7 (arrotondamento che sposta il DD oltre il 10%) sbagliata come atteso al 65%: **7/7**. Lotti v2 (2,1 / 4,2 / 7,0) confermati: DD su 80.000 = 0,97-0,99x gli obiettivi 3/6/10%.

## Cose da sapere (non cambiano il verdetto)
- Il caso di Black Friday: il Nasdaq chiude prima delle 20:30 e la chiusura del venerdi non scatta; sul funded Standard lo copre `ABTG_FestiviGuard` (azione 19:00 il venerdi dopo Thanksgiving). **I magic NasLory 985011-985013 non erano nella lista del guardiano: aggiunti nel default dell'EA (v1.03, `InpMagicOro`); sul PC basta aggiungerli nell'input senza ricompilare.**
- Peggior giorno ALTO 3,5% contro il limite FTMO del 5%: con la correlazione mensile col Dow (fino a 0,64) non sommare DowCla e NasLory senza simulare il giorno peggiore insieme.
- Resta: un solo edge, set di Wim, 26 mesi con indici in rialzo, il lotto scala col prezzo del Nasdaq (se scende i lotti salgono), simbolo FTMO `US100.cash` non verificato, versione `FTMO/` 21:30 non provata sul feed FTMO, demo forward.
