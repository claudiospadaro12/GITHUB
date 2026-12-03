# R18 risultato: Dow `a`, plateau di AtrPeriod (03/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR18_20261203_1123`, 15/15 passate valide (qualita 98-100%), parser `backtest_pipeline/ubs_r18_parse.py`, dati `UBS_NOTTE/RISULTATI_R18_2026-12-03.csv`. Criteri e previsioni: `UBS_DOW_R18_CRITERI_2026-12-03.md`. Controllo (AtrPeriod 49, R16): W1 1,13 (138 op) / W2 1,80 (142) / tick 1,62 (95).

| AtrPeriod | W1 2020-23 PF (op) | W2 2024-26 PF (op) | Tick 2025-26 PF (op) |
|---|---|---|---|
| 33 | 1,61 (136) | 1,77 (150) | 1,69 (100) |
| 36 | 1,42 (142) | 1,81 (152) | 1,72 (104) |
| 39 | 1,26 (153) | 1,75 (161) | 1,74 (108) |
| 42 | 1,20 (152) | 1,86 (158) | 1,81 (105) |
| 45 | 1,14 (144) | 1,84 (150) | 1,69 (97) |

**Criteri:** 1) il 39 riproduce R17 (1,26 / 1,74 esatti): SI. 2) altopiano >= 4/5 con W1 >= 1,18, tick >= 1,67 e >= 70% operazioni: 33, 36, 39, 42 SI, 45 no (W1 1,14): **4/5 SI**. 3) W2 mediana 1,81 (>= 1,70) e minimo 1,75 (>= 1,50): SI. **Esito pre-registrato: 'leva reale'.**
**Previsioni:** P1 SI (90%), P2 SI (35%: previsione bassa e giusta), P3 SI, P4 W1 monotono al calare di AtrPeriod SI (1,14 -> 1,61), P5 'leva reale' SI (25%). Previsioni troppo prudenti sull'altopiano.

**Lettura onesta:** il guadagno e VERO in campione (W1: +0,01 a +0,48, e il 2020-23 e il periodo di costruzione di Wim) e modesto a tick 2025-26 (+0,07 / +0,19); **nella finestra di conferma W2 e neutro** (mediana 1,81 contro 1,80). W1 sale in modo monotono fino al limite provato (33): il valore migliore potrebbe stare piu in basso, ma sceglierlo sul PF sarebbe overfitting: regola scritta, nessun valore scelto sul PF. Un set con AtrPeriod 39 (centro dell'altopiano) sarebbe un set DIVERSO e unico (magic/commento propri) del Dow `a` (W1 1,26 / W2 1,75 / tick 1,74: tutti >= 1,15). Resta un Dow `a` debole nel quadro (2020-24 PF 1,18 in R15, fragile a +-20% in R16 5 varianti su 6) e di Wim.
**Weekend (stima da report, coppie in/out ordinate, approssimata):** Dow `a` AtrPeriod 39 tiene mediana 1-2 h (p90 20-28 h, max ~131 h), 3-4% delle operazioni attraversa il weekend: non Friday-safe per FTMO Standard senza un input di chiusura.
Non misura: swap, slippage, hard SL (0), simbolo FTMO `US30.cash`, licenza .ex5, DD insieme alla flotta. Contatore campagna +15 (R15 24 + R16 63 + R17 56 + R18 15).
