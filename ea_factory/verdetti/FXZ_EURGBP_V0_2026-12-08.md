# Tribunale: FXZ_EURGBP_V0 su FXD_EURGBP (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 188 in totale, n. 1 della famiglia `zscore_FXD_EURGBP` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 159 | 0.96 | -1.7 | 55% |
| OOS | 118 | 1.27 | 8.4 | 75% |
| HO (non usato per scegliere) | 58 | 1.06 | 1.0 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.96
- OK  PF OOS >= 1.15 -> 1.27
- OK  operazioni IS+OOS >= 200 -> 277
- OK  anni positivi >= 60% -> 0.63
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.96
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.81
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [72, 96]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.10
- entry.n x0.8 = 16 -> PF 1.14
- entry.n x1.2 = 24 -> PF 1.02
- entry.n x1.4 = 28 -> PF 1.14
- entry.z x0.6 = 1.2 -> PF 1.03
- entry.z x0.8 = 1.6 -> PF 1.11
- entry.z x1.2 = 2.4 -> PF 1.03
- entry.z x1.4 = 2.8 -> PF 0.94
- exit.stop_atr x0.6 = 1.2 -> PF 0.96
- exit.stop_atr x0.8 = 1.6 -> PF 1.11
- exit.stop_atr x1.2 = 2.4 -> PF 1.09
- exit.stop_atr x1.4 = 2.8 -> PF 1.18
- exit.time_bars x0.6 = 3 -> PF 1.10
- exit.time_bars x0.8 = 4 -> PF 1.10
- exit.time_bars x1.2 = 6 -> PF 1.00
- exit.time_bars x1.4 = 7 -> PF 1.05

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.