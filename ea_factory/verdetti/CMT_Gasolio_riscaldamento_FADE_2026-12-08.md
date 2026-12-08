# Tribunale: CMT_Gasolio_riscaldamento_FADE su CMD_Gasolio_riscaldamento (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 171 in totale, n. 2 della famiglia `thrust_CMD_Gasolio_riscaldamento` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 197 | 0.99 | -0.8 | 45% |
| OOS | 138 | 0.92 | -3.4 | 50% |
| HO (non usato per scegliere) | 66 | 0.75 | -6.4 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.99
- **NO** PF OOS >= 1.15 -> 0.92
- OK  operazioni IS+OOS >= 200 -> 335
- **NO** anni positivi >= 60% -> 0.47
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.86
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.08
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [79, 56]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.88
- entry.k x0.8 = 0.96 -> PF 1.02
- entry.k x1.2 = 1.44 -> PF 0.87
- entry.k x1.4 = 1.68 -> PF 0.74
- exit.stop_atr x0.6 = 0.9 -> PF 0.92
- exit.stop_atr x0.8 = 1.2 -> PF 0.89
- exit.stop_atr x1.2 = 1.8 -> PF 0.90
- exit.stop_atr x1.4 = 2.1 -> PF 0.89
- exit.time_bars x0.6 = 2 -> PF 0.82
- exit.time_bars x0.8 = 2 -> PF 0.82
- exit.time_bars x1.2 = 4 -> PF 0.92
- exit.time_bars x1.4 = 4 -> PF 0.92

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.