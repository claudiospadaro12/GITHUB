# UBS R95 — DowMax v2 (lotti x1,10) nel tester: risultati (23/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR95_20261222_1859`, parser `backtest_pipeline/ubs_r95_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R95_2026-12-23.csv`. Criteri e previsioni scritti prima: `UBS_R95_CRITERI_2026-12-23.md` (soglie invariate). Set v2 = `forward_demo/DOWMAX_SET_V2` (StartLots 3,09 / 6,18 / 10,30; solo StartLots cambia dai v1). Deposito 80.000, 1 minuto `US30F_T` (W1 2020-23, W2 2024-26.11) e tick `U30USD_T` 2025-26 (T).

**12/12 passate valide** (qualita 98-100%).

| job | PF | op | netto | DD equity USD | DD su 80k | peggior giorno | lotto med | weekend |
|---|---|---|---|---|---|---|---|---|
| PROP_F W1 | 1,69 | 80 | 3.403 | 2.212 | 2,76% | -1,38% | 2,7 | 0 |
| PROP_F W2 | 1,74 | 53 | 2.012 | 1.782 | 2,23% | -0,89% | 2,0 | 0 |
| PROP_F T | 2,28 | 29 | 1.423 | 949 | 1,19% | -0,51% | 1,9 | 0 |
| MEDIO_F W1 | 1,68 | 80 | 6.857 | 4.472 | 5,59% | -2,80% | 5,4 | 0 |
| MEDIO_F W2 | 1,74 | 53 | 4.088 | 3.594 | 4,49% | -1,78% | 4,1 | 0 |
| MEDIO_F T | 2,26 | 29 | 2.881 | 1.949 | 2,44% | -1,05% | 3,9 | 0 |
| ALTO_F W1 | 1,68 | 80 | 11.415 | 7.499 | 9,37% | -4,68% | 9,1 | 0 |
| ALTO_F W2 | 1,74 | 53 | 6.911 | 6.040 | 7,55% | -2,95% | 6,9 | 0 |
| ALTO_F T | 2,27 | 29 | 4.863 | 3.272 | 4,09% | -1,74% | 6,5 | 0 |
| MEDIO_F21 W1 | 1,63 | 81 | 6.771 | 4.472 | 5,59% | -2,80% | 5,4 | 0 |
| MEDIO_F21 W2 | 1,72 | 53 | 3.988 | 3.594 | 4,49% | -1,78% | 4,1 | 0 |
| MEDIO_F21 T | 2,21 | 29 | 2.772 | 2.058 | 2,57% | -1,05% | 3,9 | 0 |

## Cancelli
1. **DD su 80.000: PASSA.** W1 0,92 / 0,93 / 0,94x gli obiettivi 3/6/10%, W2 0,74 / 0,75 / 0,76x (tutti dentro 0,7-1,3x; con i v1 il W2 era 0,67-0,68x: la correzione x1,10 lo porta dentro la banda). Ordine PROP < MEDIO < ALTO. Netto MEDIO/PROP 2,02 (W1) e 2,03 (W2), ALTO/MEDIO 1,66 e 1,69: dentro +-10%.
2. **Scala dai v1: PASSA.** Netto 1,09-1,11x e DD 1,09-1,11x di R94 in tutti i 6 casi (banda 0,99-1,21).
3. **Peggior giorno: PASSA, al limite.** PROP -1,38% (<= 2%), MEDIO -2,80% (<= 3,5%), ALTO W1 -4,68% (<= 4,7%: margine 0,02 punti, previsto per costruzione). ALTO resta senza margine rispetto al Guardian 4,7%: il passaggio e di 0,02 punti con 80 operazioni.
4. **Stesse entrate di R94: PASSA.** Operazioni identiche in tutti i set F; PF entro +0,03 da R94.
5. **Tick: PASSA.** MEDIO_F T 2,26 e ALTO_F T 2,27, 29 operazioni (>= 20, PF >= 1,15).
6. **Venerdi: PASSA.** 0 posizioni a cavallo del sabato in tutti i set F. MEDIO_F21 contro MEDIO_F: operazioni 101%, PF 0,97x, netto 0,99x, weekend 0.

**Tutti i cancelli 1-6 passati.** Lotto reale mediano / StartLots: W1 0,87-0,88x, W2 0,65-0,67x, T 0,61-0,63x (scala col prezzo come in R94).

## Previsioni (10/12 giuste)
P1 90% giusta; P2 70% giusta; P3 70% giusta; P4 80% giusta; **P5 45% (ALTO <= 4,7%) avvenuta: sbagliata**; P6 90% giusta; P7 85% giusta; P8 70% giusta; P9 85% giusta; P10 90% giusta; P11 55% giusta; **P12 20% (tutti i cancelli) avvenuta: sbagliata**.

## Limiti (invariati)
Set di terzi (famiglia IU03_Short-1, V1 di R93); la V1 e il fattore x1,10 sono stati scelti DOPO aver visto R93/R94 (regola scritta dopo i risultati: compromesso, non ottimizzazione); edge piccolo e quasi tutto 2026, 19-25% di operazioni sotto i 2 minuti; il tester non misura slippage ne richieste al giorno; la correlazione col resto della flotta e gia misurata (basse); ALTO a 4,68% non ha margine; il simbolo provato ha punto 0,01 (come US30.cash), il `U30USD` nativo BCM ha punto 0,1 (distanze x10); la versione FTMO (US30.cash, 21:30) non e provata sul feed FTMO; FestiviGuard non copre ancora 996011-13 (v1.07 da fare prima dell'uso). Nome DowMax e magic 996011-13 congelati. Nessun consiglio su taglie: decide Claudio. Contatore prove Dow: R92 32 + R93 24 + R94 15 + R95 12.
