# Tribunale: L2_FX_EURJPY_RSI14PB_H4 su FX_EURJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 30 in totale, n. 1 della famiglia `rsi_FX_EURJPY` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 139 | 0.82 | -13.3 | 50% |
| OOS | 114 | 0.90 | -6.0 | 50% |
| HO (non usato per scegliere) | 50 | 1.53 | 10.9 | 100% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.82
- **NO** PF OOS >= 1.15 -> 0.9
- OK  operazioni IS+OOS >= 200 -> 253
- **NO** anni positivi >= 60% -> 0.5
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.81
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.19
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [10, 28]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.94
- entry.n x0.8 = 11 -> PF 0.91
- entry.n x1.2 = 17 -> PF 1.03
- entry.n x1.4 = 20 -> PF 1.03
- entry.p1 x0.6 = 18 -> PF 0.78
- entry.p1 x0.8 = 24 -> PF 0.83
- entry.p1 x1.2 = 36 -> PF 0.96
- entry.p1 x1.4 = 42 -> PF 0.91
- exit.stop_atr x0.6 = 1.2 -> PF 1.02
- exit.stop_atr x0.8 = 1.6 -> PF 0.94
- exit.stop_atr x1.2 = 2.4 -> PF 0.89
- exit.stop_atr x1.4 = 2.8 -> PF 0.86
- exit.time_bars x0.6 = 11 -> PF 0.85
- exit.time_bars x0.8 = 14 -> PF 0.80
- exit.time_bars x1.2 = 22 -> PF 0.85
- exit.time_bars x1.4 = 25 -> PF 0.89

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.