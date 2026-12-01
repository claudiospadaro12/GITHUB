# Tribunale: L2_FX_GBPUSD_RSI14PB_H4 su FX_GBPUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 93 in totale, n. 12 della famiglia `rsi_FX_GBPUSD` (rango casuale richiesto 98.6).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 193 | 0.93 | -6.6 | 30% |
| OOS | 152 | 1.14 | 9.7 | 62% |
| HO (non usato per scegliere) | 63 | 1.23 | 5.8 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.93
- **NO** PF OOS >= 1.15 -> 1.14
- OK  operazioni IS+OOS >= 200 -> 345
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.98
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.81
- **NO** ingressi casuali: rango >= 98.6 in IS e OOS (CANCELLO DURO) -> [34, 93]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.95
- entry.n x0.8 = 11 -> PF 1.00
- entry.n x1.2 = 17 -> PF 1.08
- entry.n x1.4 = 20 -> PF 0.82
- entry.p1 x0.6 = 18 -> PF 1.13
- entry.p1 x0.8 = 24 -> PF 1.04
- entry.p1 x1.2 = 36 -> PF 1.05
- entry.p1 x1.4 = 42 -> PF 1.06
- exit.stop_atr x0.6 = 1.2 -> PF 1.15
- exit.stop_atr x0.8 = 1.6 -> PF 1.18
- exit.stop_atr x1.2 = 2.4 -> PF 1.04
- exit.stop_atr x1.4 = 2.8 -> PF 1.09
- exit.time_bars x0.6 = 11 -> PF 1.11
- exit.time_bars x0.8 = 14 -> PF 1.08
- exit.time_bars x1.2 = 22 -> PF 1.03
- exit.time_bars x1.4 = 25 -> PF 1.03

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.