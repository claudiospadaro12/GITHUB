# UBS R78 - RISULTATO: break-even su ScalpTommy MEDIO (19/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR78_20261218_2004`, parser `backtest_pipeline/ubs_r78_parse.py`, dati `UBS_NOTTE/RISULTATI_R78_2026-12-18.csv`. Criteri e previsioni scritti prima: `UBS_R78_CRITERI_2026-12-18.md`. 15/15 passate valide (qualita 98-100%).

## Cancello 1: controllo riprodotto
C0 = R63 al centesimo: W1 632 op PF 1,34 (+26.628, DD 5,87%), W2 440 op 1,46 (+24.135, DD 4,95%), T 273 op 1,48 (+16.491, DD 4,74%). PASSA.

## Valori di Exit_BE_start (500 / 1000 / 1500 / 2000) contro C0 - PF / netto in % di C0 / DD equity in USD
| Valore | W1 PF | W1 netto | W1 DD | W2 PF | W2 netto | W2 DD | T PF | T netto | T DD |
|---|---|---|---|---|---|---|---|---|---|
| C0 | 1,34 | 26.628 | 4.697 | 1,46 | 24.135 | 3.960 | 1,48 | 16.491 | 3.796 |
| 500 | 1,50 | 65% | 4.472 | 1,79 | 78% | 2.479 | 1,64 | 63% | 2.865 |
| 1000 | 1,47 | 72% | 4.321 | 1,73 | 86% | 2.798 | 1,55 | 67% | 2.838 |
| 1500 | 1,53 | 88% | 4.403 | 1,70 | 93% | 2.600 | 1,50 | 68% | 3.110 |
| 2000 | 1,51 | 94% | 3.484 | 1,67 | 98% | 2.902 | 1,55 | 82% | 2.735 |

## Verdetto (regola scritta prima): 0/4 valori migliorativi, break-even NON adottato
Il PF sale in tutte le finestre (W1 +0,13/+0,19; W2 +0,21/+0,33; T +0,02/+0,16) ma il cancello 3 richiede anche netto >= 90% di C0 in W1 e T e PF T >= C0 +0,10:
- 500: netto W1 65% e T 63% (cade).
- 1000: PF T +0,07, netto W1 72% (cade).
- 1500: PF T +0,02, netto W1 88%, T 68% (cade).
- 2000: PF T +0,07, netto T 82% (cade).
Il break-even alza il PF e riduce il DD (W2 -27/-37%, T -18/-28%, W1 -1/-26%) ma toglie il 2-35% del netto: taglia i vincenti. Peggior giorno chiuso uguale o migliore (-0,53/-0,67% contro -0,80/-0,63/-0,61%). Posizioni a cavallo del weekend: festivi (Venerdi Santo 2021, Black Friday 2022 e 2025) come in R63. Quota di operazioni sotto 2 minuti sale (13-32% contro 12-22%): irrilevante per FTMO, conta per Upcomers (tick scalping).

## Previsioni (6/8)
P1 controllo riprodotto 90%: giusta. P2 valore inerte 10%: giusta (nessuno). P3 PF T di 500 sotto C0 65%: SBAGLIATA (1,64 contro 1,48). P4 PF T di 2000 sotto C0 45%: giusta (1,55). P5 almeno un valore migliorativo 15%: giusta (nessuno). P6 >= 3/4 migliorativi 4%: giusta. P7 DD W1 cala per >= 3/4 55%: giusta (4/4). P8 netto T inferiore per >= 3/4 70%: giusta (4/4). P9 quota uscite a BE: non misurata direttamente (la proxy delle uscite sotto 2 minuti scende al crescere del valore, coerente).

## Osservazione post hoc (NON un cancello, non adottata)
Netto/DD (W1 / W2 / T): C0 5,67 / 6,09 / 4,34; valore 2000 7,19 / 8,18 / 4,96 (migliora in tutte e 3); valore 500 3,84 / 7,64 / 3,60. Solo il valore 2000 migliora il rapporto in tutte le finestre, scoperto guardando i risultati: serve una nuova prova con criteri scritti prima (altopiano 1800-3000, blocchi storici su US30F_T, tick) prima di pensare a un cambio.

Limiti: 4 valori di una leva sullo stesso periodo scelti prima ma letti dopo, 1 minuto per W1/W2, set di terzi (V5 di Sander), il tester non misura slippage ne richieste/giorno (ogni spostamento SL conta come richiesta per FTMO). Il set vivo ScalpTommy (magic 994012) resta invariato. Contatore prove ScalpTommy +15. Nessun consiglio su taglie.
