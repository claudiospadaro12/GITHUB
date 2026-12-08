# Tribunale: FXZ_AUDUSD_V0 su FXD_AUDUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 186 in totale, n. 1 della famiglia `zscore_FXD_AUDUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 153 | 0.81 | -9.0 | 18% |
| OOS | 127 | 1.02 | 0.7 | 62% |
| HO (non usato per scegliere) | 56 | 1.37 | 4.9 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.81
- **NO** PF OOS >= 1.15 -> 1.02
- OK  operazioni IS+OOS >= 200 -> 280
- **NO** anni positivi >= 60% -> 0.37
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.83
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [21, 76]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.87
- entry.n x0.8 = 16 -> PF 0.93
- entry.n x1.2 = 24 -> PF 0.83
- entry.n x1.4 = 28 -> PF 0.78
- entry.z x0.6 = 1.2 -> PF 0.84
- entry.z x0.8 = 1.6 -> PF 0.88
- entry.z x1.2 = 2.4 -> PF 0.69
- entry.z x1.4 = 2.8 -> PF 0.60
- exit.stop_atr x0.6 = 1.2 -> PF 0.95
- exit.stop_atr x0.8 = 1.6 -> PF 0.89
- exit.stop_atr x1.2 = 2.4 -> PF 0.97
- exit.stop_atr x1.4 = 2.8 -> PF 0.97
- exit.time_bars x0.6 = 3 -> PF 0.89
- exit.time_bars x0.8 = 4 -> PF 0.93
- exit.time_bars x1.2 = 6 -> PF 0.86
- exit.time_bars x1.4 = 7 -> PF 0.89

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.