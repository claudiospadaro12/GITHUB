# Tribunale: L2_FX_EURGBP_RSI14PB_H4 su FX_EURGBP (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 29 in totale, n. 1 della famiglia `rsi_FX_EURGBP` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 136 | 1.48 | 26.3 | 80% |
| OOS | 95 | 0.95 | -2.2 | 50% |
| HO (non usato per scegliere) | 38 | 1.11 | 1.9 | 75% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.48
- **NO** PF OOS >= 1.15 -> 0.95
- OK  operazioni IS+OOS >= 200 -> 231
- OK  anni positivi >= 60% -> 0.67
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.13
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [100, 45]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.03
- entry.n x0.8 = 11 -> PF 1.12
- entry.n x1.2 = 17 -> PF 1.06
- entry.n x1.4 = 20 -> PF 1.03
- entry.p1 x0.6 = 18 -> PF 1.25
- entry.p1 x0.8 = 24 -> PF 1.27
- entry.p1 x1.2 = 36 -> PF 1.22
- entry.p1 x1.4 = 42 -> PF 1.09
- exit.stop_atr x0.6 = 1.2 -> PF 1.09
- exit.stop_atr x0.8 = 1.6 -> PF 1.11
- exit.stop_atr x1.2 = 2.4 -> PF 1.04
- exit.stop_atr x1.4 = 2.8 -> PF 1.14
- exit.time_bars x0.6 = 11 -> PF 1.16
- exit.time_bars x0.8 = 14 -> PF 1.26
- exit.time_bars x1.2 = 22 -> PF 1.17
- exit.time_bars x1.4 = 25 -> PF 1.19

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.