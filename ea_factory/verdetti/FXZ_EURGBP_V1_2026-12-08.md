# Tribunale: FXZ_EURGBP_V1 su FXD_EURGBP (2026-12-08)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 189 in totale, n. 2 della famiglia `zscore_FXD_EURGBP` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 100 | 1.01 | 0.2 | 36% |
| OOS | 64 | 1.14 | 2.1 | 75% |
| HO (non usato per scegliere) | 39 | 1.10 | 1.1 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.01
- **NO** PF OOS >= 1.15 -> 1.14
- **NO** operazioni IS+OOS >= 200 -> 164
- **NO** anni positivi >= 60% -> 0.53
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.91
- OK  plateau: vicini con PF > 1 >= 80% (20 vicini) -> 0.85
- **NO** ingressi casuali: rango >= 96.0 in IS e OOS (CANCELLO DURO) -> [73, 81]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.08
- entry.n x0.8 = 16 -> PF 1.07
- entry.n x1.2 = 24 -> PF 1.21
- entry.n x1.4 = 28 -> PF 1.23
- entry.z x0.6 = 1.2 -> PF 1.07
- entry.z x0.8 = 1.6 -> PF 1.20
- entry.z x1.2 = 2.4 -> PF 1.05
- entry.z x1.4 = 2.8 -> PF 1.40
- exit.stop_atr x0.6 = 1.2 -> PF 0.96
- exit.stop_atr x0.8 = 1.6 -> PF 1.16
- exit.stop_atr x1.2 = 2.4 -> PF 1.05
- exit.stop_atr x1.4 = 2.8 -> PF 1.12
- exit.time_bars x0.6 = 3 -> PF 1.11
- exit.time_bars x0.8 = 4 -> PF 1.08
- exit.time_bars x1.2 = 6 -> PF 0.92
- exit.time_bars x1.4 = 7 -> PF 1.05
- filters.f0.p1 x0.6 = 0.18 -> PF 1.09
- filters.f0.p1 x0.8 = 0.24 -> PF 0.98
- filters.f0.p1 x1.2 = 0.36 -> PF 1.10
- filters.f0.p1 x1.4 = 0.42 -> PF 1.03

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.