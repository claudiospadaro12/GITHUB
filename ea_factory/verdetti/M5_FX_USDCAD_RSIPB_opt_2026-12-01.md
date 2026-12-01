# Tribunale: M5_FX_USDCAD_RSIPB_opt su FX_USDCAD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 85 in totale, n. 11 della famiglia `rsi_FX_USDCAD` (rango casuale richiesto 98.5).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 139 | 1.56 | 25.8 | 80% |
| OOS | 106 | 1.16 | 7.1 | 75% |
| HO (non usato per scegliere) | 50 | 0.82 | -4.3 | 25% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.56
- OK  PF OOS >= 1.15 -> 1.16
- OK  operazioni IS+OOS >= 200 -> 245
- OK  anni positivi >= 60% -> 0.78
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.28
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 1.0
- **NO** ingressi casuali: rango >= 98.5 in IS e OOS (CANCELLO DURO) -> [100, 91]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 1.11
- entry.n x0.8 = 11 -> PF 1.29
- entry.n x1.2 = 17 -> PF 1.33
- entry.n x1.4 = 20 -> PF 1.28
- entry.p1 x0.6 = 18 -> PF 1.28
- entry.p1 x0.8 = 24 -> PF 1.24
- entry.p1 x1.2 = 36 -> PF 1.15
- entry.p1 x1.4 = 42 -> PF 1.19
- exit.stop_atr x0.6 = 1.2 -> PF 1.38
- exit.stop_atr x0.8 = 1.6 -> PF 1.43
- exit.stop_atr x1.2 = 2.4 -> PF 1.55
- exit.stop_atr x1.4 = 2.8 -> PF 1.55
- exit.time_bars x0.6 = 11 -> PF 1.43
- exit.time_bars x0.8 = 14 -> PF 1.39
- exit.time_bars x1.2 = 22 -> PF 1.38
- exit.time_bars x1.4 = 25 -> PF 1.36

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.