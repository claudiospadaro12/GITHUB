# Giornata peggiore insieme NasLory + DowCla — risultati (09/12/2026)
Criteri e previsioni scritti prima: `WORSTDAY_NASLORY_DOWCLA_CRITERI_2026-12-09.md`. Script `backtest_runner/simulatore/worstday_nas_dow.py`, dati `WORSTDAY_NASLORY_DOWCLA_DATI_2026-12-09.csv`. Equity congiunta al minuto, 80.000 fissi, finestra 2024-09-26..2026-07-31 (477 giorni con dati).

| NasLory | DowCla | Peggior giorno congiunto (data) | % su 80k | Quel giorno Nas / Dow | Giorni con perdita su entrambi | Coincidenza forzata* | Rimescolamento 99° pct** |
|---|---|---|---|---|---|---|---|
| PROP | PROP | 16/07/2026 | -1,47 | -0,22 / -1,25 | 15 | -2,73 | -2,17 |
| PROP | MEDIO | 14/05/2026 | -2,23 | 0 / -2,23 | 19 | -3,85 | -2,84 |
| PROP | ALTO | 14/05/2026 | -2,78 | 0 / -2,78 | 20 | -4,52 | -3,46 |
| MEDIO | PROP | 17/10/2025 | -2,24 | -2,03 / -0,21 | 18 | -3,75 | -3,17 |
| **MEDIO** | **MEDIO** | 16/07/2026 | **-2,41** | -0,45 / -1,96 | 22 | **-4,86** | -3,76 |
| MEDIO | ALTO | 16/07/2026 | -2,94 | -0,45 / -2,50 | 23 | -5,54 | -4,32 |
| ALTO | PROP | 17/10/2025 | -3,63 | -3,41 / -0,21 | 19 | -5,13 | -4,55 |
| ALTO | MEDIO | 17/10/2025 | -3,75 | -3,41 / -0,33 | 23 | -6,25 | -4,90 |
| ALTO | ALTO | 17/10/2025 | -3,84 | -3,41 / -0,43 | 24 | -6,92 | -5,69 |

\* peggior giorno Dow 2020-26 (28/06/2022: PROP -1,71 / MEDIO -2,83 / ALTO -3,50) + peggior giorno NasLory: limite superiore teorico, assume che cadano lo stesso giorno.
\** 2.000 allineamenti casuali dei giorni NasLory contro quelli Dow nella finestra comune (99° percentile del peggior giorno).

**Lettura:** nei dati reali i due set NON hanno avuto il loro giorno peggiore insieme: il peggior giorno congiunto coincide praticamente con quello del singolo set peggiore (MEDIO/MEDIO -2,41% = Dow -1,96 + NasLory -0,45 il 16/07/2026). Circa 22 giorni su 477 perdono su entrambi (4,6%), ma mai in modo grave. Se i giorni peggiori coincidessero (indici USA che crollano insieme, come il 28/06/2022 per il Dow) MEDIO/MEDIO arriverebbe a -4,86%, cioe sopra il Guardian a 4,7% e sotto il 5% FTMO di soli 0,14 punti; ALTO/ALTO a -6,92% (fuori). Con allineamento casuale il 99° percentile e -3,76% (MEDIO/MEDIO).
**Previsioni:** P1 giusta (-2,41), P2 giusta (congiunto = somma dei minimi entro 0,01), P3 giusta (ALTO/ALTO forzata -6,92), P4 SBAGLIATA (MEDIO/MEDIO forzata -4,86, non sotto 4,7), P5 giusta (-3,76). 4/5.
**Limiti:** 22 mesi con indici in rialzo; il Nasdaq HistData arriva al 31/07/2026; flottante M1; baseline 80.000 fissi; gap/slippage non simulati; la coincidenza forzata unisce il giorno peggiore Dow 2022 (fuori dalla finestra NasLory) con quello NasLory 2025: e un limite, non una probabilita. Nessun consiglio su taglie.
