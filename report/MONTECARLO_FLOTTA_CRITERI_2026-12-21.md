# Monte Carlo della flotta con lo slippage misurato (criteri e previsioni scritti PRIMA, 21/12/2026)

Spunto: testimonianza di un utente sulle prop (esecuzione peggiore del demo retail) + nostra misura sulla challenge FTMO (slippage 0,8% di 80k in 16 giorni). Domanda: quanto lo slippage e lo spread reali cambiano tempi e fallimenti di una challenge 80k con le gambe UBS di cui abbiamo le operazioni VERE del tester.

## Dati e flotta (solo cio che e nel container)
Operazioni dei report del tester BCM (1 minuto, 80.000, set cosi come live): GoldenEmily MEDIO (R25 T12B), YenZoe MEDIO (R27 MEDIOFW2), DowCla MEDIO (R29 MEDIOF60), StefyGold PROP (R37 S3PB), JackTsla e ArtùTsla MEDIO (R68, versione S/I per stagione USA). **NON incluse: Zoe, Artu, ClauBigben, GoldichiClau (simulatori Python / report non nel container) e NasLory (solo 2024-26).** Finestra comune 04/01/2021-31/07/2026 (~290 settimane).

## Metodo
- Profitti per operazione = come nel report (commissioni e swap del tester inclusi), assegnati alla settimana (lunedi-domenica) di CHIUSURA; profitti giornalieri = chiusi (nessun flottante: dichiarato; per queste gambe il flottante non peggiorava il chiuso nella misura del 21/12).
- Slippage aggiunto per operazione (i report sono a 1 minuto = slippage zero): ingresso su stop + uscita se chiusa da SL, per lotto x contratto x cambio: oro 2,5 / 0,3 USD/oz, Dow e Nasdaq 1,3 / 1,2 punti (valori di `slippage_pf.py`), USDJPY 0,03 / 0,002 yen, Tesla 0,03 / 0,01 USD per azione + differenza spread reale-test (0,30 - 0,13 = 0,17 USD per azione a giro). Scenari: slippage x0, x0,5, x1, x2.
- Bootstrap a blocchi: si estraggono settimane intere dal vettore congiunto di tutte le gambe (blocchi di 4 settimane consecutive, circolare), mantenendo la correlazione fra gambe; 5.000 percorsi per cella; la sequenza di giorni dentro la settimana e quella storica.
- Challenge 80k fase 1: target +10% (88.000) sul saldo, perdita giornaliera 5% e totale 10% dal saldo iniziale (72.000); Guardian: se il giorno chiude a -4,7% o peggio la perdita del giorno viene registrata a -4,7% (chiusura di tutto, giorno bloccato); stop totale 9,5%. Nessun minimo di giorni di trading. Limite 600 giorni di calendario = 'non finita'.
- Rischio: K = 1 (lotti come testati) e K = 1,5 (tutti i lotti x1,5). Nessuna taglia consigliata.
- Descrittivo: nessun cancello di promozione; si riportano quota di passate, fallite (totale 10% o Guardian totale), non finite, mediana giorni (solo passate), 10-90 percentile, quota di percorsi con almeno uno scatto del Guardian, perdita giornaliera massima.

## Previsioni
- P1 A K=1 lo slippage x1 riduce la quota di passate di almeno 5 punti rispetto a x0: 60%.
- P2 A K=1 lo slippage x1 allunga la mediana dei giorni di almeno il 15%: 65%.
- P3 A K=1,5 con slippage x1 piu del 10% di percorsi fallisce: 40%.
- P4 A K=1 con slippage x2 la quota di passate scende di almeno 25 punti rispetto a x0: 35%.
- P5 Il 5 percentile del profitto di 12 mesi (K=1, x1) e negativo: 40%.
- P6 A K=1,5 x1 almeno il 20% dei percorsi ha almeno uno scatto del Guardian: 35%.

## Limiti dichiarati
Solo 6 gambe (senza i 4 EA nostri da zero ne NasLory); oro in rialzo nel 2021-26 (un solo regime: il bootstrap non crea un ribasso che non c'e); slippage misurato su 6 fill d'oro (3 nello stesso spike) e 1-5 per gli altri: incerto; le serie sono a chiusura, non flottanti (il Guardian e il 5% giornaliero reale scatterebbero un po' prima); commissioni FTMO (~2,3-2,4 EUR/lotto per lato) non rifatte; ritardo di esecuzione non simulato (R81/R82: effetto piccolo salvo un trade di DowCla).
