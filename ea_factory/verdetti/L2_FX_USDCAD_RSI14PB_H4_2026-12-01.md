# Tribunale: L2_FX_USDCAD_RSI14PB_H4 su FX_USDCAD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 95 in totale, n. 12 della famiglia `rsi_FX_USDCAD` (rango casuale richiesto 98.6).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 162 | 1.20 | 13.6 | 50% |
| OOS | 133 | 1.00 | 0.1 | 50% |
| HO (non usato per scegliere) | 70 | 0.90 | -3.4 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.2
- **NO** PF OOS >= 1.15 -> 1.0
- OK  operazioni IS+OOS >= 200 -> 295
- **NO** anni positivi >= 60% -> 0.5
- **NO** costi x2: PF IS+OOS >= 1.10 -> 1.04
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.88
- **NO** ingressi casuali: rango >= 98.6 in IS e OOS (CANCELLO DURO) -> [97, 86]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.95
- entry.n x0.8 = 11 -> PF 1.06
- entry.n x1.2 = 17 -> PF 1.01
- entry.n x1.4 = 20 -> PF 0.86
- entry.p1 x0.6 = 18 -> PF 1.05
- entry.p1 x0.8 = 24 -> PF 1.02
- entry.p1 x1.2 = 36 -> PF 1.03
- entry.p1 x1.4 = 42 -> PF 1.02
- exit.stop_atr x0.6 = 1.2 -> PF 1.19
- exit.stop_atr x0.8 = 1.6 -> PF 1.15
- exit.stop_atr x1.2 = 2.4 -> PF 1.28
- exit.stop_atr x1.4 = 2.8 -> PF 1.25
- exit.time_bars x0.6 = 11 -> PF 1.16
- exit.time_bars x0.8 = 14 -> PF 1.20
- exit.time_bars x1.2 = 22 -> PF 1.15
- exit.time_bars x1.4 = 25 -> PF 1.14

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.