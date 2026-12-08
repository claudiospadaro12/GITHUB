# Tribunale: FXZ_USDCAD_V0 su FXD_USDCAD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 200 in totale, n. 1 della famiglia `zscore_FXD_USDCAD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 142 | 0.84 | -6.7 | 36% |
| OOS | 115 | 0.65 | -15.5 | 25% |
| HO (non usato per scegliere) | 59 | 0.66 | -6.8 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.84
- **NO** PF OOS >= 1.15 -> 0.65
- OK  operazioni IS+OOS >= 200 -> 257
- **NO** anni positivi >= 60% -> 0.32
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.68
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [34, 6]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.82
- entry.n x0.8 = 16 -> PF 0.79
- entry.n x1.2 = 24 -> PF 0.76
- entry.n x1.4 = 28 -> PF 0.73
- entry.z x0.6 = 1.2 -> PF 0.93
- entry.z x0.8 = 1.6 -> PF 0.89
- entry.z x1.2 = 2.4 -> PF 0.86
- entry.z x1.4 = 2.8 -> PF 0.76
- exit.stop_atr x0.6 = 1.2 -> PF 0.70
- exit.stop_atr x0.8 = 1.6 -> PF 0.74
- exit.stop_atr x1.2 = 2.4 -> PF 0.74
- exit.stop_atr x1.4 = 2.8 -> PF 0.75
- exit.time_bars x0.6 = 3 -> PF 0.67
- exit.time_bars x0.8 = 4 -> PF 0.70
- exit.time_bars x1.2 = 6 -> PF 0.73
- exit.time_bars x1.4 = 7 -> PF 0.76

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.