# Kit per misurare lo slippage reale di Emily (criteri e previsioni scritti PRIMA)

Data: 27/12/2026. Domanda: lo slippage reale dell'oro sugli ingressi a ordine stop e sotto, vicino o sopra il guadagno medio per operazione di EmilyXau? Da qui: Emily regge o erode.

## Cosa si misura e dove
- **Dove:** sul conto FTMO (challenge 510359516), non su BCM: lo slippage dipende dal feed e dal broker, e quello che conta e FTMO. Una demo BCM misurerebbe un altro broker; resta utile solo per vedere la convivenza Emily + Artu (non preparata).
- **Chi genera le esecuzioni:** tutti gli ingressi su ordine stop dell'XAUUSD (GoldenEmily 982062, StefyGold 992031, GoldenArtu, GoldichiClau, Zoe): lo slippage e una proprieta del broker/ordine, non del set. EmilyXau (993021-23) NON e caricata su FTMO: si usa il campione dell'oro in generale e lo si confronta con il guadagno di EmilyXau.
- **Strumento:** `ABTG_SlippageExport` (gia installato) + `RIGA_CONTROLLA_SLIPPAGE_FTMO.txt`, rilanciata una volta a settimana (venerdi sera dopo la chiusura o sabato). Ogni export copre 120 giorni: i deal si deduplicano per numero di deal, quindi il campione e cumulativo.
- **Analisi:** `backtest_runner/simulatore/slippage_kit_analisi.py <csv...>`.

## Definizioni
- Slippage d'ingresso `se` = prezzo eseguito meno prezzo dell'ordine, positivo se peggiore (USD/oncia). Solo ingressi su ordine stop (tipi 4-7) dell'XAUUSD.
- Slippage d'uscita `sx` = stessa differenza sugli stop loss (reason 4) dell'XAUUSD.
- Episodio = ingressi dello stesso minuto di orologio (Emily e Stefy entrano insieme: contano come uno).
- Guadagno di riferimento di EmilyXau MEDIO (R58, netto dei costi del tester): 2,09 USD/oncia a tick 2025-26 (199 op, il tester a tick contiene gia ~0,5 di slippage), 1,24 USD/oncia a 1 minuto 2020-26 (892 op).

## Verdetto (regole fisse)
1. **NON DECIDIBILE** se ingressi stop XAUUSD < 20 oppure episodi < 10. Si riportano i numeri, nessun verdetto.
2. Altrimenti si ricalcola il PF di EmilyXau MEDIO con `se` e `sx` misurati (stessa formula di `emilyxau_slippage.py`: costo = max(se - slippage gia nel tester, 0) x lotto x 93 + sx x lotto x 93 sugli stop):
   - **REGGE**: PF a tick >= 1,50 con la media, e >= 1,15 anche con il limite alto dell'intervallo al 90% (bootstrap sui fill).
   - **AL LIMITE**: PF a tick fra 1,15 e 1,50, oppure il limite alto porta il PF sotto 1,15.
   - **EROSO**: PF a tick < 1,15 con la media.
   - Il PF a 1 minuto 2020-26 e riportato come confronto (finestra piu severa, guadagno 1,24); non decide.
3. Lo slippage si confronta col guadagno al netto di quello gia presente nel tester: la regola "sotto 2 USD regge" del quesito non e sufficiente (a 1 minuto il guadagno e 1,24).
4. Il prezzo dell'oro dei fill (intervallo riportato) NON permette di dire nulla ai prezzi piu bassi: la domanda 3 resta una stima.

## Previsioni (scritte prima)
- P1: sui 92 deal gia noti (export del 21/12) il verdetto e NON DECIDIBILE (8 ingressi stop, 5 episodi): 95%.
- P2: con quei dati il PF a tick di EmilyXau MEDIO e fra 1,0 e 1,3 (la media 1,95 era B: PF 1,12): 80%.
- P3: dopo 4-6 settimane si raggiungono 20 ingressi e 10 episodi: 50%.
- P4: la media misurata con >= 20 ingressi e sotto 1,95: 60% (il primo campione contiene uno spike da 7,94).
- P5: verdetto REGGE: 25%; AL LIMITE: 35%; EROSO: 40%.
- P6: la mediana resta sotto la media (code a destra): 90%.

## Limiti
Campione piccolo e correlato (stessi minuti), un solo broker, oro 3.600-4.000 USD, regime di dicembre 2026, ordini a mercato e limite non misurati, lo slippage varia con la volatilita del minuto (le news pesano).

## Prova dello script sui dati gia noti (27/12, export del 21/12, 92 deal)
Riproduce le cifre del 21/12: 8 ingressi stop su 5 episodi, media 1,95 (IC90 per episodio 0,57-3,88), mediana 0,90 (IC90 0,37-2,72), peggiore 7,94; uscite su stop media 0,32; prezzo oro dei fill 3.615-3.829. PF di EmilyXau MEDIO a tick con questi valori 1,12 (1 minuto 2020-26: 0,58). Slippage d'ingresso di pareggio: **2,18 a tick (PF 1,00), 1,90 (PF 1,15), 1,39 (PF 1,50); a 1 minuto 0,96 (PF 1,00)**. Il verdetto e NON DECIDIBILE (8 ingressi, 5 episodi).
- P1: giusta. P2: giusta (1,12). P3-P6: da verificare con i dati.
- Lettura: la media attuale (1,95) sta fra il pareggio (2,18) e la soglia 1,5 (1,39): oggi sarebbe "AL LIMITE o EROSO" a seconda del campione; l'intervallo e troppo largo per decidere.

## Routine
Ogni venerdi sera (o sabato), dopo la chiusura: 1) trascinare `ABTG_SlippageExport` su un grafico FTMO (input di default: 120 giorni, tick XAUUSD), 2) rilanciare `RIGA_CONTROLLA_SLIPPAGE_FTMO.txt`, 3) mandare `Desktop\ABTG_RISULTATI\FTMO_SLIPPAGE_<data_ora>.csv`. Io lo aggiungo al campione (deduplica per deal) e rilancio lo script.

## Primo aggiornamento del campione (export del 26/12 22:14, 104 deal unici, `FTMO_SLIPPAGE_DATI_2026-12-26.csv`)
- Ingressi stop XAUUSD **11 su 7 episodi** (prima 8 su 5): ancora NON DECIDIBILE (servono 20 e 10). Nuovi: 23/12 17:18 (Emily 0,47 / Stefy 0,88) e 23/12 17:20 (Stefy 0,30); nessun nuovo ingresso dal 21/12 al 23/12 17:18 per Emily e Stefy se non questi.
- **Media 1,57 USD/oncia (IC90 per episodio 0,54-2,98), mediana 0,67 (IC90 0,30-2,33), peggiore 7,94**; uscite su stop loss invariate (n=10, 0,32). Prezzo oro dei fill 3.569-3.829.
- PF di EmilyXau MEDIO a tick con la media: **1,36** (prima 1,12); con il limite alto dell'intervallo 0,69, con il limite basso 2,47. Slippage di pareggio a tick: 2,18 (PF 1,00), 1,90 (1,15), 1,39 (1,50). Con la media attuale il verdetto sarebbe "AL LIMITE", ma l'intervallo contiene tutti e tre gli esiti: non e una conclusione.
- Ritardo fra trigger e fill sui 7 episodi con tick: 158-1.778 ms (mediana 809 ms).
- Previsioni: P4 (media < 1,95 con piu fill) per ora in direzione giusta (1,57), da confermare a 20 ingressi; P6 (mediana sotto la media) giusta (0,67 contro 1,57).
- Il campione e dominato da 7 episodi; lo spike del 09/12 (7,94) pesa ancora circa 0,6 USD sulla media.
