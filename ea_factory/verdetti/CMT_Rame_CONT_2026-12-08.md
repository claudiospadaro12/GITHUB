# Tribunale: CMT_Rame_CONT su CMD_Rame (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 180 in totale, n. 1 della famiglia `thrust_CMD_Rame` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 320 | 0.92 | -10.3 | 36% |
| OOS | 227 | 0.94 | -5.6 | 38% |
| HO (non usato per scegliere) | 133 | 1.06 | 3.1 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.92
- **NO** PF OOS >= 1.15 -> 0.94
- OK  operazioni IS+OOS >= 200 -> 547
- **NO** anni positivi >= 60% -> 0.37
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.84
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.17
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [54, 49]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.84
- entry.k x0.8 = 0.96 -> PF 0.92
- entry.k x1.2 = 1.44 -> PF 1.04
- entry.k x1.4 = 1.68 -> PF 1.06
- exit.stop_atr x0.6 = 0.9 -> PF 0.98
- exit.stop_atr x0.8 = 1.2 -> PF 0.97
- exit.stop_atr x1.2 = 1.8 -> PF 0.90
- exit.stop_atr x1.4 = 2.1 -> PF 0.91
- exit.time_bars x0.6 = 2 -> PF 0.88
- exit.time_bars x0.8 = 2 -> PF 0.88
- exit.time_bars x1.2 = 4 -> PF 0.86
- exit.time_bars x1.4 = 4 -> PF 0.86

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.