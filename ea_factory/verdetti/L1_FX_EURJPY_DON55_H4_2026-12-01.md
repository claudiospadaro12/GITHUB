# Tribunale: L1_FX_EURJPY_DON55_H4 su FX_EURJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 9 in totale, n. 2 della famiglia `donchian_FX_EURJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 342 | 0.88 | -15.0 | 30% |
| OOS | 237 | 1.16 | 12.0 | 62% |
| HO (non usato per scegliere) | 130 | 0.73 | -13.8 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.88
- OK  PF OOS >= 1.15 -> 1.16
- OK  operazioni IS+OOS >= 200 -> 579
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.93
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.42
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [19, 86]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 0.93
- entry.n x0.8 = 44 -> PF 0.91
- entry.n x1.2 = 66 -> PF 1.03
- entry.n x1.4 = 77 -> PF 1.05
- exit.stop_atr x0.6 = 1.8 -> PF 1.02
- exit.stop_atr x0.8 = 2.4 -> PF 0.99
- exit.stop_atr x1.2 = 3.6 -> PF 0.98
- exit.stop_atr x1.4 = 4.2 -> PF 0.99
- exit.trail_atr x0.6 = 1.8 -> PF 1.08
- exit.trail_atr x0.8 = 2.4 -> PF 1.03
- exit.trail_atr x1.2 = 3.6 -> PF 0.98
- exit.trail_atr x1.4 = 4.2 -> PF 0.93

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.