# Tribunale: L1_FX_NZDUSD_DON55_H4 su FX_NZDUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 17 in totale, n. 2 della famiglia `donchian_FX_NZDUSD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 288 | 0.83 | -17.7 | 30% |
| OOS | 255 | 0.99 | -0.9 | 25% |
| HO (non usato per scegliere) | 140 | 0.60 | -22.8 | 0% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.83
- **NO** PF OOS >= 1.15 -> 0.99
- OK  operazioni IS+OOS >= 200 -> 543
- **NO** anni positivi >= 60% -> 0.28
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.85
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.17
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [32, 51]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 0.98
- entry.n x0.8 = 44 -> PF 0.97
- entry.n x1.2 = 66 -> PF 0.89
- entry.n x1.4 = 77 -> PF 0.88
- exit.stop_atr x0.6 = 1.8 -> PF 0.89
- exit.stop_atr x0.8 = 2.4 -> PF 0.91
- exit.stop_atr x1.2 = 3.6 -> PF 0.90
- exit.stop_atr x1.4 = 4.2 -> PF 0.90
- exit.trail_atr x0.6 = 1.8 -> PF 0.82
- exit.trail_atr x0.8 = 2.4 -> PF 0.83
- exit.trail_atr x1.2 = 3.6 -> PF 1.04
- exit.trail_atr x1.4 = 4.2 -> PF 1.02

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.