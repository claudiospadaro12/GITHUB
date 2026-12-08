# Tribunale: FXZ_EURJPY_V0 su FXD_EURJPY (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 190 in totale, n. 1 della famiglia `zscore_FXD_EURJPY` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 163 | 1.23 | 10.5 | 55% |
| OOS | 126 | 1.12 | 4.1 | 62% |
| HO (non usato per scegliere) | 62 | 0.80 | -4.3 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.23
- **NO** PF OOS >= 1.15 -> 1.12
- OK  operazioni IS+OOS >= 200 -> 289
- **NO** anni positivi >= 60% -> 0.58
- **NO** costi x2: PF IS+OOS >= 1.10 -> 1.09
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.88
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [95, 87]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.14
- entry.n x0.8 = 16 -> PF 1.02
- entry.n x1.2 = 24 -> PF 1.16
- entry.n x1.4 = 28 -> PF 1.14
- entry.z x0.6 = 1.2 -> PF 0.90
- entry.z x0.8 = 1.6 -> PF 0.86
- entry.z x1.2 = 2.4 -> PF 1.16
- entry.z x1.4 = 2.8 -> PF 1.72
- exit.stop_atr x0.6 = 1.2 -> PF 1.01
- exit.stop_atr x0.8 = 1.6 -> PF 1.10
- exit.stop_atr x1.2 = 2.4 -> PF 1.18
- exit.stop_atr x1.4 = 2.8 -> PF 1.14
- exit.time_bars x0.6 = 3 -> PF 1.13
- exit.time_bars x0.8 = 4 -> PF 1.12
- exit.time_bars x1.2 = 6 -> PF 1.09
- exit.time_bars x1.4 = 7 -> PF 1.09

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.