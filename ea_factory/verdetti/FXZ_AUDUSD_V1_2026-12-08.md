# Tribunale: FXZ_AUDUSD_V1 su FXD_AUDUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 187 in totale, n. 2 della famiglia `zscore_FXD_AUDUSD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 94 | 0.96 | -0.9 | 55% |
| OOS | 77 | 0.72 | -7.4 | 38% |
| HO (non usato per scegliere) | 36 | 1.29 | 2.9 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.96
- **NO** PF OOS >= 1.15 -> 0.72
- **NO** operazioni IS+OOS >= 200 -> 171
- **NO** anni positivi >= 60% -> 0.47
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.76
- **NO** plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [60, 20]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.83
- entry.n x0.8 = 16 -> PF 0.93
- entry.n x1.2 = 24 -> PF 0.70
- entry.n x1.4 = 28 -> PF 0.63
- entry.z x0.6 = 1.2 -> PF 0.85
- entry.z x0.8 = 1.6 -> PF 0.93
- entry.z x1.2 = 2.4 -> PF 0.67
- entry.z x1.4 = 2.8 -> PF 0.56
- exit.stop_atr x0.6 = 1.2 -> PF 0.89
- exit.stop_atr x0.8 = 1.6 -> PF 0.90
- exit.stop_atr x1.2 = 2.4 -> PF 0.88
- exit.stop_atr x1.4 = 2.8 -> PF 0.95
- exit.time_bars x0.6 = 3 -> PF 0.83
- exit.time_bars x0.8 = 4 -> PF 0.92
- exit.time_bars x1.2 = 6 -> PF 0.81
- exit.time_bars x1.4 = 7 -> PF 0.80
- filters.f0.p1 x0.6 = 0.18 -> PF 0.94
- filters.f0.p1 x0.8 = 0.24 -> PF 0.81
- filters.f0.p1 x1.2 = 0.36 -> PF 0.88
- filters.f0.p1 x1.4 = 0.42 -> PF 0.90

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.