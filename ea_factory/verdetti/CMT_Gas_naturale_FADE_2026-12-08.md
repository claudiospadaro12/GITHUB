# Tribunale: CMT_Gas_naturale_FADE su CMD_Gas_naturale (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 169 in totale, n. 2 della famiglia `thrust_CMD_Gas_naturale` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 193 | 0.80 | -13.0 | 36% |
| OOS | 142 | 0.94 | -2.7 | 50% |
| HO (non usato per scegliere) | 66 | 0.51 | -13.6 | 0% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.8
- **NO** PF OOS >= 1.15 -> 0.94
- OK  operazioni IS+OOS >= 200 -> 335
- **NO** anni positivi >= 60% -> 0.42
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.76
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.08
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [29, 68]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 1.02
- entry.k x0.8 = 0.96 -> PF 0.86
- entry.k x1.2 = 1.44 -> PF 0.73
- entry.k x1.4 = 1.68 -> PF 0.76
- exit.stop_atr x0.6 = 0.9 -> PF 0.87
- exit.stop_atr x0.8 = 1.2 -> PF 0.83
- exit.stop_atr x1.2 = 1.8 -> PF 0.89
- exit.stop_atr x1.4 = 2.1 -> PF 0.86
- exit.time_bars x0.6 = 2 -> PF 0.90
- exit.time_bars x0.8 = 2 -> PF 0.90
- exit.time_bars x1.2 = 4 -> PF 0.97
- exit.time_bars x1.4 = 4 -> PF 0.97

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.