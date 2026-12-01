# Tribunale: M5_SPXUSD_RSIPB_opt su SPXUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2011, 2017), (2018, 2022), (2023, 2026)). Contatore prove: candidato n. 87 in totale, n. 11 della famiglia `rsi_SPXUSD` (rango casuale richiesto 98.5).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 97 | 1.87 | 35.2 | 86% |
| OOS | 62 | 1.14 | 5.0 | 40% |
| HO (non usato per scegliere) | 56 | 1.55 | 14.2 | 100% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.87
- **NO** PF OOS >= 1.15 -> 1.14
- **NO** operazioni IS+OOS >= 200 -> 159
- OK  anni positivi >= 60% -> 0.67
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.36
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 98.5 in IS e OOS (CANCELLO DURO) -> [100, 63]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.13
- entry.n x0.8 = 11 -> PF 1.33
- entry.n x1.2 = 17 -> PF 1.52
- entry.n x1.4 = 20 -> PF 1.68
- entry.p1 x0.6 = 18 -> PF 1.39
- entry.p1 x0.8 = 24 -> PF 1.59
- entry.p1 x1.2 = 36 -> PF 1.31
- entry.p1 x1.4 = 42 -> PF 1.11
- exit.stop_atr x0.6 = 1.2 -> PF 1.24
- exit.stop_atr x0.8 = 1.6 -> PF 1.35
- exit.stop_atr x1.2 = 2.4 -> PF 1.39
- exit.stop_atr x1.4 = 2.8 -> PF 1.36
- exit.time_bars x0.6 = 11 -> PF 1.56
- exit.time_bars x0.8 = 14 -> PF 1.48
- exit.time_bars x1.2 = 22 -> PF 1.42
- exit.time_bars x1.4 = 25 -> PF 1.46

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.