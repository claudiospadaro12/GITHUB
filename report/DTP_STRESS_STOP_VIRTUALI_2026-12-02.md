# Stress degli stop virtuali, Daytrade Pro R11 (02/12/2026)
Script `backtest_runner/simulatore/dtp_stress_stop.py`. Dai report a tick R11 (0,1 lotti, EUR). Nel tester il 96% (EURUSD V2) / 86% (USDJPY V3) delle uscite avviene al livello SL a meno di 0,3 pips (esecuzione perfetta). Stress: costo extra per operazione (slippage ingresso+uscita) di S pips, applicato a TUTTE le operazioni; valore del pip ricavato dal rapporto profitto/pips delle operazioni (EUR a 0,1 lotti).

## EURUSD V2: 141 operazioni, valore pip 0.86 EUR, 30% attraversano il weekend, durata mediana 29 ore
| Costo extra per operazione (pips) | PF | Netto EUR | Operazioni in perdita |
|---|---|---|---|
| 0 | 14.06 | 3356 | 34/141 |
| 0.5 | 13.14 | 3295 | 34/141 |
| 1 | 12.31 | 3235 | 34/141 |
| 2 | 10.88 | 3114 | 34/141 |
| 3 | 9.69 | 2993 | 34/141 |
| 5 | 7.72 | 2751 | 43/141 |
PF scende sotto 1,15 a 26.0 pips extra per operazione, sotto 1,0 a 27.8 pips.

## EURUSD V3: 183 operazioni, valore pip 0.86 EUR, 30% attraversano il weekend, durata mediana 24 ore
| Costo extra per operazione (pips) | PF | Netto EUR | Operazioni in perdita |
|---|---|---|---|
| 0 | 56.53 | 4480 | 30/183 |
| 0.5 | 47.99 | 4400 | 30/183 |
| 1 | 41.34 | 4321 | 32/183 |
| 2 | 31.88 | 4163 | 32/183 |
| 3 | 25.07 | 4005 | 38/183 |
| 5 | 16.73 | 3688 | 40/183 |
PF scende sotto 1,15 a 27.0 pips extra per operazione, sotto 1,0 a 28.4 pips.

## EURUSD V4: 134 operazioni, valore pip 0.88 EUR, 26% attraversano il weekend, durata mediana 24 ore
| Costo extra per operazione (pips) | PF | Netto EUR | Operazioni in perdita |
|---|---|---|---|
| 0 | 16.82 | 3296 | 28/134 |
| 0.5 | 15.66 | 3237 | 29/134 |
| 1 | 14.57 | 3178 | 32/134 |
| 2 | 12.61 | 3060 | 37/134 |
| 3 | 10.94 | 2943 | 37/134 |
| 5 | 8.46 | 2707 | 38/134 |
PF scende sotto 1,15 a 26.3 pips extra per operazione, sotto 1,0 a 28.0 pips.

## USDJPY V3: 80 operazioni, valore pip 0.56 EUR, 36% attraversano il weekend, durata mediana 31 ore
| Costo extra per operazione (pips) | PF | Netto EUR | Operazioni in perdita |
|---|---|---|---|
| 0 | 1.36 | 391 | 33/80 |
| 0.5 | 1.33 | 368 | 33/80 |
| 1 | 1.31 | 346 | 36/80 |
| 2 | 1.26 | 301 | 37/80 |
| 3 | 1.22 | 256 | 37/80 |
| 5 | 1.14 | 167 | 38/80 |
PF scende sotto 1,15 a 4.8 pips extra per operazione, sotto 1,0 a 8.8 pips.

## USDJPY V5: 64 operazioni, valore pip 0.56 EUR, 39% attraversano il weekend, durata mediana 40 ore
| Costo extra per operazione (pips) | PF | Netto EUR | Operazioni in perdita |
|---|---|---|---|
| 0 | 1.40 | 425 | 24/64 |
| 0.5 | 1.38 | 407 | 24/64 |
| 1 | 1.36 | 389 | 24/64 |
| 2 | 1.32 | 353 | 24/64 |
| 3 | 1.28 | 317 | 26/64 |
| 5 | 1.21 | 244 | 27/64 |
PF scende sotto 1,15 a 6.9 pips extra per operazione, sotto 1,0 a 11.8 pips.

**Lettura:** (1) EURUSD: il vantaggio sopravvive a qualunque slippage realistico (servono ~26 pips extra a operazione per scendere sotto PF 1,15) perche le perdite sono piccole (~6 pips) e le vincite grandi (~40 pips): le uscite avvengono con il trailing, quasi mai sullo stop iniziale. (2) USDJPY e fragile: PF sotto 1,15 con 5-7 pips extra a operazione (slippage tipico 0,5-2 pips: margine sottile). (3) **Struttura, non slippage, e il vero limite:** durata mediana 24-40 ore, 26-39% delle operazioni attraversa il weekend, nessuna operazione sotto 2 minuti (nessun problema di tick scalping su Upcomers); le posizioni NON hanno stop sul broker (`VirtualSL_Safety_Hardstop_dist=0`): se EA/VPS/connessione cadono, la posizione resta senza protezione, e un gap del lunedi supera il livello virtuale. Su FTMO Standard (niente posizioni oltre le pause di mercato > 2 h) queste varianti NON sono utilizzabili cosi'. Limiti: lo stress e uniforme (uno slippage vero e concentrato su gap, news e weekend), non include la disconnessione dell'EA ne il rifiuto di ordini; nessuna misura con stop veri nel tester finche non gira R12.