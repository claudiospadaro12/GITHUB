# Miscele per il fratello v2: risultati (11/12/2026)
Criteri e previsioni scritti prima: `CHALLENGE_FRATELLO_V2_CRITERI_2026-12-11.md`. Script `backtest_runner/simulatore/challenge_fratello2.py` (da `challenge_3nuovi.py`), dati `CHALLENGE_FRATELLO_V2_DATI_2026-12-11.csv` (750 combinazioni). Serie venerdi-safe dei set R25/R37, finestra 2020-25, 92 partenze, saldo 77.600, Guardian 4,7% (stop totale 9,5%). **750 prove: 323 con 0 fallite, 246 rispettano la regola (0 fallite e giorno peggiore <= 3,5%).** Gambe di Claudio escluse (Zoe, Artu, ClauBigben, Goldichi, Emily, YenZoe, DowCla, StefyGold, NasLory).

## Le tre miscele con la regola scritta (a coppie senza gambe in comune)
| | Miscela (tutti PROP) | Giorni mediani (p25-p75) | Passate | Giorno peggiore | DD totale max / med | Scatti Guardian |
|---|---|---|---|---|---|---|
| A | GoldenMax + GoldenCla + GoldenTommy + ArtuGolden | 248 (179-340) | 92/92 | 3,26% | 7,32% / 3,31% | 0 |
| B | GoldenLory + GoldenNiky + ClauOro + ZoeGoldie | 317,5 (233-429) | 92/92 | 3,40% | 4,59% / 3,53% | 0 |
| C | GoldHarbor + MaxGold | 818 (409-1109) | 92/92 | 2,35% | 5,34% / 3,97% | 0 |

C resta con 2 gambe e tempi troppo lunghi: la scelta golosa (A la piu veloce) lascia a B e C gli avanzi.

## Alternativa piu equilibrata (ESPLORATIVA, scelta dopo aver visto i numeri: non e la regola scritta)
Tre gruppi disgiunti che rispettano la regola, minimizzando il peggiore dei tre:
| | Miscela | Giorni | Giorno peggiore | DD totale max / med |
|---|---|---|---|---|
| A' | GoldenCla + ZoeGoldie (MEDIO) | 278 | 3,24% | 6,98% / 3,07% |
| B' | GoldenMax + GoldenTommy + GoldHarbor (PROP) | 353,5 | 3,06% | 7,21% / 3,10% |
| C' | GoldenLory + GoldenNiky + ArtuGolden + MaxGold (PROP) | 339,5 | 3,32% | 4,14% / 3,65% |
Con due sole challenge: GoldenMax + GoldenTommy + ArtuGolden + GoldHarbor (272,5 gg, 3,50%, DD 7,65%) e GoldenCla + GoldenLory + GoldenNiky + ZoeGoldie (275,5 gg, 3,25%, DD 4,16%).
Senza il vincolo del giorno peggiore le piu veloci sono MEDIO (GoldenMax + GoldenNiky + ZoeGoldie 161 gg ma giorno peggiore 4,69%, quindi appoggiate al Guardian): non rispettano la regola.

## Letture
- Il fratello e piu lento di Claudio: la miglior miscela rispetta la regola in 248 giorni (circa 8 mesi) contro 142-174 della Riga 4 di Claudio: ha solo gambe oro PROP (nessun Dow, nessun USDJPY, nessun EA nostro scritto da zero).
- Le gambe piu frequenti fra le prime 30 miscele: GoldenMax 22, ZoeGoldie 19, GoldenCla 17, ArtuGolden/Tommy/Lory 14, Niky 10, GoldHarbor 8.
- Tutte le miscele sono di soli set oro (stesso mercato); ZoeNikkey (non oro) puo entrare dopo R49.

## Previsioni (5 giuste su 6)
P1 giusta (246 miscele passano). P2 giusta (A 248). P3 giusta (A contiene GoldenMax). P4 **sbagliata** (45%: A, B, C esistono tutte e tre). P5 giusta (A non e piu veloce della Riga 4). P6 giusta (nessuna delle tre sopra l'8% di DD totale).

## Limiti e questioni aperte
750 prove sulla stessa finestra: il vincitore e "buono qui", non garantito (nel 2013-15 nessuna miscela dei Golden supera il 53%). Set di Wim/community in campione, non provati sul feed FTMO. **Regola di Claudio 'in ogni challenge almeno un EA nostro creato da zero': queste miscele non la rispettano (tutti set UBS): serve decidere se darne uno al fratello o accettare la deroga.** Resta il rischio FTMO 'stesso set di terzi su piu conti' se due persone usano gli stessi set: qui le gambe sono disgiunte da quelle di Claudio. Nessun consiglio su taglie.
