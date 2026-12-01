# Tribunale: L2_FX_GBPJPY_RSI14PB_H4 su FX_GBPJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 92 in totale, n. 2 della famiglia `rsi_FX_GBPJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 165 | 1.21 | 15.0 | 70% |
| OOS | 153 | 0.60 | -37.1 | 12% |
| HO (non usato per scegliere) | 61 | 1.95 | 20.9 | 100% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.21
- **NO** PF OOS >= 1.15 -> 0.6
- OK  operazioni IS+OOS >= 200 -> 318
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.82
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [84, 0]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.89
- entry.n x0.8 = 11 -> PF 0.88
- entry.n x1.2 = 17 -> PF 0.84
- entry.n x1.4 = 20 -> PF 0.93
- entry.p1 x0.6 = 18 -> PF 0.89
- entry.p1 x0.8 = 24 -> PF 0.97
- entry.p1 x1.2 = 36 -> PF 0.90
- entry.p1 x1.4 = 42 -> PF 0.90
- exit.stop_atr x0.6 = 1.2 -> PF 0.89
- exit.stop_atr x0.8 = 1.6 -> PF 0.91
- exit.stop_atr x1.2 = 2.4 -> PF 0.89
- exit.stop_atr x1.4 = 2.8 -> PF 0.87
- exit.time_bars x0.6 = 11 -> PF 0.87
- exit.time_bars x0.8 = 14 -> PF 0.86
- exit.time_bars x1.2 = 22 -> PF 0.87
- exit.time_bars x1.4 = 25 -> PF 0.90

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.