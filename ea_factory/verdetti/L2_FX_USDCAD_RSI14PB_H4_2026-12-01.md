# Tribunale: L2_FX_USDCAD_RSI14PB_H4 su FX_USDCAD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 35 in totale, n. 1 della famiglia `rsi_FX_USDCAD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 137 | 1.41 | 20.9 | 80% |
| OOS | 104 | 1.22 | 9.9 | 62% |
| HO (non usato per scegliere) | 50 | 1.02 | 0.4 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.41
- OK  PF OOS >= 1.15 -> 1.22
- OK  operazioni IS+OOS >= 200 -> 241
- OK  anni positivi >= 60% -> 0.72
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.24
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [99, 95]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.08
- entry.n x0.8 = 11 -> PF 1.29
- entry.n x1.2 = 17 -> PF 1.23
- entry.n x1.4 = 20 -> PF 1.19
- entry.p1 x0.6 = 18 -> PF 1.25
- entry.p1 x0.8 = 24 -> PF 1.20
- entry.p1 x1.2 = 36 -> PF 1.19
- entry.p1 x1.4 = 42 -> PF 1.25
- exit.stop_atr x0.6 = 1.2 -> PF 1.45
- exit.stop_atr x0.8 = 1.6 -> PF 1.40
- exit.stop_atr x1.2 = 2.4 -> PF 1.58
- exit.stop_atr x1.4 = 2.8 -> PF 1.53
- exit.time_bars x0.6 = 11 -> PF 1.47
- exit.time_bars x0.8 = 14 -> PF 1.45
- exit.time_bars x1.2 = 22 -> PF 1.38
- exit.time_bars x1.4 = 25 -> PF 1.36

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.