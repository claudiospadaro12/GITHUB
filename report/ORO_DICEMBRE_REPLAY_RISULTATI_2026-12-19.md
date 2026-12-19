# Replay dell'oro di dicembre contro la challenge FTMO 510359516 (19/12/2026)

Dati: export M1 XAUUSD del terminale FTMO_P4 (33.857 barre, 16/11-18/12, 0 errori; copia in `report/ORO_DICEMBRE_DATI/`). Sovrapposizione 16-18/11 con il mio storico: 4.092 barre, 99,8% identiche, differenza massima 0,07 USD = stesso feed e stesso orologio. Script: `backtest_runner/simulatore/replay_oro_dic_zoe.py` e `replay_oro_dic_ichi.py`. Criteri e previsioni: `ORO_DICEMBRE_REPLAY_CRITERI_2026-12-19.md`.

## GoldenZoe (donchian 55 H4, long, stop/trail 3 ATR)
| | Reale | Replay |
|---|---|---|
| Ingresso 1 | 03/12 16:00 a 3750,08 | 03/12 16:00 a 3749,60 (slippage +0,48) |
| Uscita 1 | 04/12 07:32 SL 3654,67 | barra 04:00-08:00, 3655,35 (-0,77R, stop a 121,9 USD) |
| Ingresso 2 | 07/12 01:05 a 3786,29 | 07/12 01:05 a 3785,17 (+1,12) |
| Uscita 2 | 09/12 21:09 a 3726,43 | barra 20:00-24:00, 3726,5 (-0,42R, stop 139,3) |
Nessun altro ingresso nel replay dal 15/11 in poi. Zoe ha fatto esattamente quello che il codice prevede: due falsi breakout seguiti da inversione del prezzo (da 3.884 a 3.656). Il lotto 0,03 e' il lotto 0,0375 arrotondato per difetto (rischio effettivo circa -20% del previsto).

## GoldichiClau (Ichimoku H1, long, cross opposto, SL 1,5 ATR)
Dal 04/12 il replay produce 5 ingressi, tutti e 5 reali (stessa ora): 04/12 19:00 (3766,50 contro 3766,79), 08/12 04:00 (3784,83 / 3785,29), 09/12 13:00 (3780,75 / 3780,81), 15/12 10:00 (3707,16 / 3707,64), 17/12 05:00 (3674,56 / 3675,01); nessun ingresso in piu. Slippage in ingresso 0,06-0,48 USD. Uscite: 4 su 5 identiche (cross il 07/12 17:00 a 3783,18 / 3783,23, SL 08/12, SL 15/12, cross 18/12 10:00 a 3669,60 / 3669,57). **Una differenza: 09/12 il reale ha chiuso alle 14:44:04 a 3776,46 (-4,35 USD/oz) con un ordine di mercato SENZA commento, a meta ora, con il prezzo fermo (3775-3777); il replay lo avrebbe fermato a SL 3755,4 alle 21:00 (-25,4 USD/oz, circa -330 EUR su 0,16 lotti invece di -64).** Le altre chiusure da cross del Goldichi hanno tutte lo stesso aspetto (ordine senza commento), ma sono tutte sul minuto :00; questa no: probabile chiusura manuale o riattacco dell'EA, DA CHIEDERE a Claudio. Non e' una regola dell'EA: non va contata come vantaggio.
Prima del 04/12 (26/11, 27/11, 01/12, 02/12) il replay ha 4 ingressi che nel reale non ci sono: l'EA non era ancora attaccato (non verificabile).

## Somma in USD/oz (7 operazioni, senza lotto)
Reale -197,8 contro replay -215,7 (-9%, tutta dovuta alla chiusura delle 14:44).

## UBS (Emily, Stefy): solo percorso del prezzo (motore chiuso, non rigiocabile)
- 09/12 22:44: buy stop Emily a 3821,37 riempito a 3829,31 = massimo della barra M1 (da 3811 a 3829 in un minuto, poi 3837 e ritorno a 3820 in 2 minuti): fill peggiore possibile, slippage 7,94 USD/oz (circa 230 EUR). L'uscita 22:46 a 3829,90 (+17,77) e' lo stop spostato sopra l'ingresso.
- 16/12 11:21: barra M1 da 3661,04 a 3648,10 (-13 USD): Emily e Stefy sell stop riempiti a 3651,72 contro livello 3654,05 / 3654,45 (miglioramento per il sell). Subito dopo rimbalzo: Stefy fermata a 3652,36 in 41 secondi, Emily trascinata dal trailing TP fino a +10,4 e uscita a 3662,08 (-379,54 EUR).
- 16/12 15:10: barra 15:10 da 3647,5 a 3636,8: Emily 0,40 uscita 3642,37 in 3 secondi (-10,5), Stefy +33,8.
Lettura: il prezzo di dicembre (range 3.570-3.854, inversione da 3.884 a 3.656) ha punito gli ingressi su breakout; gli EA hanno eseguito le loro regole. Perdita non attribuibile a bug, ma a (1) regime, (2) fill peggiori sugli stop in minuti di notizia, (3) rischio piu alto del previsto in 3 trade del Goldichi (set vecchio).

## Previsioni (scoring: <50% avvenuto = sbagliata, >=50% non avvenuto = sbagliata)
P1 Zoe 2/2 ingressi: giusta (80%). P2 Zoe nessun ingresso extra: giusta (60%). P3 Goldichi >= 4/5: giusta, 5/5 (55%). P4 ingressi extra del replay: sbagliata (50%, non e' avvenuto dal 04/12). P5 uscite coincidenti >= 70%: giusta, 6/7 (55%). P6 differenza P/L entro +-20%: sbagliata (45%, e' avvenuto: -9%). Totale 4/6.

## Cosa NON dimostra
7 operazioni; M1 OHLC (non tick); il replay conferma l'implementazione, non la bonta' delle strategie; nessun parametro ottimizzato su dicembre. Slippage di stop in minuti di notizia non rigiocabile.
