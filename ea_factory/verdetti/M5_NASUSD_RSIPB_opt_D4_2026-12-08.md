# Tribunale: M5_NASUSD_RSIPB_opt_D4 su NASUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2011, 2017), (2018, 2022), (2023, 2026)). Contatore prove: candidato n. 165 in totale, n. 30 della famiglia `rsi_NASUSD` (rango casuale richiesto 99.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 123 | 1.46 | 30.3 | 86% |
| OOS | 73 | 1.29 | 12.0 | 60% |
| HO (non usato per scegliere) | 61 | 1.01 | 0.4 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.46
- OK  PF OOS >= 1.15 -> 1.29
- **NO** operazioni IS+OOS >= 200 -> 196
- OK  anni positivi >= 60% -> 0.75
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.27
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 99.0 in IS e OOS (CANCELLO DURO) -> [99, 67]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.08
- entry.n x0.8 = 11 -> PF 1.16
- entry.n x1.2 = 17 -> PF 1.49
- entry.n x1.4 = 20 -> PF 1.26
- entry.p1 x0.6 = 18 -> PF 1.69
- entry.p1 x0.8 = 24 -> PF 1.22
- entry.p1 x1.2 = 36 -> PF 1.10
- entry.p1 x1.4 = 42 -> PF 1.02
- exit.stop_atr x0.6 = 1.2 -> PF 1.08
- exit.stop_atr x0.8 = 1.6 -> PF 1.22
- exit.stop_atr x1.2 = 2.4 -> PF 1.26
- exit.stop_atr x1.4 = 2.8 -> PF 1.19
- exit.time_bars x0.6 = 18 -> PF 1.22
- exit.time_bars x0.8 = 24 -> PF 1.37
- exit.time_bars x1.2 = 36 -> PF 1.40
- exit.time_bars x1.4 = 42 -> PF 1.38

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.