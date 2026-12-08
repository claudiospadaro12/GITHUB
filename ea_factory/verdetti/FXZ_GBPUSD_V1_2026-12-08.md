# Tribunale: FXZ_GBPUSD_V1 su FXD_GBPUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 197 in totale, n. 2 della famiglia `zscore_FXD_GBPUSD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 92 | 0.78 | -5.9 | 45% |
| OOS | 77 | 1.20 | 3.9 | 38% |
| HO (non usato per scegliere) | 40 | 1.22 | 2.3 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.78
- OK  PF OOS >= 1.15 -> 1.2
- **NO** operazioni IS+OOS >= 200 -> 169
- **NO** anni positivi >= 60% -> 0.42
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.87
- **NO** plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.1
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [23, 83]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.96
- entry.n x0.8 = 16 -> PF 0.88
- entry.n x1.2 = 24 -> PF 0.94
- entry.n x1.4 = 28 -> PF 0.90
- entry.z x0.6 = 1.2 -> PF 0.93
- entry.z x0.8 = 1.6 -> PF 0.92
- entry.z x1.2 = 2.4 -> PF 0.98
- entry.z x1.4 = 2.8 -> PF 0.64
- exit.stop_atr x0.6 = 1.2 -> PF 0.92
- exit.stop_atr x0.8 = 1.6 -> PF 0.90
- exit.stop_atr x1.2 = 2.4 -> PF 0.91
- exit.stop_atr x1.4 = 2.8 -> PF 0.90
- exit.time_bars x0.6 = 3 -> PF 0.88
- exit.time_bars x0.8 = 4 -> PF 0.89
- exit.time_bars x1.2 = 6 -> PF 0.89
- exit.time_bars x1.4 = 7 -> PF 0.86
- filters.f0.p1 x0.6 = 0.18 -> PF 0.62
- filters.f0.p1 x0.8 = 0.24 -> PF 0.88
- filters.f0.p1 x1.2 = 0.36 -> PF 1.01
- filters.f0.p1 x1.4 = 0.42 -> PF 1.01

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.