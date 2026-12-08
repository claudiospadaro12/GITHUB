# Tribunale: FXZ_USDCAD_V1 su FXD_USDCAD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 201 in totale, n. 2 della famiglia `zscore_FXD_USDCAD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 97 | 1.02 | 0.5 | 55% |
| OOS | 66 | 0.73 | -6.4 | 50% |
| HO (non usato per scegliere) | 40 | 0.68 | -4.3 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.02
- **NO** PF OOS >= 1.15 -> 0.73
- **NO** operazioni IS+OOS >= 200 -> 163
- **NO** anni positivi >= 60% -> 0.53
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.8
- **NO** plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.15
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [64, 28]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.87
- entry.n x0.8 = 16 -> PF 0.93
- entry.n x1.2 = 24 -> PF 0.83
- entry.n x1.4 = 28 -> PF 0.88
- entry.z x0.6 = 1.2 -> PF 1.02
- entry.z x0.8 = 1.6 -> PF 0.99
- entry.z x1.2 = 2.4 -> PF 1.18
- entry.z x1.4 = 2.8 -> PF 0.61
- exit.stop_atr x0.6 = 1.2 -> PF 0.83
- exit.stop_atr x0.8 = 1.6 -> PF 0.82
- exit.stop_atr x1.2 = 2.4 -> PF 0.85
- exit.stop_atr x1.4 = 2.8 -> PF 0.85
- exit.time_bars x0.6 = 3 -> PF 0.84
- exit.time_bars x0.8 = 4 -> PF 0.83
- exit.time_bars x1.2 = 6 -> PF 0.83
- exit.time_bars x1.4 = 7 -> PF 0.87
- filters.f0.p1 x0.6 = 0.18 -> PF 1.01
- filters.f0.p1 x0.8 = 0.24 -> PF 1.00
- filters.f0.p1 x1.2 = 0.36 -> PF 0.80
- filters.f0.p1 x1.4 = 0.42 -> PF 0.76

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.