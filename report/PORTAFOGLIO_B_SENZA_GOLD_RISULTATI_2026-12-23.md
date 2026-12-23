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
