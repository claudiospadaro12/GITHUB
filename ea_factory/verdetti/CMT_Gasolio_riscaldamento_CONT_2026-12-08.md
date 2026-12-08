# Tribunale: CMT_Gasolio_riscaldamento_CONT su CMD_Gasolio_riscaldamento (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 170 in totale, n. 1 della famiglia `thrust_CMD_Gasolio_riscaldamento` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 196 | 0.89 | -7.0 | 27% |
| OOS | 133 | 0.69 | -15.6 | 38% |
| HO (non usato per scegliere) | 62 | 1.03 | 0.6 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.89
- **NO** PF OOS >= 1.15 -> 0.69
- OK  operazioni IS+OOS >= 200 -> 329
- **NO** anni positivi >= 60% -> 0.32
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.72
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [53, 9]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.83
- entry.k x0.8 = 0.96 -> PF 0.75
- entry.k x1.2 = 1.44 -> PF 0.92
- entry.k x1.4 = 1.68 -> PF 0.92
- exit.stop_atr x0.6 = 0.9 -> PF 0.81
- exit.stop_atr x0.8 = 1.2 -> PF 0.86
- exit.stop_atr x1.2 = 1.8 -> PF 0.85
- exit.stop_atr x1.4 = 2.1 -> PF 0.87
- exit.time_bars x0.6 = 2 -> PF 0.87
- exit.time_bars x0.8 = 2 -> PF 0.87
- exit.time_bars x1.2 = 4 -> PF 0.89
- exit.time_bars x1.4 = 4 -> PF 0.89

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.