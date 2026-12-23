# UBS R99 - RISULTATO: Emily e Stefy con i set e i lotti reali (K115), 09/12 e 14/12 -> 22/12/2026 (23/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR99_20261223_1945`: 4 passate valide (qualita tick 100%, dati fino al 21/12 compreso), motore UBS 9.5, deposito 80.000. Parser `backtest_pipeline/ubs_r99_parse.py`. Criteri e previsioni scritti prima: `UBS_R99_CRITERI_2026-12-23.md`. Reale = `ABTG_DEALS_510359516_20261221_2218` (orologio FTMO = BCM + 1 h).

## Esito
| Operazione reale (FTMO) | Tester (BCM) | Reale | Lettura |
|---|---|---|---|
| Emily 09/12 22:44 buy | fill 3823,17, +37 | fill 3829,31, +17,8 | **+6,14 USD/oz di slippage in ingresso** (spike), uscita comunque in profitto |
| **Emily 16/12 11:21 sell** | **NON c'e, nemmeno con partenza 09/12 o 14/12** | fill 3651,72, uscita 3662,08 [tp], **-379,5** | **operazione reale senza controparte, causa non trovata** |
| Emily 16/12 15:10 sell | entra 3642,70, SL a BE alle 14:14:00, +39 | fill 3642,09, uscita dopo **3 s** a 3642,37 [sl 3641,04], **-10,5** | **il reale ha spostato lo stop in pari (entry-1,05, come il tester) 3 secondi dopo l'ingresso, con prezzo sopra lo stop: chiusura immediata; il tester lo sposta dopo 4 minuti a prezzo sceso** |
| Emily 16/12 15:30 sell | +39 | +32,7 | fill 0,3 USD diversi |
| **Emily 21/12 16:31 sell** | 3614,83 -> 3627,66 [tp], **-467,2** | 3614,58 -> 3627,31, **-466,8** | **riprodotta quasi al centesimo: la perdita del 21/12 e' il comportamento previsto, non un'anomalia** |
| Stefy 16/12 11:21 sell | fill 3653,74, uscita 3652,27 (BE), **+35,7** | fill 3651,73, uscita 3652,04, **-7,6** | **fill reale 2,0 USD piu basso: il BE di +1 USD sul tester diventa -0,3 sul reale; una slippage di ingresso ribalta il segno** |
| Stefy 16/12 15:10 sell | fill 3643,32, uscita 3640,51, +68,2 | fill 3642,10, uscita 3640,70, +33,8 | fill reale 1,2 USD piu basso (slippage in ingresso), uscita 0,2 piu alta: meta del guadagno |
| Stefy 21/12 16:31 sell | -295,2 | -303,9 | riprodotta |

Ingressi reali ritrovati dal 09/12: **Emily 4/5 (80%), Stefy 3/3 (100%)**; con partenza 14/12 stessi ingressi dal 16/12 (le partenze 09/12 e 14/12 danno le stesse operazioni in comune: lo stato iniziale non spiega l'assenza del -380). Dal 09/12 il tester ha in piu solo l'ingresso di Stefy del 09/12 02:07 (+7,4: il reale non era ancora attaccato).

Netti (09/12 -> 21/12): **Emily tester -357, reale -812 (diff -455 = -380 dell'operazione assente + circa -75 di ingressi/slippage e commissioni); Stefy tester -188, reale -281 (diff -93: circa -43 dal fill del 16/12 e il resto commissioni e il +7,4 del 09/12 tester che il reale non ha).** Con i lotti e i set reali il tester dice che le due gambe, nei giorni in cui erano attaccate, sono **negative anche nel tester** (-357 e -188): la perdita reale e' in larga parte la strategia nelle sue giornate (21/12) piu 1 operazione senza controparte e slippage di ingresso.

## Previsioni (9/9 giuste)
P1 Em9 rifa l'operazione del 16/12 11:21 (35%) no; P2 Em14 (40%) no; P3 Em9 ritrova 09/12 (90%) si; P4 Em9 ritrova 21/12 (70%) si; P5 St9 ritrova i 3 ingressi (65%) si; P6 netto tester Em9 > reale (80%) si; P7 Em9 e Em14 stesso numero di ingressi dal 14/12 (70%) si; P8 qualita >= 90% (90%) si; P9 dati fino al 21/12 (80%) si.

## Lettura (nessuna promozione, nessun set toccato)
- Correzione di R98: l'idea che il tester dicesse "mese ottimo, reale pessimo" va letta cosi: il pool R98 a +16.134 viene dai 12 set per 33 giorni, di cui la maggior parte (16/11-04/12 e il 03/12, +7.758) quando Emily e Stefy **non erano attaccate**; **nei giorni comparabili (dal 09/12) il tester per le due gambe e negativo e vicino al reale** (Emily -357 contro -812, Stefy -188 contro -281).
- Il divario residuo e' piccolo ma ha tre cause isolate: (1) 1 ingresso reale di Emily del 16/12 che il tester non fa (-380), non spiegato dal report; (2) slippage di ingresso 2-6 USD/oz sugli spike (Emily 09/12, Stefy 16/12: un break-even di +1 USD diventa -0,3); (3) **Emily 16/12 15:10: lo spostamento dello stop in pari avviene nel reale 3 secondi dopo l'ingresso a prezzo ancora sfavorevole, nel tester dopo 4 minuti a prezzo favorevole** (stessa distanza dallo stop, tempi diversi: puo dipendere dalla gestione per tick del motore UBS in reale contro il tester a tick, non verificato).
- Per cercare la causa di (1) e (3) servirebbe il giornale Esperti del 16/12 del VPS (Emily, 11:00-11:40 e 15:10 FTMO); non si legge dai report.
- Limiti: 2 gambe, 5-6 ingressi per set; feed BCM contro FTMO (1-2 USD di differenza nei picchi); nessun ritardo nel tester.
