# Tribunale: CMT_Gas_naturale_CONT su CMD_Gas_naturale (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 168 in totale, n. 1 della famiglia `thrust_CMD_Gas_naturale` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 190 | 0.94 | -3.1 | 36% |
| OOS | 143 | 0.93 | -3.1 | 25% |
| HO (non usato per scegliere) | 68 | 0.90 | -2.5 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.94
- **NO** PF OOS >= 1.15 -> 0.93
- OK  operazioni IS+OOS >= 200 -> 333
- **NO** anni positivi >= 60% -> 0.32
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.82
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.08
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [68, 66]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.81
- entry.k x0.8 = 0.96 -> PF 0.91
- entry.k x1.2 = 1.44 -> PF 1.14
- entry.k x1.4 = 1.68 -> PF 0.92
- exit.stop_atr x0.6 = 0.9 -> PF 0.94
- exit.stop_atr x0.8 = 1.2 -> PF 0.88
- exit.stop_atr x1.2 = 1.8 -> PF 0.89
- exit.stop_atr x1.4 = 2.1 -> PF 0.84
- exit.time_bars x0.6 = 2 -> PF 0.77
- exit.time_bars x0.8 = 2 -> PF 0.77
- exit.time_bars x1.2 = 4 -> PF 0.84
- exit.time_bars x1.4 = 4 -> PF 0.84

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.