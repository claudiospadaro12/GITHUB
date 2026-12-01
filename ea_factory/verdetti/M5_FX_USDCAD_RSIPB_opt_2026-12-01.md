# Tribunale: M5_FX_USDCAD_RSIPB_opt su FX_USDCAD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 137 in totale, n. 22 della famiglia `rsi_FX_USDCAD` (rango casuale richiesto 99.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 163 | 1.36 | 21.6 | 80% |
| OOS | 136 | 1.05 | 3.2 | 75% |
| HO (non usato per scegliere) | 70 | 0.76 | -8.6 | 25% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.36
- **NO** PF OOS >= 1.15 -> 1.05
- OK  operazioni IS+OOS >= 200 -> 299
- OK  anni positivi >= 60% -> 0.78
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.13
- OK  plateau: vicini con PF > 1 >= 80% (16 vicini) -> 0.88
- **NO** ingressi casuali: rango >= 99.0 in IS e OOS (CANCELLO DURO) -> [100, 92]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 8 -> PF 0.99
- entry.n x0.8 = 11 -> PF 1.06
- entry.n x1.2 = 17 -> PF 1.05
- entry.n x1.4 = 20 -> PF 0.91
- entry.p1 x0.6 = 18 -> PF 1.11
- entry.p1 x0.8 = 24 -> PF 1.09
- entry.p1 x1.2 = 36 -> PF 1.03
- entry.p1 x1.4 = 42 -> PF 1.02
- exit.stop_atr x0.6 = 1.2 -> PF 1.15
- exit.stop_atr x0.8 = 1.6 -> PF 1.15
- exit.stop_atr x1.2 = 2.4 -> PF 1.26
- exit.stop_atr x1.4 = 2.8 -> PF 1.24
- exit.time_bars x0.6 = 11 -> PF 1.19
- exit.time_bars x0.8 = 14 -> PF 1.20
- exit.time_bars x1.2 = 22 -> PF 1.22
- exit.time_bars x1.4 = 25 -> PF 1.19

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.