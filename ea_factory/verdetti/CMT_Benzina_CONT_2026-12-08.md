# Tribunale: CMT_Benzina_CONT su CMD_Benzina (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 166 in totale, n. 1 della famiglia `thrust_CMD_Benzina` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 139 | 0.75 | -12.7 | 25% |
| OOS | 132 | 1.16 | 5.3 | 62% |
| HO (non usato per scegliere) | 63 | 1.06 | 1.1 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.75
- OK  PF OOS >= 1.15 -> 1.16
- OK  operazioni IS+OOS >= 200 -> 271
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.83
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [18, 92]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.79
- entry.k x0.8 = 0.96 -> PF 0.88
- entry.k x1.2 = 1.44 -> PF 0.91
- entry.k x1.4 = 1.68 -> PF 0.84
- exit.stop_atr x0.6 = 0.9 -> PF 0.80
- exit.stop_atr x0.8 = 1.2 -> PF 0.93
- exit.stop_atr x1.2 = 1.8 -> PF 0.90
- exit.stop_atr x1.4 = 2.1 -> PF 0.85
- exit.time_bars x0.6 = 2 -> PF 0.89
- exit.time_bars x0.8 = 2 -> PF 0.89
- exit.time_bars x1.2 = 4 -> PF 0.98
- exit.time_bars x1.4 = 4 -> PF 0.98

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.