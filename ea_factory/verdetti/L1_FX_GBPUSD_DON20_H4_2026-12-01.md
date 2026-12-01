# Tribunale: L1_FX_GBPUSD_DON20_H4 su FX_GBPUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 14 in totale, n. 1 della famiglia `donchian_FX_GBPUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 537 | 1.03 | 4.5 | 50% |
| OOS | 434 | 0.90 | -14.5 | 50% |
| HO (non usato per scegliere) | 208 | 0.76 | -18.7 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.03
- **NO** PF OOS >= 1.15 -> 0.9
- OK  operazioni IS+OOS >= 200 -> 971
- **NO** anni positivi >= 60% -> 0.5
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.93
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.17
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [61, 25]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.96
- entry.n x0.8 = 16 -> PF 0.99
- entry.n x1.2 = 24 -> PF 0.94
- entry.n x1.4 = 28 -> PF 0.97
- exit.stop_atr x0.6 = 1.8 -> PF 1.00
- exit.stop_atr x0.8 = 2.4 -> PF 0.96
- exit.stop_atr x1.2 = 3.6 -> PF 0.97
- exit.stop_atr x1.4 = 4.2 -> PF 0.97
- exit.trail_atr x0.6 = 1.8 -> PF 1.02
- exit.trail_atr x0.8 = 2.4 -> PF 0.99
- exit.trail_atr x1.2 = 3.6 -> PF 0.96
- exit.trail_atr x1.4 = 4.2 -> PF 0.95

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.