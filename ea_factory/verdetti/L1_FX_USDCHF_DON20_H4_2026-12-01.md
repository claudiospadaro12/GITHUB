# Tribunale: L1_FX_USDCHF_DON20_H4 su FX_USDCHF (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 20 in totale, n. 1 della famiglia `donchian_FX_USDCHF` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 517 | 0.96 | -8.0 | 30% |
| OOS | 402 | 1.06 | 7.9 | 50% |
| HO (non usato per scegliere) | 204 | 0.85 | -10.5 | 25% |

## Cancelli

- **NO** PF IS >= 1.25 -> 0.96
- **NO** PF OOS >= 1.15 -> 1.06
- OK  operazioni IS+OOS >= 200 -> 919
- **NO** anni positivi >= 60% -> 0.39
- **NO** costi x2: PF IS+OOS >= 1.10 -> 0.94
- **NO** plateau: vicini con PF > 1 >= 80% (12 vicini) -> 0.58
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [51, 53]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 0.99
- entry.n x0.8 = 16 -> PF 1.00
- entry.n x1.2 = 24 -> PF 1.03
- entry.n x1.4 = 28 -> PF 1.03
- exit.stop_atr x0.6 = 1.8 -> PF 1.05
- exit.stop_atr x0.8 = 2.4 -> PF 1.01
- exit.stop_atr x1.2 = 3.6 -> PF 0.99
- exit.stop_atr x1.4 = 4.2 -> PF 0.99
- exit.trail_atr x0.6 = 1.8 -> PF 1.01
- exit.trail_atr x0.8 = 2.4 -> PF 0.98
- exit.trail_atr x1.2 = 3.6 -> PF 1.05
- exit.trail_atr x1.4 = 4.2 -> PF 1.03

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.