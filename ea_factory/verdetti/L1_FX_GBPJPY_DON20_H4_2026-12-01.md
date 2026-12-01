# Tribunale: L1_FX_GBPJPY_DON20_H4 su FX_GBPJPY (2026-12-01)

**ESITO: PROMUOVI**

Periodi (IS / OOS / HO): ((2005, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 12 in totale, n. 1 della famiglia `donchian_FX_GBPJPY` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 489 | 1.32 | 50.6 | 90% |
| OOS | 416 | 1.19 | 28.9 | 75% |
| HO (non usato per scegliere) | 212 | 0.79 | -17.9 | 50% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.32
- OK  PF OOS >= 1.15 -> 1.19
- OK  operazioni IS+OOS >= 200 -> 905
- OK  anni positivi >= 60% -> 0.83
- OK  costi x2: PF IS+OOS >= 1.10 -> 1.19
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 1.0
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [93, 67]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 12 -> PF 1.26
- entry.n x0.8 = 16 -> PF 1.25
- entry.n x1.2 = 24 -> PF 1.27
- entry.n x1.4 = 28 -> PF 1.28
- exit.stop_atr x0.6 = 1.8 -> PF 1.31
- exit.stop_atr x0.8 = 2.4 -> PF 1.26
- exit.stop_atr x1.2 = 3.6 -> PF 1.27
- exit.stop_atr x1.4 = 4.2 -> PF 1.27
- exit.trail_atr x0.6 = 1.8 -> PF 1.19
- exit.trail_atr x0.8 = 2.4 -> PF 1.25
- exit.trail_atr x1.2 = 3.6 -> PF 1.24
- exit.trail_atr x1.4 = 4.2 -> PF 1.18

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.