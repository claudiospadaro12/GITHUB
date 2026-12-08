# Tribunale: L1_FX_GBPJPY_DON55_H4_C1 su FX_GBPJPY (2026-12-08)

**ESITO: PROMUOVI**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 164 in totale, n. 8 della famiglia `donchian_FX_GBPJPY` (rango casuale richiesto 98.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 197 | 1.55 | 32.2 | 80% |
| OOS | 166 | 1.39 | 21.1 | 75% |
| HO (non usato per scegliere) | 79 | 0.95 | -1.2 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.55
- OK  PF OOS >= 1.15 -> 1.39
- OK  operazioni IS+OOS >= 200 -> 363
- OK  anni positivi >= 60% -> 0.78
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.39
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 1.0
- OK  ingressi casuali: rango >= 98.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [82, 98]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 1.46
- entry.n x0.8 = 44 -> PF 1.51
- entry.n x1.2 = 66 -> PF 1.55
- entry.n x1.4 = 77 -> PF 1.55
- exit.stop_atr x0.6 = 1.8 -> PF 1.41
- exit.stop_atr x0.8 = 2.4 -> PF 1.49
- exit.stop_atr x1.2 = 3.6 -> PF 1.47
- exit.stop_atr x1.4 = 4.2 -> PF 1.47
- exit.trail_atr x0.6 = 1.8 -> PF 1.28
- exit.trail_atr x0.8 = 2.4 -> PF 1.47
- exit.trail_atr x1.2 = 3.6 -> PF 1.37
- exit.trail_atr x1.4 = 4.2 -> PF 1.24

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.