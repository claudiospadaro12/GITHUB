# Tribunale: CMT_Zucchero_FADE su CMD_Zucchero (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 185 in totale, n. 2 della famiglia `thrust_CMD_Zucchero` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 217 | 0.71 | -25.6 | 9% |
| OOS | 145 | 0.91 | -3.8 | 38% |
| HO (non usato per scegliere) | 56 | 0.30 | -21.9 | 0% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.71
- **NO** PF OOS >= 1.15 -> 0.91
- OK  operazioni IS+OOS >= 200 -> 362
- **NO** anni positivi >= 60% -> 0.21
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.69
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.08
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [8, 58]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.74
- entry.k x0.8 = 0.96 -> PF 0.83
- entry.k x1.2 = 1.44 -> PF 0.89
- entry.k x1.4 = 1.68 -> PF 1.08
- exit.stop_atr x0.6 = 0.9 -> PF 0.78
- exit.stop_atr x0.8 = 1.2 -> PF 0.82
- exit.stop_atr x1.2 = 1.8 -> PF 0.78
- exit.stop_atr x1.4 = 2.1 -> PF 0.77
- exit.time_bars x0.6 = 2 -> PF 0.95
- exit.time_bars x0.8 = 2 -> PF 0.95
- exit.time_bars x1.2 = 4 -> PF 0.79
- exit.time_bars x1.4 = 4 -> PF 0.79

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.