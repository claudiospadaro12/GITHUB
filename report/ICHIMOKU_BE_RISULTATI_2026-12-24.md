# GoldichiClau: break-even e trailing — risultati (24/12/2026)

Criteri e previsioni scritti prima: `ICHIMOKU_BE_CRITERI_2026-12-24.md`. Script `backtest_runner/simulatore/ichimoku_be.py`, dati `ICHIMOKU_BE_DATI_2026-12-24.csv`. Replica Python oro H1 FTMO 2004-26, base = uscita sul cross opposto (2.063 operazioni, PF IS 1,30 / OOS 1,20 / HO 1,33, R netto +348,5, DD 47,2R).

## La domanda di Claudio: "andava in profitto e poi lo stop"
Nella base, dopo l'ingresso:
- il 65% delle operazioni tocca +0,5R; di queste il 49% finisce in perdita;
- il 50% tocca +1R; di queste il **35% (357 su 1.024) finisce comunque in perdita**;
- il 32% tocca +2R; di queste il 17% finisce in perdita.
Quindi succede spesso, ed e una caratteristica della strategia (win rate 34%, PF dato da poche vincenti grandi), non un guasto.

## Varianti (una alla volta, scenario senza slippage; con slippage 0,3 USD/oz sugli stop in CSV)
| Variante | R netto (% base) | DD in R | Win rate | PF IS / OOS / HO | Anni + |
|---|---|---|---|---|---|
| Base (cross) | 348,5 (100%) | 47,2 | 34% | 1,30 / 1,20 / 1,33 | 70% |
| BE +0,5R | 157,6 (45%) | 44,3 | 18% | 1,15 / 1,16 / 1,32 | 65% |
| BE +1,0R | 256,4 (74%) | 36,5 | 25% | 1,29 / 1,13 / 1,33 | 70% |
| BE +1,5R | 290,5 (83%) | 43,3 | 29% | 1,31 / 1,12 / 1,35 | 65% |
| BE +2,0R | 319,4 (92%) | 43,6 | 31% | 1,29 / 1,20 / 1,31 | 61% |
| Trail 2 ATR dopo +1R | 138,9 (40%) | 40,1 | 44% | 1,10 / 1,10 / 1,25 | 65% |
| Trail 3 ATR dopo +1R | 241,5 (69%) | 40,3 | 38% | 1,15 / 1,18 / 1,41 | 74% |

## Verdetto
**0 varianti su 6 passano i cancelli** (PF IS e OOS >= base + 0,05, R >= 85%, DD <= base, anni positivi >= base, n >= 90%): nessuna alza il PF; i BE riducono un po il DD ma tagliano il 8-55% del R netto (il BE a +1R riduce il DD da 47 a 36,5R al prezzo del 26% del guadagno). Con slippage sugli stop la situazione peggiora (BE +0,5R 15% del R, trailing 2 ATR 0%). Il win rate dei BE scende (le operazioni chiuse a pareggio con costi sono perdite nette). Nessuna adozione, EA e set invariati.

Lettura: proteggere il profitto aperto costa piu di quanto salva, perche molte delle operazioni che ritracciano poi ripartono; e lo stesso schema delle leve del 02/12 (chandelier, TP 2R, uscita Kijun: tutte peggiori).

## Previsioni
P1 giusta (nessuna passa), P2 giusta (R netto sempre piu basso), P3 giusta senza slippage (DD piu basso in tutti i BE; con slippage BE +0,5R peggiora), P4 giusta (35% a +1R), P5 SBAGLIATA (il win rate scende, non sale), P6 SBAGLIATA (trailing 2 ATR peggiora anche l'IS). 4/6.

## Limiti
Replica Python (non il tester), barre H1, ordine intrabarra ignoto (regola conservativa: nuovo stop dalla barra successiva), nessun controllo con ingressi casuali, DD in R sulle chiusure. Se Claudio vuole comunque un BE a +1R come scelta di rischio (DD -23%, R -26%), serve modificare l'EA (il codice ha il trailing solo in ATRTRAIL), provare nel tester e cambiare il set solo a conto piatto. Contatore prove Ichimoku 12 -> 18. Nessun consiglio su taglie.
