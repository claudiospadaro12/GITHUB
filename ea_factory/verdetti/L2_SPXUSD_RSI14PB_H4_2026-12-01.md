# Tribunale: L2_SPXUSD_RSI14PB_H4 su SPXUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2011, 2017), (2018, 2022), (2023, 2026)). Contatore prove: candidato n. 39 in totale, n. 1 della famiglia `rsi_SPXUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 97 | 1.78 | 31.3 | 86% |
| OOS | 62 | 0.95 | -1.9 | 40% |
| HO (non usato per scegliere) | 56 | 1.41 | 10.2 | 75% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.78
- **NO** PF OOS >= 1.15 -> 0.95
- **NO** operazioni IS+OOS >= 200 -> 159
- OK  anni positivi >= 60% -> 0.67
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.24
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [100, 38]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.08
- entry.n x0.8 = 11 -> PF 1.20
- entry.n x1.2 = 17 -> PF 1.44
- entry.n x1.4 = 20 -> PF 1.45
- entry.p1 x0.6 = 18 -> PF 1.25
- entry.p1 x0.8 = 24 -> PF 1.35
- entry.p1 x1.2 = 36 -> PF 1.21
- entry.p1 x1.4 = 42 -> PF 1.07
- exit.stop_atr x0.6 = 1.2 -> PF 1.44
- exit.stop_atr x0.8 = 1.6 -> PF 1.44
- exit.stop_atr x1.2 = 2.4 -> PF 1.45
- exit.stop_atr x1.4 = 2.8 -> PF 1.55
- exit.time_bars x0.6 = 11 -> PF 1.45
- exit.time_bars x0.8 = 14 -> PF 1.34
- exit.time_bars x1.2 = 22 -> PF 1.31
- exit.time_bars x1.4 = 25 -> PF 1.37

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.