# Tribunale: M5_NASUSD_RSIPB_opt su NASUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2011, 2017), (2018, 2022), (2023, 2026)). Contatore prove: candidato n. 138 in totale, n. 22 della famiglia `rsi_NASUSD` (rango casuale richiesto 99.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 126 | 1.30 | 19.5 | 71% |
| OOS | 73 | 1.09 | 3.6 | 40% |
| HO (non usato per scegliere) | 62 | 0.94 | -2.0 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.3
- **NO** PF OOS >= 1.15 -> 1.09
- **NO** operazioni IS+OOS >= 200 -> 199
- **NO** anni positivi >= 60% -> 0.58
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.11
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.88
- **NO** ingressi casuali: rango >= 99.0 in IS e OOS (CANCELLO DURO) -> [93, 44]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.98
- entry.n x0.8 = 11 -> PF 1.11
- entry.n x1.2 = 17 -> PF 1.36
- entry.n x1.4 = 20 -> PF 1.21
- entry.p1 x0.6 = 18 -> PF 1.39
- entry.p1 x0.8 = 24 -> PF 1.18
- entry.p1 x1.2 = 36 -> PF 1.02
- entry.p1 x1.4 = 42 -> PF 0.96
- exit.stop_atr x0.6 = 1.2 -> PF 1.06
- exit.stop_atr x0.8 = 1.6 -> PF 1.16
- exit.stop_atr x1.2 = 2.4 -> PF 1.15
- exit.stop_atr x1.4 = 2.8 -> PF 1.13
- exit.time_bars x0.6 = 11 -> PF 1.31
- exit.time_bars x0.8 = 14 -> PF 1.17
- exit.time_bars x1.2 = 22 -> PF 1.32
- exit.time_bars x1.4 = 25 -> PF 1.39

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.