# Tribunale: M5_FX_GBPUSD_RSIPB_opt su FX_GBPUSD (2026-12-01)

**ESITO: PROMUOVI**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 84 in totale, n. 11 della famiglia `rsi_FX_GBPUSD` (rango casuale richiesto 98.5).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 158 | 1.47 | 27.4 | 80% |
| OOS | 127 | 1.73 | 29.7 | 75% |
| HO (non usato per scegliere) | 50 | 1.58 | 10.0 | 75% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.47
- OK  PF OOS >= 1.15 -> 1.73
- OK  operazioni IS+OOS >= 200 -> 285
- OK  anni positivi >= 60% -> 0.78
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.51
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- OK  ingressi casuali: rango >= 98.5 in IS e OOS (CANCELLO DURO) -> [100, 100]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.11
- entry.n x0.8 = 11 -> PF 1.22
- entry.n x1.2 = 17 -> PF 1.49
- entry.n x1.4 = 20 -> PF 1.22
- entry.p1 x0.6 = 18 -> PF 1.78
- entry.p1 x0.8 = 24 -> PF 1.67
- entry.p1 x1.2 = 36 -> PF 1.38
- entry.p1 x1.4 = 42 -> PF 1.37
- exit.stop_atr x0.6 = 1.2 -> PF 1.26
- exit.stop_atr x0.8 = 1.6 -> PF 1.38
- exit.stop_atr x1.2 = 2.4 -> PF 1.42
- exit.stop_atr x1.4 = 2.8 -> PF 1.30
- exit.time_bars x0.6 = 11 -> PF 1.58
- exit.time_bars x0.8 = 14 -> PF 1.49
- exit.time_bars x1.2 = 22 -> PF 1.51
- exit.time_bars x1.4 = 25 -> PF 1.48

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.