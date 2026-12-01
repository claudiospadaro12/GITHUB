# Tribunale: L1_FX_GBPJPY_DON55_H4 su FX_GBPJPY (2026-12-01)

**ESITO: PROMUOVI**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 13 in totale, n. 2 della famiglia `donchian_FX_GBPJPY` (rango casuale richiesto 96.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 298 | 1.35 | 32.3 | 80% |
| OOS | 258 | 1.42 | 34.9 | 75% |
| HO (non usato per scegliere) | 118 | 0.94 | -2.8 | 25% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.35
- OK  PF OOS >= 1.15 -> 1.42
- OK  operazioni IS+OOS >= 200 -> 556
- OK  anni positivi >= 60% -> 0.78
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.31
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 1.0
- OK  ingressi casuali: rango >= 96.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [93, 92]

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 1.30
- entry.n x0.8 = 44 -> PF 1.41
- entry.n x1.2 = 66 -> PF 1.43
- entry.n x1.4 = 77 -> PF 1.41
- exit.stop_atr x0.6 = 1.8 -> PF 1.37
- exit.stop_atr x0.8 = 2.4 -> PF 1.39
- exit.stop_atr x1.2 = 3.6 -> PF 1.38
- exit.stop_atr x1.4 = 4.2 -> PF 1.38
- exit.trail_atr x0.6 = 1.8 -> PF 1.20
- exit.trail_atr x0.8 = 2.4 -> PF 1.33
- exit.trail_atr x1.2 = 3.6 -> PF 1.35
- exit.trail_atr x1.4 = 4.2 -> PF 1.23

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.