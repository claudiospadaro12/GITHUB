# Tribunale: L2_FX_EURJPY_RSI14PB_H4 su FX_EURJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 90 in totale, n. 2 della famiglia `rsi_FX_EURJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 165 | 0.86 | -12.0 | 50% |
| OOS | 141 | 0.79 | -16.8 | 38% |
| HO (non usato per scegliere) | 56 | 1.19 | 5.0 | 100% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.86
- **NO** PF OOS >= 1.15 -> 0.79
- OK  operazioni IS+OOS >= 200 -> 306
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.78
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.06
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [23, 11]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.90
- entry.n x0.8 = 11 -> PF 0.85
- entry.n x1.2 = 17 -> PF 1.07
- entry.n x1.4 = 20 -> PF 0.99
- entry.p1 x0.6 = 18 -> PF 0.76
- entry.p1 x0.8 = 24 -> PF 0.86
- entry.p1 x1.2 = 36 -> PF 0.91
- entry.p1 x1.4 = 42 -> PF 0.84
- exit.stop_atr x0.6 = 1.2 -> PF 0.92
- exit.stop_atr x0.8 = 1.6 -> PF 0.89
- exit.stop_atr x1.2 = 2.4 -> PF 0.86
- exit.stop_atr x1.4 = 2.8 -> PF 0.85
- exit.time_bars x0.6 = 11 -> PF 0.85
- exit.time_bars x0.8 = 14 -> PF 0.79
- exit.time_bars x1.2 = 22 -> PF 0.83
- exit.time_bars x1.4 = 25 -> PF 0.85

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.