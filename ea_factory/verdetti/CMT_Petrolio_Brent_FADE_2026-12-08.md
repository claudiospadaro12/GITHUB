# Tribunale: CMT_Petrolio_Brent_FADE su CMD_Petrolio_Brent (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 177 in totale, n. 2 della famiglia `thrust_CMD_Petrolio_Brent` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 170 | 0.77 | -15.1 | 25% |
| OOS | 128 | 0.94 | -2.4 | 38% |
| HO (non usato per scegliere) | 65 | 0.82 | -4.5 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.77
- **NO** PF OOS >= 1.15 -> 0.94
- OK  operazioni IS+OOS >= 200 -> 298
- **NO** anni positivi >= 60% -> 0.31
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.77
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [21, 54]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.88
- entry.k x0.8 = 0.96 -> PF 0.82
- entry.k x1.2 = 1.44 -> PF 0.72
- entry.k x1.4 = 1.68 -> PF 0.73
- exit.stop_atr x0.6 = 0.9 -> PF 0.86
- exit.stop_atr x0.8 = 1.2 -> PF 0.88
- exit.stop_atr x1.2 = 1.8 -> PF 0.85
- exit.stop_atr x1.4 = 2.1 -> PF 0.86
- exit.time_bars x0.6 = 2 -> PF 0.97
- exit.time_bars x0.8 = 2 -> PF 0.97
- exit.time_bars x1.2 = 4 -> PF 0.80
- exit.time_bars x1.4 = 4 -> PF 0.80

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.