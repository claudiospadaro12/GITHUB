# Tribunale: L1_FX_EURGBP_DON55_H4 su FX_EURGBP (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 7 in totale, n. 2 della famiglia `donchian_FX_EURGBP` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 314 | 0.75 | -25.7 | 20% |
| OOS | 271 | 0.63 | -38.8 | 25% |
| HO (non usato per scegliere) | 117 | 0.63 | -18.1 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.75
- **NO** PF OOS >= 1.15 -> 0.63
- OK  operazioni IS+OOS >= 200 -> 585
- **NO** anni positivi >= 60% -> 0.22
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.62
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [21, 5]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 0.76
- entry.n x0.8 = 44 -> PF 0.72
- entry.n x1.2 = 66 -> PF 0.66
- entry.n x1.4 = 77 -> PF 0.69
- exit.stop_atr x0.6 = 1.8 -> PF 0.67
- exit.stop_atr x0.8 = 2.4 -> PF 0.69
- exit.stop_atr x1.2 = 3.6 -> PF 0.69
- exit.stop_atr x1.4 = 4.2 -> PF 0.69
- exit.trail_atr x0.6 = 1.8 -> PF 0.78
- exit.trail_atr x0.8 = 2.4 -> PF 0.74
- exit.trail_atr x1.2 = 3.6 -> PF 0.69
- exit.trail_atr x1.4 = 4.2 -> PF 0.72

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.