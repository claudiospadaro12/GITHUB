# Tribunale: M5_NASUSD_RSIPB_opt su NASUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2011, 2017), (2018, 2022), (2023, 2026)). Contatore prove: candidato n. 86 in totale, n. 11 della famiglia `rsi_NASUSD` (rango casuale richiesto 98.5).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 114 | 1.39 | 22.3 | 71% |
| OOS | 69 | 1.34 | 12.0 | 60% |
| HO (non usato per scegliere) | 60 | 1.00 | -0.0 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.39
- OK  PF OOS >= 1.15 -> 1.34
- **NO** operazioni IS+OOS >= 200 -> 183
- OK  anni positivi >= 60% -> 0.67
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.25
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 98.5 in IS e OOS (CANCELLO DURO) -> [93, 72]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.09
- entry.n x0.8 = 11 -> PF 1.26
- entry.n x1.2 = 17 -> PF 1.59
- entry.n x1.4 = 20 -> PF 1.48
- entry.p1 x0.6 = 18 -> PF 2.22
- entry.p1 x0.8 = 24 -> PF 1.29
- entry.p1 x1.2 = 36 -> PF 1.15
- entry.p1 x1.4 = 42 -> PF 1.04
- exit.stop_atr x0.6 = 1.2 -> PF 1.19
- exit.stop_atr x0.8 = 1.6 -> PF 1.27
- exit.stop_atr x1.2 = 2.4 -> PF 1.28
- exit.stop_atr x1.4 = 2.8 -> PF 1.29
- exit.time_bars x0.6 = 11 -> PF 1.46
- exit.time_bars x0.8 = 14 -> PF 1.31
- exit.time_bars x1.2 = 22 -> PF 1.45
- exit.time_bars x1.4 = 25 -> PF 1.50

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.