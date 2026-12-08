# Tribunale: FXZ_USDCHF_V1 su FXD_USDCHF (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 203 in totale, n. 2 della famiglia `zscore_FXD_USDCHF` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 88 | 1.02 | 0.4 | 55% |
| OOS | 75 | 0.86 | -3.2 | 38% |
| HO (non usato per scegliere) | 35 | 1.76 | 4.5 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.02
- **NO** PF OOS >= 1.15 -> 0.86
- **NO** operazioni IS+OOS >= 200 -> 163
- **NO** anni positivi >= 60% -> 0.47
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.84
- **NO** plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.25
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [68, 46]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.09
- entry.n x0.8 = 16 -> PF 0.98
- entry.n x1.2 = 24 -> PF 0.84
- entry.n x1.4 = 28 -> PF 0.87
- entry.z x0.6 = 1.2 -> PF 1.07
- entry.z x0.8 = 1.6 -> PF 1.01
- entry.z x1.2 = 2.4 -> PF 1.03
- entry.z x1.4 = 2.8 -> PF 0.46
- exit.stop_atr x0.6 = 1.2 -> PF 0.94
- exit.stop_atr x0.8 = 1.6 -> PF 0.97
- exit.stop_atr x1.2 = 2.4 -> PF 0.97
- exit.stop_atr x1.4 = 2.8 -> PF 0.95
- exit.time_bars x0.6 = 3 -> PF 0.85
- exit.time_bars x0.8 = 4 -> PF 0.93
- exit.time_bars x1.2 = 6 -> PF 0.96
- exit.time_bars x1.4 = 7 -> PF 0.91
- filters.f0.p1 x0.6 = 0.18 -> PF 0.84
- filters.f0.p1 x0.8 = 0.24 -> PF 0.90
- filters.f0.p1 x1.2 = 0.36 -> PF 0.99
- filters.f0.p1 x1.4 = 0.42 -> PF 1.03

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.