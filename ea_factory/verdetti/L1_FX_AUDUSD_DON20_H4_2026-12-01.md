# Tribunale: L1_FX_AUDUSD_DON20_H4 su FX_AUDUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 4 in totale, n. 1 della famiglia `donchian_FX_AUDUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 524 | 0.91 | -16.2 | 50% |
| OOS | 431 | 0.89 | -17.0 | 38% |
| HO (non usato per scegliere) | 223 | 0.54 | -41.5 | 0% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.91
- **NO** PF OOS >= 1.15 -> 0.89
- OK  operazioni IS+OOS >= 200 -> 955
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.86
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.0
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [50, 31]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.94
- entry.n x0.8 = 16 -> PF 0.95
- entry.n x1.2 = 24 -> PF 0.91
- entry.n x1.4 = 28 -> PF 0.93
- exit.stop_atr x0.6 = 1.8 -> PF 0.87
- exit.stop_atr x0.8 = 2.4 -> PF 0.90
- exit.stop_atr x1.2 = 3.6 -> PF 0.90
- exit.stop_atr x1.4 = 4.2 -> PF 0.90
- exit.trail_atr x0.6 = 1.8 -> PF 0.83
- exit.trail_atr x0.8 = 2.4 -> PF 0.89
- exit.trail_atr x1.2 = 3.6 -> PF 0.94
- exit.trail_atr x1.4 = 4.2 -> PF 0.97

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.