# GoldichiClau: griglia del break-even (livello x offset) — risultati (24/12/2026)

Criteri e previsioni scritti prima: `ICHIMOKU_BE_GRIGLIA_CRITERI_2026-12-24.md`. Script `backtest_runner/simulatore/ichimoku_be_griglia.py` (+ `ichimoku_be_griglia_lib.py`), dati `ICHIMOKU_BE_GRIGLIA_DATI_2026-12-24.csv`. Base: uscita sul cross, 2.063 operazioni, R netto 348,5, DD 47,2R, PF IS 1,30 / OOS 1,20 / HO 1,33.

## Esito
**0 celle su 32 passano il cancello A e 0 passano il cancello B (nessun plateau, nessuna adozione).** Vale anche con slippage 0,3 USD/oz sugli stop.

## Cosa mostra la griglia (R netto in % della base; DD in R)
| Attivazione | stop in pari (+0) | +0,10R (~2 USD) | +0,25R (~5 USD) | +0,50R (~10 USD) |
|---|---|---|---|---|
| +0,75R | 63% / 38,6 | 58% / 36,5 | 40% / 39,9 | 16% / 42,2 |
| +1,0R | 74% / 36,5 | 68% / 34,7 | 49% / 36,3 | 30% / 38,0 |
| +1,5R | 83% / 43,3 | 74% / 44,1 | 62% / 40,2 | 51% / 37,2 |
| +2,0R | 92% / 43,6 | 86% / 46,0 | 75% / 44,6 | 68% / 42,1 |
| +2,5R | 102% / 44,5 | 101% / 47,2 | 96% / 46,1 | 88% / 44,6 |
| +3,0R | 102% / 47,1 | 102% / 50,3 | 98% / 50,0 | 93% / 49,5 |

- **Piu presto lo stop va in pari, piu costa.** Fino a +2R il R netto cala del 8-84% e il PF OOS scende (a +1R in pari: 1,13 contro 1,20); alzarlo "leggermente sopra" l'ingresso costa ancora di piu (a ogni +0,1R di offset si perde qualche punto percentuale di R e l'OOS peggiora).
- **Da +2,5R in poi il BE non costa guadagno** (R 102% della base, PF IS/OOS/HO 1,31/1,22/1,34 contro 1,30/1,20/1,33) e riduce un po il DD in R (44,5 contro 47,2), ma la differenza e entro il rumore (< 0,05 di PF; rapporto R/DD in IS 1,07x contro il 1,10x richiesto). Protegge pero solo le operazioni che sono gia a +2,5R (circa 50 USD sull'oro), non quelle come la tua di oggi (+1,65R).
- Con slippage tutte le celle perdono (la base scende a PF IS 1,21 / OOS 1,13); le celle a +2,5R/+3R restano le meno dannose (R 100-102% della base, rapporto R/DD OOS 1,26 contro 1,08) ma non passano comunque.

## Previsioni
P1 giusta (0/32 passano A). P2 SBAGLIATA (0/32 passano B, avevo dato 45% ad almeno una). P3 giusta (il miglior R/DD e con attivazione >= +2,5R). P4 giusta (l'offset riduce il R in modo quasi monotono). P5 non valutabile (nessuna cella passava B). P6 SBAGLIATA (a +2,5R/+3R il R netto e 102% della base, non sotto). 3/5.

## Lettura
Non esiste un livello in cui spostare lo stop in pari migliora l'EA in modo dimostrabile: dove protegge davvero (presto) costa troppo, dove non costa (tardi) protegge quasi niente. Resta una scelta di rischio (quanta parte del guadagno cedere per un DD piu basso). Replica Python, H1, ordine intrabarra ignoto (regola conservativa), 32 celle (contatore prove Ichimoku 18 -> 50), nessun controllo con ingressi casuali. Nessuna modifica all'EA. Nessun consiglio su taglie.
