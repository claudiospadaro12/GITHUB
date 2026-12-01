# Tribunale: L2_FX_USDJPY_RSI14PB_H4 su FX_USDJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 97 in totale, n. 2 della famiglia `rsi_FX_USDJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 170 | 1.17 | 12.6 | 80% |
| OOS | 148 | 0.92 | -6.1 | 38% |
| HO (non usato per scegliere) | 73 | 0.71 | -11.9 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.17
- **NO** PF OOS >= 1.15 -> 0.92
- OK  operazioni IS+OOS >= 200 -> 318
- OK  anni positivi >= 60% -> 0.61
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.98
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.44
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [89, 42]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.93
- entry.n x0.8 = 11 -> PF 0.91
- entry.n x1.2 = 17 -> PF 0.95
- entry.n x1.4 = 20 -> PF 0.77
- entry.p1 x0.6 = 18 -> PF 0.87
- entry.p1 x0.8 = 24 -> PF 0.94
- entry.p1 x1.2 = 36 -> PF 0.95
- entry.p1 x1.4 = 42 -> PF 0.92
- exit.stop_atr x0.6 = 1.2 -> PF 0.98
- exit.stop_atr x0.8 = 1.6 -> PF 1.09
- exit.stop_atr x1.2 = 2.4 -> PF 1.12
- exit.stop_atr x1.4 = 2.8 -> PF 1.16
- exit.time_bars x0.6 = 11 -> PF 1.03
- exit.time_bars x0.8 = 14 -> PF 1.07
- exit.time_bars x1.2 = 22 -> PF 1.00
- exit.time_bars x1.4 = 25 -> PF 1.08

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.