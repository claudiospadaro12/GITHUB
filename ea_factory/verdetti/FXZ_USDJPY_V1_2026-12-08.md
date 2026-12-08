# Tribunale: FXZ_USDJPY_V1 su FXD_USDJPY (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 205 in totale, n. 2 della famiglia `zscore_FXD_USDJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 92 | 0.87 | -3.6 | 45% |
| OOS | 70 | 1.06 | 1.4 | 50% |
| HO (non usato per scegliere) | 39 | 0.78 | -2.4 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.87
- **NO** PF OOS >= 1.15 -> 1.06
- **NO** operazioni IS+OOS >= 200 -> 162
- **NO** anni positivi >= 60% -> 0.47
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.87
- **NO** plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.3
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [39, 71]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.04
- entry.n x0.8 = 16 -> PF 0.86
- entry.n x1.2 = 24 -> PF 1.04
- entry.n x1.4 = 28 -> PF 0.94
- entry.z x0.6 = 1.2 -> PF 0.86
- entry.z x0.8 = 1.6 -> PF 0.78
- entry.z x1.2 = 2.4 -> PF 1.18
- entry.z x1.4 = 2.8 -> PF 1.49
- exit.stop_atr x0.6 = 1.2 -> PF 0.81
- exit.stop_atr x0.8 = 1.6 -> PF 0.91
- exit.stop_atr x1.2 = 2.4 -> PF 0.93
- exit.stop_atr x1.4 = 2.8 -> PF 0.99
- exit.time_bars x0.6 = 3 -> PF 1.01
- exit.time_bars x0.8 = 4 -> PF 0.92
- exit.time_bars x1.2 = 6 -> PF 1.06
- exit.time_bars x1.4 = 7 -> PF 0.97
- filters.f0.p1 x0.6 = 0.18 -> PF 0.98
- filters.f0.p1 x0.8 = 0.24 -> PF 0.92
- filters.f0.p1 x1.2 = 0.36 -> PF 0.95
- filters.f0.p1 x1.4 = 0.42 -> PF 0.86

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.