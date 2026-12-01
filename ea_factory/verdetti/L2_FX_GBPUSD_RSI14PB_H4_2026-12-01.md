# Tribunale: L2_FX_GBPUSD_RSI14PB_H4 su FX_GBPUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 33 in totale, n. 1 della famiglia `rsi_FX_GBPUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 156 | 1.21 | 14.4 | 50% |
| OOS | 126 | 1.46 | 22.9 | 75% |
| HO (non usato per scegliere) | 50 | 1.35 | 7.1 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.21
- OK  PF OOS >= 1.15 -> 1.46
- OK  operazioni IS+OOS >= 200 -> 282
- OK  anni positivi >= 60% -> 0.61
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.26
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [92, 100]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.11
- entry.n x0.8 = 11 -> PF 1.20
- entry.n x1.2 = 17 -> PF 1.47
- entry.n x1.4 = 20 -> PF 1.07
- entry.p1 x0.6 = 18 -> PF 1.45
- entry.p1 x0.8 = 24 -> PF 1.33
- entry.p1 x1.2 = 36 -> PF 1.28
- entry.p1 x1.4 = 42 -> PF 1.30
- exit.stop_atr x0.6 = 1.2 -> PF 1.36
- exit.stop_atr x0.8 = 1.6 -> PF 1.45
- exit.stop_atr x1.2 = 2.4 -> PF 1.33
- exit.stop_atr x1.4 = 2.8 -> PF 1.38
- exit.time_bars x0.6 = 11 -> PF 1.43
- exit.time_bars x0.8 = 14 -> PF 1.35
- exit.time_bars x1.2 = 22 -> PF 1.34
- exit.time_bars x1.4 = 25 -> PF 1.32

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.