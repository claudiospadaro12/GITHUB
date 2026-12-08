# Tribunale: CMT_Mais_CONT su CMD_Mais (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 174 in totale, n. 1 della famiglia `thrust_CMD_Mais` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 247 | 1.04 | 3.6 | 64% |
| OOS | 162 | 1.05 | 2.4 | 50% |
| HO (non usato per scegliere) | 72 | 0.84 | -4.1 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.04
- **NO** PF OOS >= 1.15 -> 1.05
- OK  operazioni IS+OOS >= 200 -> 409
- **NO** anni positivi >= 60% -> 0.58
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.91
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.75
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [75, 90]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 1.03
- entry.k x0.8 = 0.96 -> PF 1.03
- entry.k x1.2 = 1.44 -> PF 1.19
- entry.k x1.4 = 1.68 -> PF 1.05
- exit.stop_atr x0.6 = 0.9 -> PF 1.00
- exit.stop_atr x0.8 = 1.2 -> PF 1.00
- exit.stop_atr x1.2 = 1.8 -> PF 1.04
- exit.stop_atr x1.4 = 2.1 -> PF 0.94
- exit.time_bars x0.6 = 2 -> PF 0.85
- exit.time_bars x0.8 = 2 -> PF 0.85
- exit.time_bars x1.2 = 4 -> PF 1.09
- exit.time_bars x1.4 = 4 -> PF 1.09

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.