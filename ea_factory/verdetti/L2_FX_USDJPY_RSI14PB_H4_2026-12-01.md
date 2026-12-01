# Tribunale: L2_FX_USDJPY_RSI14PB_H4 su FX_USDJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 37 in totale, n. 1 della famiglia `rsi_FX_USDJPY` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 141 | 1.35 | 20.8 | 80% |
| OOS | 121 | 1.00 | -0.0 | 50% |
| HO (non usato per scegliere) | 58 | 0.74 | -8.6 | 25% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.35
- **NO** PF OOS >= 1.15 -> 1.0
- OK  operazioni IS+OOS >= 200 -> 262
- OK  anni positivi >= 60% -> 0.67
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.1
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.69
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [98, 57]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.99
- entry.n x0.8 = 11 -> PF 1.00
- entry.n x1.2 = 17 -> PF 1.11
- entry.n x1.4 = 20 -> PF 0.80
- entry.p1 x0.6 = 18 -> PF 1.00
- entry.p1 x0.8 = 24 -> PF 1.10
- entry.p1 x1.2 = 36 -> PF 1.05
- entry.p1 x1.4 = 42 -> PF 0.98
- exit.stop_atr x0.6 = 1.2 -> PF 1.18
- exit.stop_atr x0.8 = 1.6 -> PF 1.23
- exit.stop_atr x1.2 = 2.4 -> PF 1.17
- exit.stop_atr x1.4 = 2.8 -> PF 1.23
- exit.time_bars x0.6 = 11 -> PF 1.19
- exit.time_bars x0.8 = 14 -> PF 1.21
- exit.time_bars x1.2 = 22 -> PF 1.14
- exit.time_bars x1.4 = 25 -> PF 1.23

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.