# Tribunale: FXZ_GBPUSD_V0 su FXD_GBPUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 196 in totale, n. 1 della famiglia `zscore_FXD_GBPUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 155 | 0.76 | -11.7 | 27% |
| OOS | 132 | 1.14 | 5.2 | 75% |
| HO (non usato per scegliere) | 69 | 1.57 | 9.4 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.76
- **NO** PF OOS >= 1.15 -> 1.14
- OK  operazioni IS+OOS >= 200 -> 287
- **NO** anni positivi >= 60% -> 0.47
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.85
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [10, 87]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.85
- entry.n x0.8 = 16 -> PF 0.86
- entry.n x1.2 = 24 -> PF 0.88
- entry.n x1.4 = 28 -> PF 0.87
- entry.z x0.6 = 1.2 -> PF 0.92
- entry.z x0.8 = 1.6 -> PF 0.88
- entry.z x1.2 = 2.4 -> PF 0.86
- entry.z x1.4 = 2.8 -> PF 0.59
- exit.stop_atr x0.6 = 1.2 -> PF 0.86
- exit.stop_atr x0.8 = 1.6 -> PF 0.94
- exit.stop_atr x1.2 = 2.4 -> PF 0.89
- exit.stop_atr x1.4 = 2.8 -> PF 0.90
- exit.time_bars x0.6 = 3 -> PF 0.82
- exit.time_bars x0.8 = 4 -> PF 0.79
- exit.time_bars x1.2 = 6 -> PF 0.95
- exit.time_bars x1.4 = 7 -> PF 0.96

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.