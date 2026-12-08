# Tribunale: FXZ_EURUSD_V0 su FXD_EURUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 192 in totale, n. 1 della famiglia `zscore_FXD_EURUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 149 | 0.78 | -9.5 | 27% |
| OOS | 119 | 1.04 | 1.3 | 38% |
| HO (non usato per scegliere) | 67 | 0.59 | -9.5 | 0% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.78
- **NO** PF OOS >= 1.15 -> 1.04
- OK  operazioni IS+OOS >= 200 -> 268
- **NO** anni positivi >= 60% -> 0.32
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.82
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [14, 78]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.88
- entry.n x0.8 = 16 -> PF 0.93
- entry.n x1.2 = 24 -> PF 0.90
- entry.n x1.4 = 28 -> PF 0.90
- entry.z x0.6 = 1.2 -> PF 0.85
- entry.z x0.8 = 1.6 -> PF 0.94
- entry.z x1.2 = 2.4 -> PF 0.78
- entry.z x1.4 = 2.8 -> PF 0.61
- exit.stop_atr x0.6 = 1.2 -> PF 0.87
- exit.stop_atr x0.8 = 1.6 -> PF 0.92
- exit.stop_atr x1.2 = 2.4 -> PF 0.87
- exit.stop_atr x1.4 = 2.8 -> PF 0.86
- exit.time_bars x0.6 = 3 -> PF 0.93
- exit.time_bars x0.8 = 4 -> PF 0.81
- exit.time_bars x1.2 = 6 -> PF 0.96
- exit.time_bars x1.4 = 7 -> PF 0.94

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.