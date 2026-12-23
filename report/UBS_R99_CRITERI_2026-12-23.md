# UBS R99 - EMILY E STEFY CON I LOTTI E I SET REALI, DAL 09/12 E DAL 14/12 (criteri e previsioni scritti PRIMA, 23/12/2026)

**Domanda:** in R98 Emily (tester MEDIO, partenza 16/11) non rifaceva l'operazione reale del 16/12 11:21 FTMO (-380), e il confronto con il reale era sporco (lotti MEDIO invece di K115, partenza lontana, EA reali attaccati dal 09/12). Qui: **gli stessi set e lotti caricati sul grafico FTMO** (`forward_demo/FTMO_FLOTTA_K115/6_GoldenEmily_MEDIO_FTMO_K115.set` StartLots 0,47; `9_StefyGold_PROP_FTMO_K115.set` StartLots 0,26, byte identici) a tick reali BCM, con **partenza 09/12 (momento in cui i set reali sono stati attaccati) e 14/12 (partenza fredda vicina)**, fino al 22/12. Serve a vedere se il tester, a parita di set e di stato iniziale, rifa gli ingressi reali (09/12, 16/12 x3 Emily, 16/12 x2 e 21/12 Stefy; 21/12 Emily) e di quanto differiscono prezzi e netti. Solo tester, nessun set vivo toccato.

## Esecuzione
4 passate XAUUSD H1, motore UBS 9.5, deposito 80.000, modello tick reali, `Risk=0` e `ForceSymbol=XAUUSD` imposti dalla riga (come il set vivo), da 2026.12.09 (Em9, St9) e 2026.12.14 (Em14, St14) a 2026.12.22. Orologio: FTMO = BCM + 1 h. Reale = `ABTG_DEALS_510359516_20261221_2218` (fino al 21/12 22:18).

## Cancelli (descrittivi, nessuna promozione)
- **G0** qualita tick >= 90% e report presente.
- **G1** ingresso reale "ritrovato" = ingresso del tester stessa direzione entro 5 minuti (FTMO = BCM + 1 h); riportata la quota per set e partenza.
- **G2** lotto del tester a prezzo reale confrontato col lotto reale (Emily 0,33-0,40, Stefy 0,26): rapporto riportato.
- **G3** netto del tester contro netto reale sulle stesse operazioni (reale Emily dal 09/12: circa -812 con commissioni escluse; Stefy circa -283; il giorno 21/12 incluso).
- Nessuna soglia, nessun set cambiato.

## Previsioni (prima dei numeri)
P1 Em9 apre un sell entro 5 minuti da 16/12 11:21 FTMO (10:21 BCM): 35% (ipotesi: lo stato iniziale dell'EA spiegava l'assenza in R98).
P2 Em14 lo apre: 40%.
P3 Em9 ritrova l'ingresso del 09/12 22:44 FTMO (buy): 90%.
P4 Em9 ritrova l'ingresso del 21/12 16:31 FTMO (sell): 70%.
P5 St9 ritrova tutti e 3 gli ingressi reali di Stefy (16/12 11:21 e 15:10, 21/12 16:31): 65%.
P6 Il netto del tester di Em9 sulle date degli ingressi reali e' superiore al reale: 80%.
P7 Em9 e Em14 hanno lo stesso numero di ingressi dal 14/12: 70%.
P8 Qualita tick >= 90% in tutte e 4: 90%.
P9 Il tester ha dati fino al 21/12 compreso (ultima operazione al 21/12 o dopo): 80%.

## Limiti dichiarati
Pochi ingressi (5-6 per set); set vivi K115 e tester su feed BCM contro feed FTMO (prezzi che differiscono di 1-2 USD nei picchi); nessun ritardo ne slippage nel tester; la partenza 09/12 e' quella nominale (l'attacco reale di Emily non e' noto al minuto); se il tester non rifa un ingresso reale la causa non si legge dal report (servirebbe il giornale Esperti del 16/12 sul VPS).
