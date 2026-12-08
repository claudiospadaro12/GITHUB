# Tribunale: FXZ_USDCHF_V0 su FXD_USDCHF (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 202 in totale, n. 1 della famiglia `zscore_FXD_USDCHF` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 146 | 0.88 | -5.0 | 36% |
| OOS | 118 | 0.87 | -4.4 | 38% |
| HO (non usato per scegliere) | 60 | 0.97 | -0.5 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.88
- **NO** PF OOS >= 1.15 -> 0.87
- OK  operazioni IS+OOS >= 200 -> 264
- **NO** anni positivi >= 60% -> 0.37
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.79
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [42, 47]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.00
- entry.n x0.8 = 16 -> PF 0.84
- entry.n x1.2 = 24 -> PF 0.80
- entry.n x1.4 = 28 -> PF 0.89
- entry.z x0.6 = 1.2 -> PF 0.96
- entry.z x0.8 = 1.6 -> PF 0.96
- entry.z x1.2 = 2.4 -> PF 0.91
- entry.z x1.4 = 2.8 -> PF 0.83
- exit.stop_atr x0.6 = 1.2 -> PF 0.89
- exit.stop_atr x0.8 = 1.6 -> PF 0.87
- exit.stop_atr x1.2 = 2.4 -> PF 0.84
- exit.stop_atr x1.4 = 2.8 -> PF 0.89
- exit.time_bars x0.6 = 3 -> PF 0.95
- exit.time_bars x0.8 = 4 -> PF 0.87
- exit.time_bars x1.2 = 6 -> PF 0.93
- exit.time_bars x1.4 = 7 -> PF 0.92

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.