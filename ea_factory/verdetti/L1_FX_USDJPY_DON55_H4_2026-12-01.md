# Tribunale: L1_FX_USDJPY_DON55_H4 su FX_USDJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 23 in totale, n. 2 della famiglia `donchian_FX_USDJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 317 | 0.99 | -1.0 | 50% |
| OOS | 240 | 1.28 | 23.9 | 62% |
| HO (non usato per scegliere) | 137 | 0.80 | -10.0 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.99
- OK  PF OOS >= 1.15 -> 1.28
- OK  operazioni IS+OOS >= 200 -> 557
- **NO** anni positivi >= 60% -> 0.56
- **NO** costi x2: PF IS+OOS >= 1.10 -> 1.05
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 1.0
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [55, 72]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 1.05
- entry.n x0.8 = 44 -> PF 1.04
- entry.n x1.2 = 66 -> PF 1.18
- entry.n x1.4 = 77 -> PF 1.18
- exit.stop_atr x0.6 = 1.8 -> PF 1.15
- exit.stop_atr x0.8 = 2.4 -> PF 1.13
- exit.stop_atr x1.2 = 3.6 -> PF 1.12
- exit.stop_atr x1.4 = 4.2 -> PF 1.13
- exit.trail_atr x0.6 = 1.8 -> PF 1.04
- exit.trail_atr x0.8 = 2.4 -> PF 1.09
- exit.trail_atr x1.2 = 3.6 -> PF 1.11
- exit.trail_atr x1.4 = 4.2 -> PF 1.13

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.