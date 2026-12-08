# Tribunale: FXZ_USDJPY_V0 su FXD_USDJPY (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 204 in totale, n. 1 della famiglia `zscore_FXD_USDJPY` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 159 | 0.89 | -5.3 | 45% |
| OOS | 124 | 1.05 | 2.1 | 62% |
| HO (non usato per scegliere) | 63 | 0.98 | -0.3 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.89
- **NO** PF OOS >= 1.15 -> 1.05
- OK  operazioni IS+OOS >= 200 -> 283
- **NO** anni positivi >= 60% -> 0.53
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.88
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.31
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [41, 83]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.06
- entry.n x0.8 = 16 -> PF 0.94
- entry.n x1.2 = 24 -> PF 1.02
- entry.n x1.4 = 28 -> PF 0.94
- entry.z x0.6 = 1.2 -> PF 0.87
- entry.z x0.8 = 1.6 -> PF 0.80
- entry.z x1.2 = 2.4 -> PF 1.39
- entry.z x1.4 = 2.8 -> PF 1.43
- exit.stop_atr x0.6 = 1.2 -> PF 0.89
- exit.stop_atr x0.8 = 1.6 -> PF 0.97
- exit.stop_atr x1.2 = 2.4 -> PF 0.95
- exit.stop_atr x1.4 = 2.8 -> PF 0.97
- exit.time_bars x0.6 = 3 -> PF 0.88
- exit.time_bars x0.8 = 4 -> PF 0.90
- exit.time_bars x1.2 = 6 -> PF 1.02
- exit.time_bars x1.4 = 7 -> PF 0.98

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.