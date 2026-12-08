# Tribunale: M5_FX_USDCAD_RSIPB_opt_B2 su FX_USDCAD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 162 in totale, n. 28 della famiglia `rsi_FX_USDCAD` (rango casuale richiesto 99.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 145 | 1.36 | 19.4 | 80% |
| OOS | 115 | 1.12 | 5.9 | 50% |
| HO (non usato per scegliere) | 58 | 0.83 | -5.1 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.36
- **NO** PF OOS >= 1.15 -> 1.12
- OK  operazioni IS+OOS >= 200 -> 260
- OK  anni positivi >= 60% -> 0.67
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.17
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.94
- **NO** ingressi casuali: rango >= 99.0 in IS e OOS (CANCELLO DURO) -> [99, 93]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.97
- entry.n x0.8 = 11 -> PF 1.08
- entry.n x1.2 = 17 -> PF 1.03
- entry.n x1.4 = 20 -> PF 1.01
- entry.p1 x0.6 = 18 -> PF 1.12
- entry.p1 x0.8 = 24 -> PF 1.08
- entry.p1 x1.2 = 36 -> PF 1.08
- entry.p1 x1.4 = 42 -> PF 1.02
- exit.stop_atr x0.6 = 1.2 -> PF 1.14
- exit.stop_atr x0.8 = 1.6 -> PF 1.16
- exit.stop_atr x1.2 = 2.4 -> PF 1.32
- exit.stop_atr x1.4 = 2.8 -> PF 1.25
- exit.time_bars x0.6 = 11 -> PF 1.17
- exit.time_bars x0.8 = 14 -> PF 1.23
- exit.time_bars x1.2 = 22 -> PF 1.25
- exit.time_bars x1.4 = 25 -> PF 1.23

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.