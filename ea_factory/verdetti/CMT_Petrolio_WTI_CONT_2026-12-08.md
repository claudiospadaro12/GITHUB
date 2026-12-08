# Tribunale: CMT_Petrolio_WTI_CONT su CMD_Petrolio_WTI (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 178 in totale, n. 1 della famiglia `thrust_CMD_Petrolio_WTI` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 164 | 0.88 | -6.0 | 36% |
| OOS | 124 | 1.06 | 2.3 | 50% |
| HO (non usato per scegliere) | 57 | 0.81 | -4.2 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.88
- **NO** PF OOS >= 1.15 -> 1.06
- OK  operazioni IS+OOS >= 200 -> 288
- **NO** anni positivi >= 60% -> 0.42
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.86
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.5
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [46, 79]

## Plateau (PF IS+OOS dei vicini)

- entry.k x0.6 = 0.72 -> PF 0.84
- entry.k x0.8 = 0.96 -> PF 0.84
- entry.k x1.2 = 1.44 -> PF 1.18
- entry.k x1.4 = 1.68 -> PF 1.44
- exit.stop_atr x0.6 = 0.9 -> PF 0.85
- exit.stop_atr x0.8 = 1.2 -> PF 0.92
- exit.stop_atr x1.2 = 1.8 -> PF 0.92
- exit.stop_atr x1.4 = 2.1 -> PF 0.88
- exit.time_bars x0.6 = 2 -> PF 1.00
- exit.time_bars x0.8 = 2 -> PF 1.00
- exit.time_bars x1.2 = 4 -> PF 1.19
- exit.time_bars x1.4 = 4 -> PF 1.19

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.