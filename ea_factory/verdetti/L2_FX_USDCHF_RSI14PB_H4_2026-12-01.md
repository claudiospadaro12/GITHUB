# Tribunale: L2_FX_USDCHF_RSI14PB_H4 su FX_USDCHF (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 36 in totale, n. 1 della famiglia `rsi_FX_USDCHF` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 133 | 0.85 | -9.5 | 30% |
| OOS | 90 | 1.03 | 1.2 | 50% |
| HO (non usato per scegliere) | 52 | 1.71 | 14.1 | 100% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.85
- **NO** PF OOS >= 1.15 -> 1.03
- OK  operazioni IS+OOS >= 200 -> 223
- **NO** anni positivi >= 60% -> 0.39
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.85
- **NO** plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.19
- **NO** ingressi casuali: rango >= 95.0 in IS e OOS (CANCELLO DURO) -> [13, 80]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.00
- entry.n x0.8 = 11 -> PF 0.96
- entry.n x1.2 = 17 -> PF 0.93
- entry.n x1.4 = 20 -> PF 0.74
- entry.p1 x0.6 = 18 -> PF 1.01
- entry.p1 x0.8 = 24 -> PF 0.93
- entry.p1 x1.2 = 36 -> PF 1.00
- entry.p1 x1.4 = 42 -> PF 1.06
- exit.stop_atr x0.6 = 1.2 -> PF 0.96
- exit.stop_atr x0.8 = 1.6 -> PF 0.91
- exit.stop_atr x1.2 = 2.4 -> PF 0.92
- exit.stop_atr x1.4 = 2.8 -> PF 0.85
- exit.time_bars x0.6 = 11 -> PF 1.02
- exit.time_bars x0.8 = 14 -> PF 0.89
- exit.time_bars x1.2 = 22 -> PF 0.93
- exit.time_bars x1.4 = 25 -> PF 0.91

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.