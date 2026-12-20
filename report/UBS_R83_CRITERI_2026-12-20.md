# UBS R83 - perche il 21/01/2025 lo stop stretto di DowCla non scatta con il ritardo: criteri e previsioni (scritti PRIMA, 20/12/2026)

Contesto: in R82 il PF di DowCla cala da 2,00 a 1,39-1,46 con ritardo, ma e un solo trade. Il sell del 21/01/2025 02:00 server con ritardo 0 e chiuso alle 02:02:27 da uno stop stretto (`sl 43403,98`, 20 punti sopra l'ingresso, impostato con una modifica alle 02:01:00); con 250/1000 ms/casuale quella modifica non c'e (solo una modifica a 02:00 al livello iniziale 44254) e il trade prende lo stop iniziale due giorni dopo (-2.262). Dal giornale del tester (log nello zip R82) il meccanismo non risulta: nelle altre 102 operazioni la stessa modifica avviene. R83 serve a descrivere, non a decidere.

## Prove (7 passate brevi a tick reali, 01/01/2025-24/01/2025, deposito 80.000, motore UBS 9.5, `ANNO80K_WIM_TESTER_SEL_DELAY.ps1`)
Set `DowNostro_MEDIO_F60.set` (byte identico a R29/R82, override solo Risk=0 e ForceSymbol=U30USD_T), ExecutionMode 0, 0 (ripetizione), 10, 50, 100, 250, 1000 ms. Il periodo parte dal 01/01 come in R82 (stesso stato), finisce prima del 25/01 (il trade si chiude il 23/01 nelle varianti con ritardo).

## Misure (descrittive, nessun cancello di PF)
Per ogni passata, dal giornale del tester (sezione log dello zip): (a) prezzo di riempimento del sell del 21/01 02:00; (b) righe `position modified [#8` fra 02:00 e 02:03 (SL scelti); (c) orario e prezzo di chiusura e profitto del trade; (d) numero di operazioni e PF della finestra; (e) quanti trade della finestra hanno l'uscita in orario diverso dal controllo a 0 ms.
Cancello C1 (controllo): la passata a 0 ms riproduce il trade del 21/01 chiuso alle 02:02:27 con SL 43403,98 (profitto -53,65) e la ripetizione a 0 ms e identica alla prima (stesse operazioni, stesso netto).

## Previsioni
P1 la ripetizione a 0 ms e identica alla prima: 95%. P2 la modifica dello stop stretto alle 02:01 manca a TUTTI i ritardi > 0 (10, 50, 100, 250, 1000): 55%. P3 manca gia a 10 ms: 40%. P4 per ogni ritardo > 0 il prezzo di riempimento del sell del 21/01 e diverso da 43383,60: 85%. P5 per ogni ritardo > 0 la prima modifica dello stop avviene al secondo del riempimento (02:00:00 + ritardo): 70%. P6 nella finestra al massimo un trade ha l'uscita in orario diverso dal controllo (quello del 21/01), per ogni ritardo: 70%.

## Lettura e limiti
Quello che emerge e descrittivo: se la modifica manca anche a 10 ms il meccanismo e legato allo spostamento del riempimento e non alla grandezza del ritardo; se compare a 10-50 ms e sparisce oltre, e legato alla sincronia. Non dimostra la causa dentro il motore UBS (l'.ex5 non si apre). Una sola finestra, un solo trade. Sul reale gli stop stretti scattano (DowCla del 09/12 chiuso in 5-20 minuti da SL trascinato con la latenza vera del VPS). Nessun set vivo viene toccato. Contatore prove DowCla +7.
