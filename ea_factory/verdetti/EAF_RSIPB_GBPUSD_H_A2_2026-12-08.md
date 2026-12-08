# Tribunale: EAF_RSIPB_GBPUSD_H_A2 su FX_GBPUSD (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 161 in totale, n. 23 della famiglia `rsi_FX_GBPUSD` (rango casuale richiesto 99.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 171 | 1.29 | 19.2 | 70% |
| OOS | 131 | 1.35 | 16.8 | 75% |
| HO (non usato per scegliere) | 56 | 1.29 | 6.0 | 100% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.29
- OK  PF OOS >= 1.15 -> 1.35
- OK  operazioni IS+OOS >= 200 -> 302
- OK  anni positivi >= 60% -> 0.72
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.26
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 99.0 in IS e OOS (CANCELLO DURO) -> [98, 99]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.00
- entry.n x0.8 = 11 -> PF 1.05
- entry.n x1.2 = 17 -> PF 1.14
- entry.n x1.4 = 20 -> PF 1.19
- entry.p1 x0.6 = 18 -> PF 1.56
- entry.p1 x0.8 = 24 -> PF 1.40
- entry.p1 x1.2 = 36 -> PF 1.14
- entry.p1 x1.4 = 42 -> PF 1.16
- exit.stop_atr x0.6 = 1.2 -> PF 1.14
- exit.stop_atr x0.8 = 1.6 -> PF 1.21
- exit.stop_atr x1.2 = 2.4 -> PF 1.30
- exit.stop_atr x1.4 = 2.8 -> PF 1.13
- exit.time_bars x0.6 = 11 -> PF 1.22
- exit.time_bars x0.8 = 14 -> PF 1.25
- exit.time_bars x1.2 = 22 -> PF 1.32
- exit.time_bars x1.4 = 25 -> PF 1.29

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.