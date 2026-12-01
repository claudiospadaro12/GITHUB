# Tribunale: L1_FX_USDCAD_DON20_H4 su FX_USDCAD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 18 in totale, n. 1 della famiglia `donchian_FX_USDCAD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 502 | 0.91 | -14.9 | 40% |
| OOS | 422 | 0.91 | -13.9 | 38% |
| HO (non usato per scegliere) | 196 | 1.18 | 12.0 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.91
- **NO** PF OOS >= 1.15 -> 0.91
- OK  operazioni IS+OOS >= 200 -> 924
- **NO** anni positivi >= 60% -> 0.39
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.86
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [50, 50]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.88
- entry.n x0.8 = 16 -> PF 0.88
- entry.n x1.2 = 24 -> PF 0.93
- entry.n x1.4 = 28 -> PF 0.93
- exit.stop_atr x0.6 = 1.8 -> PF 0.95
- exit.stop_atr x0.8 = 2.4 -> PF 0.91
- exit.stop_atr x1.2 = 3.6 -> PF 0.91
- exit.stop_atr x1.4 = 4.2 -> PF 0.91
- exit.trail_atr x0.6 = 1.8 -> PF 0.88
- exit.trail_atr x0.8 = 2.4 -> PF 0.88
- exit.trail_atr x1.2 = 3.6 -> PF 0.96
- exit.trail_atr x1.4 = 4.2 -> PF 0.91

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.