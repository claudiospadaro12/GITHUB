# Tribunale: M5_FX_GBPUSD_RSIPB_opt su FX_GBPUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 136 in totale, n. 22 della famiglia `rsi_FX_GBPUSD` (rango casuale richiesto 99.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 195 | 1.12 | 10.2 | 50% |
| OOS | 156 | 1.30 | 17.6 | 75% |
| HO (non usato per scegliere) | 63 | 1.45 | 10.0 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.12
- OK  PF OOS >= 1.15 -> 1.3
- OK  operazioni IS+OOS >= 200 -> 351
- OK  anni positivi >= 60% -> 0.61
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.14
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.88
- **NO** ingressi casuali: rango >= 99.0 in IS e OOS (CANCELLO DURO) -> [93, 99]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.95
- entry.n x0.8 = 11 -> PF 1.02
- entry.n x1.2 = 17 -> PF 1.13
- entry.n x1.4 = 20 -> PF 0.94
- entry.p1 x0.6 = 18 -> PF 1.36
- entry.p1 x0.8 = 24 -> PF 1.27
- entry.p1 x1.2 = 36 -> PF 1.14
- entry.p1 x1.4 = 42 -> PF 1.12
- exit.stop_atr x0.6 = 1.2 -> PF 1.11
- exit.stop_atr x0.8 = 1.6 -> PF 1.15
- exit.stop_atr x1.2 = 2.4 -> PF 1.14
- exit.stop_atr x1.4 = 2.8 -> PF 1.04
- exit.time_bars x0.6 = 11 -> PF 1.20
- exit.time_bars x0.8 = 14 -> PF 1.17
- exit.time_bars x1.2 = 22 -> PF 1.18
- exit.time_bars x1.4 = 25 -> PF 1.17

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.