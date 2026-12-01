# Tribunale: L2_FX_GBPJPY_RSI14PB_H4 su FX_GBPJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 32 in totale, n. 1 della famiglia `rsi_FX_GBPJPY` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 150 | 1.28 | 18.1 | 60% |
| OOS | 126 | 0.75 | -17.9 | 38% |
| HO (non usato per scegliere) | 51 | 2.38 | 21.9 | 100% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.28
- **NO** PF OOS >= 1.15 -> 0.75
- OK  operazioni IS+OOS >= 200 -> 276
- **NO** anni positivi >= 60% -> 0.5
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.95
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.75
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [87, 5]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.95
- entry.n x0.8 = 11 -> PF 0.96
- entry.n x1.2 = 17 -> PF 1.05
- entry.n x1.4 = 20 -> PF 1.11
- entry.p1 x0.6 = 18 -> PF 1.10
- entry.p1 x0.8 = 24 -> PF 1.12
- entry.p1 x1.2 = 36 -> PF 1.01
- entry.p1 x1.4 = 42 -> PF 0.99
- exit.stop_atr x0.6 = 1.2 -> PF 1.01
- exit.stop_atr x0.8 = 1.6 -> PF 1.01
- exit.stop_atr x1.2 = 2.4 -> PF 1.06
- exit.stop_atr x1.4 = 2.8 -> PF 1.02
- exit.time_bars x0.6 = 11 -> PF 1.02
- exit.time_bars x0.8 = 14 -> PF 1.03
- exit.time_bars x1.2 = 22 -> PF 0.98
- exit.time_bars x1.4 = 25 -> PF 1.02

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.