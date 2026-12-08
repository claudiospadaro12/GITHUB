# Tribunale: FXZ_NZDUSD_V0 su FXD_NZDUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 198 in totale, n. 1 della famiglia `zscore_FXD_NZDUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 166 | 0.97 | -1.6 | 36% |
| OOS | 107 | 0.76 | -8.4 | 25% |
| HO (non usato per scegliere) | 50 | 1.31 | 3.4 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.97
- **NO** PF OOS >= 1.15 -> 0.76
- OK  operazioni IS+OOS >= 200 -> 273
- **NO** anni positivi >= 60% -> 0.32
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.81
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.06
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [61, 19]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.76
- entry.n x0.8 = 16 -> PF 0.83
- entry.n x1.2 = 24 -> PF 0.92
- entry.n x1.4 = 28 -> PF 0.95
- entry.z x0.6 = 1.2 -> PF 0.76
- entry.z x0.8 = 1.6 -> PF 0.86
- entry.z x1.2 = 2.4 -> PF 0.93
- entry.z x1.4 = 2.8 -> PF 1.10
- exit.stop_atr x0.6 = 1.2 -> PF 0.94
- exit.stop_atr x0.8 = 1.6 -> PF 0.89
- exit.stop_atr x1.2 = 2.4 -> PF 0.88
- exit.stop_atr x1.4 = 2.8 -> PF 0.88
- exit.time_bars x0.6 = 3 -> PF 0.85
- exit.time_bars x0.8 = 4 -> PF 0.89
- exit.time_bars x1.2 = 6 -> PF 0.91
- exit.time_bars x1.4 = 7 -> PF 0.93

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.