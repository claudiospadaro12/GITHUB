# Tribunale: CMT_Mais_FADE su CMD_Mais (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 175 in totale, n. 2 della famiglia `thrust_CMD_Mais` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 248 | 0.78 | -21.7 | 27% |
| OOS | 158 | 0.98 | -1.3 | 38% |
| HO (non usato per scegliere) | 72 | 0.97 | -0.8 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.78
- **NO** PF OOS >= 1.15 -> 0.98
- OK  operazioni IS+OOS >= 200 -> 406
- **NO** anni positivi >= 60% -> 0.32
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.75
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [11, 79]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.87
- entry.k x0.8 = 0.96 -> PF 0.94
- entry.k x1.2 = 1.44 -> PF 0.68
- entry.k x1.4 = 1.68 -> PF 0.84
- exit.stop_atr x0.6 = 0.9 -> PF 0.86
- exit.stop_atr x0.8 = 1.2 -> PF 0.87
- exit.stop_atr x1.2 = 1.8 -> PF 0.86
- exit.stop_atr x1.4 = 2.1 -> PF 0.88
- exit.time_bars x0.6 = 2 -> PF 0.90
- exit.time_bars x0.8 = 2 -> PF 0.90
- exit.time_bars x1.2 = 4 -> PF 0.83
- exit.time_bars x1.4 = 4 -> PF 0.83

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.