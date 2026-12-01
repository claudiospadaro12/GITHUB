# Tribunale: M5_SPXUSD_RSIPB_opt su SPXUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2011, 2017), (2018, 2022), (2023, 2026)). Contatore prove: candidato n. 139 in totale, n. 22 della famiglia `rsi_SPXUSD` (rango casuale richiesto 99.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 106 | 1.80 | 34.5 | 100% |
| OOS | 73 | 1.04 | 1.5 | 40% |
| HO (non usato per scegliere) | 58 | 1.41 | 10.6 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.8
- **NO** PF OOS >= 1.15 -> 1.04
- **NO** operazioni IS+OOS >= 200 -> 179
- OK  anni positivi >= 60% -> 0.75
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.28
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.94
- **NO** ingressi casuali: rango >= 99.0 in IS e OOS (CANCELLO DURO) -> [100, 60]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.05
- entry.n x0.8 = 11 -> PF 1.20
- entry.n x1.2 = 17 -> PF 1.42
- entry.n x1.4 = 20 -> PF 1.42
- entry.p1 x0.6 = 18 -> PF 1.49
- entry.p1 x0.8 = 24 -> PF 1.16
- entry.p1 x1.2 = 36 -> PF 1.13
- entry.p1 x1.4 = 42 -> PF 0.98
- exit.stop_atr x0.6 = 1.2 -> PF 1.27
- exit.stop_atr x0.8 = 1.6 -> PF 1.37
- exit.stop_atr x1.2 = 2.4 -> PF 1.40
- exit.stop_atr x1.4 = 2.8 -> PF 1.47
- exit.time_bars x0.6 = 11 -> PF 1.41
- exit.time_bars x0.8 = 14 -> PF 1.39
- exit.time_bars x1.2 = 22 -> PF 1.37
- exit.time_bars x1.4 = 25 -> PF 1.43

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.