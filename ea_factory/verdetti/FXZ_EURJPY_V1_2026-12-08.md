# Tribunale: FXZ_EURJPY_V1 su FXD_EURJPY (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 191 in totale, n. 2 della famiglia `zscore_FXD_EURJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 103 | 0.92 | -2.5 | 36% |
| OOS | 73 | 0.99 | -0.3 | 38% |
| HO (non usato per scegliere) | 39 | 0.74 | -3.9 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.92
- **NO** PF OOS >= 1.15 -> 0.99
- **NO** operazioni IS+OOS >= 200 -> 176
- **NO** anni positivi >= 60% -> 0.37
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.87
- **NO** plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.2
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [46, 61]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.91
- entry.n x0.8 = 16 -> PF 0.85
- entry.n x1.2 = 24 -> PF 0.88
- entry.n x1.4 = 28 -> PF 0.91
- entry.z x0.6 = 1.2 -> PF 0.85
- entry.z x0.8 = 1.6 -> PF 0.75
- entry.z x1.2 = 2.4 -> PF 0.87
- entry.z x1.4 = 2.8 -> PF 1.10
- exit.stop_atr x0.6 = 1.2 -> PF 0.88
- exit.stop_atr x0.8 = 1.6 -> PF 1.01
- exit.stop_atr x1.2 = 2.4 -> PF 0.96
- exit.stop_atr x1.4 = 2.8 -> PF 0.91
- exit.time_bars x0.6 = 3 -> PF 0.93
- exit.time_bars x0.8 = 4 -> PF 0.91
- exit.time_bars x1.2 = 6 -> PF 0.88
- exit.time_bars x1.4 = 7 -> PF 0.93
- filters.f0.p1 x0.6 = 0.18 -> PF 0.88
- filters.f0.p1 x0.8 = 0.24 -> PF 0.91
- filters.f0.p1 x1.2 = 0.36 -> PF 1.06
- filters.f0.p1 x1.4 = 0.42 -> PF 1.07

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.