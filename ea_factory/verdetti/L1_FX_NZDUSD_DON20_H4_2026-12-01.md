# Tribunale: L1_FX_NZDUSD_DON20_H4 su FX_NZDUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 16 in totale, n. 1 della famiglia `donchian_FX_NZDUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 455 | 0.89 | -17.3 | 30% |
| OOS | 417 | 1.01 | 1.7 | 62% |
| HO (non usato per scegliere) | 217 | 0.72 | -23.9 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.89
- **NO** PF OOS >= 1.15 -> 1.01
- OK  operazioni IS+OOS >= 200 -> 872
- **NO** anni positivi >= 60% -> 0.44
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.89
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.17
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [46, 58]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.94
- entry.n x0.8 = 16 -> PF 0.94
- entry.n x1.2 = 24 -> PF 0.92
- entry.n x1.4 = 28 -> PF 0.92
- exit.stop_atr x0.6 = 1.8 -> PF 0.92
- exit.stop_atr x0.8 = 2.4 -> PF 0.93
- exit.stop_atr x1.2 = 3.6 -> PF 0.95
- exit.stop_atr x1.4 = 4.2 -> PF 0.94
- exit.trail_atr x0.6 = 1.8 -> PF 0.82
- exit.trail_atr x0.8 = 2.4 -> PF 0.83
- exit.trail_atr x1.2 = 3.6 -> PF 1.04
- exit.trail_atr x1.4 = 4.2 -> PF 1.01

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.