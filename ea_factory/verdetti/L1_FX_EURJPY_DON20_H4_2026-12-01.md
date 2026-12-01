# Tribunale: L1_FX_EURJPY_DON20_H4 su FX_EURJPY (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 8 in totale, n. 1 della famiglia `donchian_FX_EURJPY` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 514 | 1.11 | 17.6 | 70% |
| OOS | 419 | 0.99 | -1.3 | 50% |
| HO (non usato per scegliere) | 204 | 0.87 | -10.1 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.11
- **NO** PF OOS >= 1.15 -> 0.99
- OK  operazioni IS+OOS >= 200 -> 933
- OK  anni positivi >= 60% -> 0.61
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.99
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.92
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [77, 52]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.05
- entry.n x0.8 = 16 -> PF 1.03
- entry.n x1.2 = 24 -> PF 1.03
- entry.n x1.4 = 28 -> PF 0.97
- exit.stop_atr x0.6 = 1.8 -> PF 1.10
- exit.stop_atr x0.8 = 2.4 -> PF 1.06
- exit.stop_atr x1.2 = 3.6 -> PF 1.06
- exit.stop_atr x1.4 = 4.2 -> PF 1.06
- exit.trail_atr x0.6 = 1.8 -> PF 1.12
- exit.trail_atr x0.8 = 2.4 -> PF 1.08
- exit.trail_atr x1.2 = 3.6 -> PF 1.09
- exit.trail_atr x1.4 = 4.2 -> PF 1.08

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.