# Tribunale: EAF_GoldenZoeF su XAUUSD (2026-12-01)

**ESITO: SCARTA**

Periodi (IS / OOS / HO): ((2004, 2014), (2015, 2022), (2023, 2026)). Contatore prove: candidato n. 1 in totale, n. 1 della famiglia `donchian_XAUUSD` (rango casuale richiesto 95.0).

| Periodo | Operazioni | PF | R totale | Anni positivi |
|---|---|---|---|---|
| IS | 232 | 1.26 | 16.4 | 64% |
| OOS | 170 | 1.23 | 12.0 | 62% |
| HO (non usato per scegliere) | 98 | 2.02 | 23.9 | 100% |

## Cancelli

- OK  PF IS >= 1.25 -> 1.26
- OK  PF OOS >= 1.15 -> 1.23
- OK  operazioni IS+OOS >= 200 -> 402
- OK  anni positivi >= 60% -> 0.63
- **NO** costi x2: PF IS+OOS >= 1.10 -> 1.09
- OK  plateau: vicini con PF > 1 >= 80% (12 vicini) -> 1.0
- OK  ingressi casuali: rango >= 95.0 in IS e OOS (bandiera: sistema di trend, non blocca) -> [78, 89]
- BANDIERA: sistema di trend con rango casuale < 90 (atteso >= 90): vantaggio da verificare.

## Plateau (PF IS+OOS dei vicini)

- entry.n x0.6 = 33 -> PF 1.27
- entry.n x0.8 = 44 -> PF 1.20
- entry.n x1.2 = 66 -> PF 1.24
- entry.n x1.4 = 77 -> PF 1.23
- exit.stop_atr x0.6 = 1.8 -> PF 1.21
- exit.stop_atr x0.8 = 2.4 -> PF 1.22
- exit.stop_atr x1.2 = 3.6 -> PF 1.26
- exit.stop_atr x1.4 = 4.2 -> PF 1.26
- exit.trail_atr x0.6 = 1.8 -> PF 1.09
- exit.trail_atr x0.8 = 2.4 -> PF 1.13
- exit.trail_atr x1.2 = 3.6 -> PF 1.21
- exit.trail_atr x1.4 = 4.2 -> PF 1.25

Limiti: motore a barre (non tick), costi modellati, nessun test su feed della prop; cio che il tribunale non misura resta dichiarato sopra.