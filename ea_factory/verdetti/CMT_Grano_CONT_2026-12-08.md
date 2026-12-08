# Tribunale: CMT_Grano_CONT su CMD_Grano (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 172 in totale, n. 1 della famiglia `thrust_CMD_Grano` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 171 | 0.98 | -1.5 | 56% |
| OOS | 137 | 1.11 | 5.3 | 62% |
| HO (non usato per scegliere) | 64 | 0.67 | -8.5 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.98
- **NO** PF OOS >= 1.15 -> 1.11
- OK  operazioni IS+OOS >= 200 -> 308
- **NO** anni positivi >= 60% -> 0.59
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.94
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.67
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [62, 88]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.88
- entry.k x0.8 = 0.96 -> PF 0.95
- entry.k x1.2 = 1.44 -> PF 1.10
- entry.k x1.4 = 1.68 -> PF 1.09
- exit.stop_atr x0.6 = 0.9 -> PF 1.03
- exit.stop_atr x0.8 = 1.2 -> PF 1.04
- exit.stop_atr x1.2 = 1.8 -> PF 1.09
- exit.stop_atr x1.4 = 2.1 -> PF 1.11
- exit.time_bars x0.6 = 2 -> PF 0.93
- exit.time_bars x0.8 = 2 -> PF 0.93
- exit.time_bars x1.2 = 4 -> PF 1.06
- exit.time_bars x1.4 = 4 -> PF 1.06

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.