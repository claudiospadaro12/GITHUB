# Tribunale: CMT_Soia_CONT su CMD_Soia (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 182 in totale, n. 1 della famiglia `thrust_CMD_Soia` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 264 | 1.10 | 9.6 | 73% |
| OOS | 163 | 0.77 | -14.0 | 25% |
| HO (non usato per scegliere) | 74 | 0.78 | -6.9 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.1
- **NO** PF OOS >= 1.15 -> 0.77
- OK  operazioni IS+OOS >= 200 -> 427
- **NO** anni positivi >= 60% -> 0.53
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.84
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.5
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [90, 31]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.91
- entry.k x0.8 = 0.96 -> PF 0.92
- entry.k x1.2 = 1.44 -> PF 0.92
- entry.k x1.4 = 1.68 -> PF 1.01
- exit.stop_atr x0.6 = 0.9 -> PF 1.05
- exit.stop_atr x0.8 = 1.2 -> PF 1.01
- exit.stop_atr x1.2 = 1.8 -> PF 1.00
- exit.stop_atr x1.4 = 2.1 -> PF 0.98
- exit.time_bars x0.6 = 2 -> PF 0.98
- exit.time_bars x0.8 = 2 -> PF 0.98
- exit.time_bars x1.2 = 4 -> PF 1.03
- exit.time_bars x1.4 = 4 -> PF 1.03

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.