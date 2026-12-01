# Tribunale: L2_FX_EURGBP_RSI14PB_H4 su FX_EURGBP (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 89 in totale, n. 2 della famiglia `rsi_FX_EURGBP` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 167 | 1.18 | 13.0 | 60% |
| OOS | 123 | 0.91 | -5.8 | 38% |
| HO (non usato per scegliere) | 53 | 0.88 | -3.2 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.18
- **NO** PF OOS >= 1.15 -> 0.91
- OK  operazioni IS+OOS >= 200 -> 290
- **NO** anni positivi >= 60% -> 0.5
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.96
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.38
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [100, 44]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.94
- entry.n x0.8 = 11 -> PF 0.94
- entry.n x1.2 = 17 -> PF 0.95
- entry.n x1.4 = 20 -> PF 0.94
- entry.p1 x0.6 = 18 -> PF 1.04
- entry.p1 x0.8 = 24 -> PF 1.08
- entry.p1 x1.2 = 36 -> PF 0.99
- entry.p1 x1.4 = 42 -> PF 0.94
- exit.stop_atr x0.6 = 1.2 -> PF 0.92
- exit.stop_atr x0.8 = 1.6 -> PF 0.99
- exit.stop_atr x1.2 = 2.4 -> PF 0.93
- exit.stop_atr x1.4 = 2.8 -> PF 1.10
- exit.time_bars x0.6 = 11 -> PF 0.97
- exit.time_bars x0.8 = 14 -> PF 1.07
- exit.time_bars x1.2 = 22 -> PF 1.05
- exit.time_bars x1.4 = 25 -> PF 1.03

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.