# Tribunale: L1_FX_USDCAD_DON55_H4 su FX_USDCAD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 19 in totale, n. 2 della famiglia `donchian_FX_USDCAD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 317 | 0.87 | -14.6 | 40% |
| OOS | 262 | 0.87 | -12.2 | 50% |
| HO (non usato per scegliere) | 121 | 1.24 | 9.2 | 75% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.87
- **NO** PF OOS >= 1.15 -> 0.87
- OK  operazioni IS+OOS >= 200 -> 579
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.82
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [32, 43]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 0.92
- entry.n x0.8 = 44 -> PF 0.84
- entry.n x1.2 = 66 -> PF 0.90
- entry.n x1.4 = 77 -> PF 0.94
- exit.stop_atr x0.6 = 1.8 -> PF 0.88
- exit.stop_atr x0.8 = 2.4 -> PF 0.88
- exit.stop_atr x1.2 = 3.6 -> PF 0.87
- exit.stop_atr x1.4 = 4.2 -> PF 0.87
- exit.trail_atr x0.6 = 1.8 -> PF 0.81
- exit.trail_atr x0.8 = 2.4 -> PF 0.79
- exit.trail_atr x1.2 = 3.6 -> PF 0.87
- exit.trail_atr x1.4 = 4.2 -> PF 0.82

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.