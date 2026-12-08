# Tribunale: CMT_Petrolio_Brent_CONT su CMD_Petrolio_Brent (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 176 in totale, n. 1 della famiglia `thrust_CMD_Petrolio_Brent` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 166 | 1.06 | 3.4 | 50% |
| OOS | 130 | 0.90 | -4.4 | 50% |
| HO (non usato per scegliere) | 59 | 1.15 | 2.9 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.06
- **NO** PF OOS >= 1.15 -> 0.9
- OK  operazioni IS+OOS >= 200 -> 296
- **NO** anni positivi >= 60% -> 0.5
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.9
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.25
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [86, 45]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.92
- entry.k x0.8 = 0.96 -> PF 0.99
- entry.k x1.2 = 1.44 -> PF 1.13
- entry.k x1.4 = 1.68 -> PF 0.96
- exit.stop_atr x0.6 = 0.9 -> PF 0.95
- exit.stop_atr x0.8 = 1.2 -> PF 0.94
- exit.stop_atr x1.2 = 1.8 -> PF 0.91
- exit.stop_atr x1.4 = 2.1 -> PF 0.94
- exit.time_bars x0.6 = 2 -> PF 0.83
- exit.time_bars x0.8 = 2 -> PF 0.83
- exit.time_bars x1.2 = 4 -> PF 1.03
- exit.time_bars x1.4 = 4 -> PF 1.03

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.