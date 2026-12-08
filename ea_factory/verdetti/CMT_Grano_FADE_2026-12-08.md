# Tribunale: CMT_Grano_FADE su CMD_Grano (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 173 in totale, n. 2 della famiglia `thrust_CMD_Grano` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 176 | 0.73 | -17.7 | 44% |
| OOS | 143 | 0.74 | -15.3 | 50% |
| HO (non usato per scegliere) | 66 | 1.16 | 2.9 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.73
- **NO** PF OOS >= 1.15 -> 0.74
- OK  operazioni IS+OOS >= 200 -> 319
- **NO** anni positivi >= 60% -> 0.47
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.67
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [7, 16]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.94
- entry.k x0.8 = 0.96 -> PF 0.84
- entry.k x1.2 = 1.44 -> PF 0.65
- entry.k x1.4 = 1.68 -> PF 0.73
- exit.stop_atr x0.6 = 0.9 -> PF 0.76
- exit.stop_atr x0.8 = 1.2 -> PF 0.74
- exit.stop_atr x1.2 = 1.8 -> PF 0.77
- exit.stop_atr x1.4 = 2.1 -> PF 0.80
- exit.time_bars x0.6 = 2 -> PF 0.78
- exit.time_bars x0.8 = 2 -> PF 0.78
- exit.time_bars x1.2 = 4 -> PF 0.75
- exit.time_bars x1.4 = 4 -> PF 0.75

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.