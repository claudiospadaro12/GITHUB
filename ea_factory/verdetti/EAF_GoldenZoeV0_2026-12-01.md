# Tribunale: EAF_GoldenZoeV0 su XAUUSD (2026-12-01)

**ESITO: PROMUOVI**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 2 in totale, n. 2 della famiglia `donchian_XAUUSD` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 179 | 1.39 | 19.6 | 55% |
| OOS | 133 | 1.41 | 19.0 | 75% |
| HO (non usato per scegliere) | 78 | 1.99 | 22.9 | 100% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.39
- OK  PF OOS >= 1.15 -> 1.41
- OK  operazioni IS+OOS >= 200 -> 312
- OK  anni positivi >= 60% -> 0.63
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.16
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 1.0
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [86, 93]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 1.35
- entry.n x0.8 = 44 -> PF 1.31
- entry.n x1.2 = 66 -> PF 1.39
- entry.n x1.4 = 77 -> PF 1.45
- exit.stop_atr x0.6 = 1.8 -> PF 1.40
- exit.stop_atr x0.8 = 2.4 -> PF 1.36
- exit.stop_atr x1.2 = 3.6 -> PF 1.42
- exit.stop_atr x1.4 = 4.2 -> PF 1.42
- exit.trail_atr x0.6 = 1.8 -> PF 1.24
- exit.trail_atr x0.8 = 2.4 -> PF 1.30
- exit.trail_atr x1.2 = 3.6 -> PF 1.39
- exit.trail_atr x1.4 = 4.2 -> PF 1.36

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.