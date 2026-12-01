# Tribunale: L1_FX_EURUSD_DON55_H4 su FX_EURUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 11 in totale, n. 2 della famiglia `donchian_FX_EURUSD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 337 | 1.00 | -0.3 | 40% |
| OOS | 257 | 0.78 | -20.5 | 25% |
| HO (non usato per scegliere) | 136 | 0.58 | -22.1 | 0% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.0
- **NO** PF OOS >= 1.15 -> 0.78
- OK  operazioni IS+OOS >= 200 -> 594
- **NO** anni positivi >= 60% -> 0.33
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.86
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [50, 7]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 1.00
- entry.n x0.8 = 44 -> PF 0.93
- entry.n x1.2 = 66 -> PF 0.86
- entry.n x1.4 = 77 -> PF 0.85
- exit.stop_atr x0.6 = 1.8 -> PF 0.93
- exit.stop_atr x0.8 = 2.4 -> PF 0.90
- exit.stop_atr x1.2 = 3.6 -> PF 0.90
- exit.stop_atr x1.4 = 4.2 -> PF 0.90
- exit.trail_atr x0.6 = 1.8 -> PF 0.94
- exit.trail_atr x0.8 = 2.4 -> PF 0.93
- exit.trail_atr x1.2 = 3.6 -> PF 0.93
- exit.trail_atr x1.4 = 4.2 -> PF 0.96

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.