# Compressione H1/H4 dell'oro: risultati (30/11/2026)

Criteri scritti prima: `ORO_COMPRESSIONE_CRITERI_2026-11-30.md`. Script `backtest_runner/simulatore/oro_compressione.py`, griglia `ORO_COMPRESSIONE_GRIGLIA_2026-11-30.csv`. Oro M1 FTMO 2004-26, 32 celle (H1/H4 x K 6/12 x quantile 10/20% x TP 2R/3R x regime nessuno/trend).

**Verdetto: 0 celle su 32 e 0 cluster passano.**

| Timeframe | Regime | PF IS mediano | PF OOS mediano | PF 2023-26 mediano | Operazioni IS (mediana) |
|---|---|---|---|---|---|
| H1 | nessuno | 0,71 | 0,74 | 0,88 | 2.326 |
| H1 | con il trend | 0,73 | 0,73 | 0,91 | 1.536 |
| H4 | nessuno | 1,17 | 0,97 | 1,08 | 558 |
| H4 | con il trend | 1,36 | 0,94 | 1,28 | 328 |

**Letture:** su H1 il rapporto costo/rischio e sfavorevole (ATR H1 di pochi dollari contro 0,55 USD di costo): PF 0,71-0,74 in ogni periodo. Su H4 il filtro di trend alza il PF IS (1,17 -> 1,36) ma non l'OOS (0,97 -> 0,94): ancora lo schema visto con lo short e col gap, vantaggio nel 2004-14 che non si ripete nel 2015-22. Il 2023-26 e piu alto (1,08-1,28) ma non e un criterio: solo descrittivo.

**Previsioni:** P1 giusta solo per H4 (H1 attesa 0,9-1,05, misurata 0,71-0,74: peggio del previsto). P2 giusta (trend alza l'IS di 0,19 e non l'OOS). P3 giusta (0 celle). P4 nessun cluster, nessun hold-out da giudicare.

**Conclusione:** compressione H1/H4 CHIUSA (32 prove, 0 candidati). L'unica compressione che funziona sull'oro resta quella di GoldenArtu (giorno precedente + livelli a pivot). Ultima famiglia sull'oro dell'elenco: pullback nel trend.
