# Tribunale: CMT_Soia_FADE su CMD_Soia (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 183 in totale, n. 2 della famiglia `thrust_CMD_Soia` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 276 | 0.77 | -26.9 | 0% |
| OOS | 169 | 0.86 | -8.3 | 50% |
| HO (non usato per scegliere) | 78 | 1.24 | 6.1 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.77
- **NO** PF OOS >= 1.15 -> 0.86
- OK  operazioni IS+OOS >= 200 -> 445
- **NO** anni positivi >= 60% -> 0.21
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.7
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [7, 56]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.86
- entry.k x0.8 = 0.96 -> PF 0.84
- entry.k x1.2 = 1.44 -> PF 0.89
- entry.k x1.4 = 1.68 -> PF 0.76
- exit.stop_atr x0.6 = 0.9 -> PF 0.84
- exit.stop_atr x0.8 = 1.2 -> PF 0.85
- exit.stop_atr x1.2 = 1.8 -> PF 0.81
- exit.stop_atr x1.4 = 2.1 -> PF 0.81
- exit.time_bars x0.6 = 2 -> PF 0.77
- exit.time_bars x0.8 = 2 -> PF 0.77
- exit.time_bars x1.2 = 4 -> PF 0.73
- exit.time_bars x1.4 = 4 -> PF 0.73

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.