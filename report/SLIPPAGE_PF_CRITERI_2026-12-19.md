# PF con slippage reale: criteri e previsioni (scritti PRIMA del calcolo, 19/12/2026)

Domanda: quanto scende il PF di GoldenEmily MEDIO, StefyGold, NasLory MEDIO e ScalpTommy MEDIO v2 se a ogni ingresso a stop e a ogni uscita su SL si sottrae lo slippage misurato sulla challenge (`SLIPPAGE_E_CLASSIFICA_EA_2026-12-19.md`)?

## Dati (report del tester, gia nel container)
Emily = R70 C0A (2013-15), C0B (2020-26), C0T (tick 2025-26); Stefy = R37 S3MA (2013-15), S3MB (2020-26), S3MT (tick 2025-26), lotto MEDIO 0,45 (il PF non dipende dal lotto); NasLory = R33 MEDIOFW (2024-26), MEDIOFT (tick); ScalpTommy v2 = R63 MEDIOFW1 (2020-23), MEDIOFW2 (2024-26), MEDIOFT (tick).

## Slippage per unita (media misurata sui fill reali della challenge, 14 ingressi e 20 SL)
- Oro: ingresso 2,5 USD/oz (media di 6 ingressi: 7,94 / 2,72 / 2,33 / 1,12 / 0,67 / 0,07; mediana 1,7), uscita su SL 0,3 USD/oz.
- Indici USA (punti-indice): ingresso 1,3 (US100: 3,37 / 0,82 / 0,69 / 0,22), uscita su SL 1,2 (US30 e US100 insieme).
- Applicazione: costo = slippage x volume x contratto x 0,93 (oro, USD->EUR; indici 0,92-0,94, contratto 1, XAUUSD 100) su ogni deal `in`; per le uscite solo sui deal `out` con commento `sl`. Le uscite a TP, chiusura del venerdi o a mercato non hanno slippage.
- Scenari: x0,5 (circa la mediana), x1 (media misurata), x2 (caso peggiore: giornate di spike frequenti).

## Cancelli (interpretazione, non soglie nuove)
PF a x1 >= 1,15 = "regge"; tra 1,00 e 1,15 = "si assottiglia"; sotto 1,00 = "non regge". Soglie 1,15/1,20 gia usate nei round precedenti. Il tester a 1 minuto fa entrare gli stop al livello: questo test copre un limite noto.

## Previsioni (probabilita)
- P1: a x1 il PF di Emily 2020-26 scende di almeno il 15% in relativo (da 2,01): 60%.
- P2: a x1 Stefy 2020-26 resta >= 1,15: 70%.
- P3: a x1 NasLory a tick scende sotto 1,15 (partenza 1,25): 55%.
- P4: a x1 ScalpTommy perde meno del 10% di PF in tutte e tre le finestre: 45%.
- P5: a x2 almeno una delle 12 combinazioni EA/finestra scende sotto 1,00: 40%.
- P6: in relativo i due EA sull'oro (Emily, Stefy) perdono piu dei due sugli indici: 65%.
- P7: a x1 nessun EA passa da "regge" a "non regge" su una finestra lunga (2020-26 / 2013-15): 60%.

## Limiti
Slippage da UN periodo di 12 giorni di mercato con spike (16/12 e 09/12 dominano l'oro): puo sovrastimare o sottostimare; costo applicato a ogni operazione allo stesso valore (in realta e a code pesanti); conversione in EUR approssimata; niente effetto su gap di apertura; Emily/Stefy hanno lotto live diverso dal MEDIO di test ma il PF e invariato.
