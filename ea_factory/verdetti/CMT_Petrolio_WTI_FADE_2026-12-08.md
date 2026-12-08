# Tribunale: CMT_Petrolio_WTI_FADE su CMD_Petrolio_WTI (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 179 in totale, n. 2 della famiglia `thrust_CMD_Petrolio_WTI` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 168 | 0.98 | -1.0 | 36% |
| OOS | 126 | 0.71 | -13.0 | 38% |
| HO (non usato per scegliere) | 63 | 1.15 | 3.3 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.98
- **NO** PF OOS >= 1.15 -> 0.71
- OK  operazioni IS+OOS >= 200 -> 294
- **NO** anni positivi >= 60% -> 0.37
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.77
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [73, 9]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.94
- entry.k x0.8 = 0.96 -> PF 0.98
- entry.k x1.2 = 1.44 -> PF 0.68
- entry.k x1.4 = 1.68 -> PF 0.48
- exit.stop_atr x0.6 = 0.9 -> PF 0.77
- exit.stop_atr x0.8 = 1.2 -> PF 0.77
- exit.stop_atr x1.2 = 1.8 -> PF 0.88
- exit.stop_atr x1.4 = 2.1 -> PF 0.89
- exit.time_bars x0.6 = 2 -> PF 0.78
- exit.time_bars x0.8 = 2 -> PF 0.78
- exit.time_bars x1.2 = 4 -> PF 0.80
- exit.time_bars x1.4 = 4 -> PF 0.80

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.