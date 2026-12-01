# Tribunale: L1_FX_USDJPY_DON20_H4 su FX_USDJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 22 in totale, n. 1 della famiglia `donchian_FX_USDJPY` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 511 | 1.02 | 3.5 | 60% |
| OOS | 423 | 1.17 | 25.0 | 62% |
| HO (non usato per scegliere) | 209 | 1.04 | 2.6 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.02
- OK  PF OOS >= 1.15 -> 1.17
- OK  operazioni IS+OOS >= 200 -> 934
- OK  anni positivi >= 60% -> 0.61
- **NO** costi x2: PF IS+OOS >= 1.10 -> 1.02
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.92
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [67, 56]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.09
- entry.n x0.8 = 16 -> PF 1.12
- entry.n x1.2 = 24 -> PF 1.13
- entry.n x1.4 = 28 -> PF 1.09
- exit.stop_atr x0.6 = 1.8 -> PF 1.05
- exit.stop_atr x0.8 = 2.4 -> PF 1.09
- exit.stop_atr x1.2 = 3.6 -> PF 1.09
- exit.stop_atr x1.4 = 4.2 -> PF 1.09
- exit.trail_atr x0.6 = 1.8 -> PF 0.99
- exit.trail_atr x0.8 = 2.4 -> PF 1.00
- exit.trail_atr x1.2 = 3.6 -> PF 1.09
- exit.trail_atr x1.4 = 4.2 -> PF 1.05

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.