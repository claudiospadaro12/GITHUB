# Tribunale: FXZ_GBPJPY_V1 su FXD_GBPJPY (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 195 in totale, n. 2 della famiglia `zscore_FXD_GBPJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 96 | 0.61 | -13.1 | 27% |
| OOS | 72 | 0.43 | -17.4 | 0% |
| HO (non usato per scegliere) | 38 | 0.94 | -0.6 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.61
- **NO** PF OOS >= 1.15 -> 0.43
- **NO** operazioni IS+OOS >= 200 -> 168
- **NO** anni positivi >= 60% -> 0.16
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.48
- **NO** plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [6, 1]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.68
- entry.n x0.8 = 16 -> PF 0.63
- entry.n x1.2 = 24 -> PF 0.48
- entry.n x1.4 = 28 -> PF 0.55
- entry.z x0.6 = 1.2 -> PF 0.71
- entry.z x0.8 = 1.6 -> PF 0.66
- entry.z x1.2 = 2.4 -> PF 0.59
- entry.z x1.4 = 2.8 -> PF 0.53
- exit.stop_atr x0.6 = 1.2 -> PF 0.61
- exit.stop_atr x0.8 = 1.6 -> PF 0.58
- exit.stop_atr x1.2 = 2.4 -> PF 0.47
- exit.stop_atr x1.4 = 2.8 -> PF 0.54
- exit.time_bars x0.6 = 3 -> PF 0.56
- exit.time_bars x0.8 = 4 -> PF 0.50
- exit.time_bars x1.2 = 6 -> PF 0.53
- exit.time_bars x1.4 = 7 -> PF 0.56
- filters.f0.p1 x0.6 = 0.18 -> PF 0.58
- filters.f0.p1 x0.8 = 0.24 -> PF 0.55
- filters.f0.p1 x1.2 = 0.36 -> PF 0.72
- filters.f0.p1 x1.4 = 0.42 -> PF 0.71

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.