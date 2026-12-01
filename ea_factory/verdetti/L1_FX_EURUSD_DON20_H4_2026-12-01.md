# Tribunale: L1_FX_EURUSD_DON20_H4 su FX_EURUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 10 in totale, n. 1 della famiglia `donchian_FX_EURUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 532 | 1.02 | 4.2 | 50% |
| OOS | 428 | 0.94 | -8.7 | 38% |
| HO (non usato per scegliere) | 213 | 0.69 | -24.6 | 0% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.02
- **NO** PF OOS >= 1.15 -> 0.94
- OK  operazioni IS+OOS >= 200 -> 960
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.95
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.33
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [56, 35]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.99
- entry.n x0.8 = 16 -> PF 1.01
- entry.n x1.2 = 24 -> PF 1.02
- entry.n x1.4 = 28 -> PF 1.03
- exit.stop_atr x0.6 = 1.8 -> PF 0.97
- exit.stop_atr x0.8 = 2.4 -> PF 0.97
- exit.stop_atr x1.2 = 3.6 -> PF 0.99
- exit.stop_atr x1.4 = 4.2 -> PF 0.99
- exit.trail_atr x0.6 = 1.8 -> PF 0.92
- exit.trail_atr x0.8 = 2.4 -> PF 0.91
- exit.trail_atr x1.2 = 3.6 -> PF 1.01
- exit.trail_atr x1.4 = 4.2 -> PF 1.00

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.