# Tribunale: L2_FX_AUDUSD_RSI14PB_H4 su FX_AUDUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 28 in totale, n. 1 della famiglia `rsi_FX_AUDUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 128 | 0.92 | -5.3 | 40% |
| OOS | 97 | 1.55 | 20.5 | 62% |
| HO (non usato per scegliere) | 53 | 1.15 | 3.8 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.92
- OK  PF OOS >= 1.15 -> 1.55
- OK  operazioni IS+OOS >= 200 -> 225
- **NO** anni positivi >= 60% -> 0.5
- **NO** costi x2: PF IS+OOS >= 1.10 -> 1.08
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.88
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [29, 99]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.02
- entry.n x0.8 = 11 -> PF 1.10
- entry.n x1.2 = 17 -> PF 1.07
- entry.n x1.4 = 20 -> PF 0.93
- entry.p1 x0.6 = 18 -> PF 1.19
- entry.p1 x0.8 = 24 -> PF 1.08
- entry.p1 x1.2 = 36 -> PF 1.10
- entry.p1 x1.4 = 42 -> PF 1.06
- exit.stop_atr x0.6 = 1.2 -> PF 0.97
- exit.stop_atr x0.8 = 1.6 -> PF 1.16
- exit.stop_atr x1.2 = 2.4 -> PF 1.14
- exit.stop_atr x1.4 = 2.8 -> PF 1.15
- exit.time_bars x0.6 = 11 -> PF 1.11
- exit.time_bars x0.8 = 14 -> PF 1.17
- exit.time_bars x1.2 = 22 -> PF 1.13
- exit.time_bars x1.4 = 25 -> PF 1.15

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.