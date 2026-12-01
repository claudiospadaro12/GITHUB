# Tribunale: L1_FX_USDCHF_DON55_H4 su FX_USDCHF (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 21 in totale, n. 2 della famiglia `donchian_FX_USDCHF` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 320 | 1.06 | 5.7 | 50% |
| OOS | 249 | 1.05 | 4.0 | 50% |
| HO (non usato per scegliere) | 122 | 0.90 | -3.8 | 50% |

## Cancelli

- **NO** PF IS >= 1.25 -> 1.06
- **NO** PF OOS >= 1.15 -> 1.05
- OK  operazioni IS+OOS >= 200 -> 569
- **NO** anni positivi >= 60% -> 0.5
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.99
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.92
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [71, 54]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 1.05
- entry.n x0.8 = 44 -> PF 1.03
- entry.n x1.2 = 66 -> PF 1.05
- entry.n x1.4 = 77 -> PF 1.04
- exit.stop_atr x0.6 = 1.8 -> PF 1.04
- exit.stop_atr x0.8 = 2.4 -> PF 1.04
- exit.stop_atr x1.2 = 3.6 -> PF 1.06
- exit.stop_atr x1.4 = 4.2 -> PF 1.06
- exit.trail_atr x0.6 = 1.8 -> PF 1.02
- exit.trail_atr x0.8 = 2.4 -> PF 1.00
- exit.trail_atr x1.2 = 3.6 -> PF 1.10
- exit.trail_atr x1.4 = 4.2 -> PF 1.09

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.