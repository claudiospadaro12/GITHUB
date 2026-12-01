# Tribunale: L2_NASUSD_RSI14PB_H4 su NASUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2011, 2017), (2018, 2022), (2023, 2026)). Contatore prove: candidato n. 38 in totale, n. 1 della famiglia `rsi_NASUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 114 | 1.33 | 18.3 | 71% |
| OOS | 69 | 1.24 | 8.4 | 60% |
| HO (non usato per scegliere) | 61 | 1.31 | 9.1 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.33
- OK  PF OOS >= 1.15 -> 1.24
- **NO** operazioni IS+OOS >= 200 -> 183
- OK  anni positivi >= 60% -> 0.67
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.19
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [92, 67]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.07
- entry.n x0.8 = 11 -> PF 1.28
- entry.n x1.2 = 17 -> PF 1.62
- entry.n x1.4 = 20 -> PF 1.43
- entry.p1 x0.6 = 18 -> PF 1.89
- entry.p1 x0.8 = 24 -> PF 1.27
- entry.p1 x1.2 = 36 -> PF 1.12
- entry.p1 x1.4 = 42 -> PF 1.04
- exit.stop_atr x0.6 = 1.2 -> PF 1.18
- exit.stop_atr x0.8 = 1.6 -> PF 1.20
- exit.stop_atr x1.2 = 2.4 -> PF 1.30
- exit.stop_atr x1.4 = 2.8 -> PF 1.30
- exit.time_bars x0.6 = 11 -> PF 1.42
- exit.time_bars x0.8 = 14 -> PF 1.29
- exit.time_bars x1.2 = 22 -> PF 1.36
- exit.time_bars x1.4 = 25 -> PF 1.40

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.