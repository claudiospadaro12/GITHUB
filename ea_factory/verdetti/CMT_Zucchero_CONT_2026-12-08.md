# Tribunale: CMT_Zucchero_CONT su CMD_Zucchero (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 184 in totale, n. 1 della famiglia `thrust_CMD_Zucchero` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 213 | 1.05 | 3.6 | 36% |
| OOS | 150 | 0.81 | -9.1 | 38% |
| HO (non usato per scegliere) | 53 | 2.30 | 17.5 | 100% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.05
- **NO** PF OOS >= 1.15 -> 0.81
- OK  operazioni IS+OOS >= 200 -> 363
- **NO** anni positivi >= 60% -> 0.37
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.83
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.17
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [90, 34]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.98
- entry.k x0.8 = 0.96 -> PF 0.93
- entry.k x1.2 = 1.44 -> PF 0.87
- entry.k x1.4 = 1.68 -> PF 0.72
- exit.stop_atr x0.6 = 0.9 -> PF 0.94
- exit.stop_atr x0.8 = 1.2 -> PF 0.99
- exit.stop_atr x1.2 = 1.8 -> PF 0.97
- exit.stop_atr x1.4 = 2.1 -> PF 0.95
- exit.time_bars x0.6 = 2 -> PF 0.81
- exit.time_bars x0.8 = 2 -> PF 0.81
- exit.time_bars x1.2 = 4 -> PF 1.03
- exit.time_bars x1.4 = 4 -> PF 1.03

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.