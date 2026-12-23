# Portafoglio B con e senza GoldenEmily e StefyGold (23/12/2026)
Script `backtest_runner/simulatore/portafoglio_b_senza_gold.py`, dati `PORTAFOGLIO_B_SENZA_GOLD_DATI_2026-12-23.csv`. ESPLORATIVO: nessun criterio scritto prima (dichiarato).
Dati: report del tester a tick 2025-01..2026-11-13 dei set MEDIO (StefyGold MEDIO 0,45, non il PROP 0,23 dal vivo). Slippage misurato sottratto trade per trade: oro ingresso 2,5 / SL 0,3 USD/oz, indici 1,3 / 1,2 punti, USDJPY assunto; meno lo slippage d'ingresso gia' presente nel tester. Scala x = frazione dello slippage misurato (0,36 e 0,78 = intervallo del 21/12; 2 = stress). Challenge 80k: guardiano 4,7%, stop 9,5%, bootstrap a blocchi di 4 settimane, 5.000 percorsi.

| Portafoglio | x | netto | DD chiuso | peggior giorno | mesi neg. | passate / fallite | giorni mediani |
|---|---|---|---|---|---|---|---|
| B6 con Emily e Stefy | 0 | 73.574 | -3.862 | -2.084 | 3/23 | 100 / 0 | 71 |
| B6 | 0,36 | 65.995 | -4.232 | -2.087 | 3/23 | 100 / 0 | 78 |
| B6 | 0,78 | 48.587 | -5.314 | -2.089 | 6/23 | 99,6 / 0,3 | 100 |
| B6 | 1 | 39.469 | -5.886 | -2.090 | 8/23 | 99,0 / 0,9 | 121 |
| B6 | 2 | -1.977 | -8.925 | -2.668 | 11/23 | 36,8 / 53,4 | 203 |
| B4 senza Emily e Stefy | 0 | 34.872 | -3.915 | -2.084 | 7/23 | 99,5 / 0,1 | 147 |
| B4 | 0,36 | 33.498 | -4.137 | -2.087 | 7/23 | 99,3 / 0,2 | 150 |
| B4 | 0,78 | 31.707 | -4.437 | -2.089 | 7/23 | 98,9 / 0,4 | 156 |
| B4 | 1 | 30.769 | -4.594 | -2.090 | 7/23 | 98,6 / 0,4 | 162 |
| B4 | 2 | 26.504 | -5.309 | -2.096 | 7/23 | 96,3 / 1,4 | 177 |

Netto a x1 per gamba: ScalpTommy 15.301, DowCla 5.928, NasLory 5.274, YenZoe 4.265, StefyGold 4.787, GoldenEmily 3.913.

## Lettura
- A x0 Emily e Stefy aggiungono ~39.000 (53%): senza di loro il netto dimezza e i tempi raddoppiano (71 contro 147 giorni).
- Con lo slippage misurato il vantaggio si assottiglia: a x1 +8.700 (39.469 contro 30.769); a x2 il B6 va in perdita (-1.977) e il B4 resta positivo (26.504).
- Il B4 e' molto piu' stabile (netto 35 -> 27 mila da x0 a x2, passate 99,5 -> 96,3%); il B6 dipende dallo scenario (100% -> 37%).
- Giorno peggiore uguale (-2.084, 24/03/2026): e' di ScalpTommy/DowCla, non dell'oro.
- Il B4 e' dominato da ScalpTommy (50% del netto): concentrazione.
- Limiti: 23 mesi con oro e indici in rialzo; solo profitti chiusi; slippage di USDJPY assunto; ScalpTommy 273 operazioni, YenZoe 35; blocchi di 4 settimane = ~5 indipendenti; set di terzi non fuori campione; B4 non include Zoe, Artu, ClauBigben, GoldichiClau.

## Correzione e aggiunta: ScalpTommy ridotto (esplorativo, stessi dati, script `portafoglio_b_tommy.py`, dati `PORTAFOGLIO_B_TOMMY_RIDOTTO_DATI_2026-12-23.csv`)
- **Correzione:** il giorno peggiore (24/03/2026, -2.084) e' interamente di DowCla (ScalpTommy 0 quel giorno), non di ScalpTommy; infatti non cambia riducendo ScalpTommy.
- Riduzione = lotti di ScalpTommy x0,75 / x0,5 / x0,33 (profitti e costi in proporzione, PF invariato).

| B4 (senza oro) | Tommy | netto x0,78 | DD chiuso x0,78 | mesi neg. | passate / fallite | giorni mediani |
|---|---|---|---|---|---|---|
| 1 | 31.707 | -4.437 | 7/23 | 98,9 / 0,4 | 156 |
| 0,75 | 27.816 | -4.036 | 6/23 | 98,4 / 0,4 | 178 |
| 0,5 | 23.925 | -4.189 | 4/23 | 96,7 / 0,4 | 203 |
| 0,33 | 21.279 | -4.294 | 6/23 | 94,2 / 0,6 | 224 |
(stessi valori a x1: netto 30.769 / 26.943 / 23.118 / 20.517; a x2: passate 96,3 / 94,6 / 91,3 / 87,3).
Il DD chiuso non migliora riducendo ScalpTommy (4,4k -> 4,0-4,3k): il drawdown del B4 non viene da lui. Si riducono netto (-12/-25/-33%), passate e tempi peggiorano di 20-70 giorni.
B6 con Emily e Stefy: ridurre ScalpTommy a x0,5 abbassa il DD (5.886 -> 5.018 a x1) ma a x2 il portafoglio peggiora (-9.033, 70% fallite): senza ScalpTommy a pieno l'oro pesa di piu.

## Aggiunta: DowCla ridotto (esplorativo, `portafoglio_b_dowcla.py`, dati `PORTAFOGLIO_B_DOWCLA_RIDOTTO_DATI_2026-12-23.csv`)
B4 senza oro, slippage x0,78 (misurato), lotti di DowCla (e di ScalpTommy) scalati; il profitto scala in proporzione.

| ScalpTommy | DowCla | netto | DD chiuso | peggior giorno | mesi neg. | passate / fallite | giorni mediani |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 31.707 | -4.437 | -2.089 (24/03/2026, DowCla) | 7 | 98,9 / 0,4 | 156 |
| 1 | 0,75 | 30.192 | -3.939 | -1.756 (17/10/2025) | 7 | 98,7 / 0,3 | 164 |
| 1 | 0,5 | 28.677 | -3.996 | -1.768 | 6 | 98,4 / 0,3 | 175 |
| 1 | 0,33 | 27.647 | -4.222 | -1.776 | 6 | 97,9 / 0,3 | 178 |
| 0,5 | 1 | 23.925 | -4.189 | -2.089 | 4 | 96,7 / 0,4 | 203 |
| 0,5 | 0,75 | 22.410 | -4.122 | -1.678 | 6 | 95,6 / 0,4 | 216 |
| 0,5 | 0,5 | 20.895 | -4.054 | -1.690 | 6 | 94,2 / 0,3 | 230 |
A x2: passate 96,3 (1/1), 95,8 (1/0,75), 95,1 (1/0,5), 94,3 (1/0,33), 91,3 (0,5/1), 89,4, 86,7.
Lettura: DowCla x0,75 costa -5% di netto e +8 giorni, abbassa DD chiuso (-11%) e giorno peggiore (-16%); sotto 0,75 il giorno peggiore non scende piu' (il 17/10/2025 e' di NasLory, -1.625, piu' ScalpTommy -152) e il netto cala soltanto. Ridurre anche ScalpTommy aggiunge tempo (+50 giorni) senza abbassare il DD.
