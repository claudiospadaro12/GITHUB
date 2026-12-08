# Tribunale: FXZ_EURUSD_V1 su FXD_EURUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 193 in totale, n. 2 della famiglia `zscore_FXD_EURUSD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 96 | 0.79 | -5.3 | 36% |
| OOS | 71 | 1.16 | 3.2 | 50% |
| HO (non usato per scegliere) | 32 | 0.28 | -10.8 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.79
- OK  PF OOS >= 1.15 -> 1.16
- **NO** operazioni IS+OOS >= 200 -> 167
- **NO** anni positivi >= 60% -> 0.42
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.87
- **NO** plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.25
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [24, 80]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.99
- entry.n x0.8 = 16 -> PF 1.04
- entry.n x1.2 = 24 -> PF 0.82
- entry.n x1.4 = 28 -> PF 0.89
- entry.z x0.6 = 1.2 -> PF 0.87
- entry.z x0.8 = 1.6 -> PF 0.91
- entry.z x1.2 = 2.4 -> PF 0.81
- entry.z x1.4 = 2.8 -> PF 0.73
- exit.stop_atr x0.6 = 1.2 -> PF 1.09
- exit.stop_atr x0.8 = 1.6 -> PF 0.99
- exit.stop_atr x1.2 = 2.4 -> PF 0.90
- exit.stop_atr x1.4 = 2.8 -> PF 0.88
- exit.time_bars x0.6 = 3 -> PF 0.92
- exit.time_bars x0.8 = 4 -> PF 0.89
- exit.time_bars x1.2 = 6 -> PF 1.03
- exit.time_bars x1.4 = 7 -> PF 0.98
- filters.f0.p1 x0.6 = 0.18 -> PF 1.02
- filters.f0.p1 x0.8 = 0.24 -> PF 0.91
- filters.f0.p1 x1.2 = 0.36 -> PF 1.03
- filters.f0.p1 x1.4 = 0.42 -> PF 0.96

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.