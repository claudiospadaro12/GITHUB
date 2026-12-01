# Tribunale: L2_FX_EURUSD_RSI14PB_H4 su FX_EURUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 91 in totale, n. 2 della famiglia `rsi_FX_EURUSD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 171 | 0.68 | -29.2 | 10% |
| OOS | 137 | 1.03 | 1.6 | 50% |
| HO (non usato per scegliere) | 61 | 0.75 | -8.0 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.68
- **NO** PF OOS >= 1.15 -> 1.03
- OK  operazioni IS+OOS >= 200 -> 308
- **NO** anni positivi >= 60% -> 0.28
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.79
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.0
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [0, 53]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.94
- entry.n x0.8 = 11 -> PF 0.88
- entry.n x1.2 = 17 -> PF 0.78
- entry.n x1.4 = 20 -> PF 0.63
- entry.p1 x0.6 = 18 -> PF 0.84
- entry.p1 x0.8 = 24 -> PF 0.84
- entry.p1 x1.2 = 36 -> PF 0.87
- entry.p1 x1.4 = 42 -> PF 0.90
- exit.stop_atr x0.6 = 1.2 -> PF 0.99
- exit.stop_atr x0.8 = 1.6 -> PF 0.87
- exit.stop_atr x1.2 = 2.4 -> PF 0.93
- exit.stop_atr x1.4 = 2.8 -> PF 0.91
- exit.time_bars x0.6 = 11 -> PF 0.88
- exit.time_bars x0.8 = 14 -> PF 0.92
- exit.time_bars x1.2 = 22 -> PF 0.85
- exit.time_bars x1.4 = 25 -> PF 0.89

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.