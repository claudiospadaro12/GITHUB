# B_pianifica34 - Estrazione regole operative (Emiliano, corso ABTG, Bande di Bollinger)

Fonti: trascrizioni Whisper small. Orari citati = ora italiana come li dice Emiliano (non verificata). Legenda: **FA** = cio' che fa lui; **RACC** = cio' che raccomanda; **NO** = cio' che dice di non fare. "MANCA" = non detto. "INCERTO" = trascrizione dubbia.

NOTA DATE: entrambi i file hanno nel nome 2026-04-26, ma in Pianifica 3 dice "oggi e' venerdi' Santo" [00:01:17] e in Pianifica 4 "buona Pasquetta" [01:30:49]: le registrazioni sono probabilmente di inizio aprile (data del nome file = INCERTA, forse data di caricamento).

---------------------------------------------------------------
# FILE 1: EMILIANO_Pianifica_3_2026_04_26_08_24_20_033.txt (1h49, lezione del mattino)
---------------------------------------------------------------

## 1. Tema
Prima lezione del "mese delle Bande di Bollinger": cosa sono (sensore di volatilita', non ipercomprato/ipervenduto), squeeze, "band reading" (prezzo che cammina sulla banda), due famiglie di strategie (trend following e mean reversion) e uso dei volumi (anche sull'ORB). Presenta un piano di trading e un algoritmo MQL5 (non ancora spiegato) con "due strategie". Le regole di ingresso/stop/target NON vengono ancora date ("dopo andremo a determinare" [00:33:30]).

## 2. Strategie / setup

### 2.1 Strategia A: "mean reverting" (uscita e rientro dalla banda) - solo abbozzata
- Mercato/TF: forex, indici, oro. TF di analisi "daily, H4, H1, M15, M5 per il timing" [00:10:13]. Parametri bande "standard ma adattabili per asset" [00:10:20].
- Orario: MANCA (dice che la contrazione e' di solito di notte per l'EURUSD [00:36:25]).
- Contesto richiesto: mercato in contrazione, bande parallele strette, mediana piatta: "Se le bande sono parallele strette il mercato e' in fase di consolidamento... i tocchi delle bande hanno un'alta probabilita' di ritorno alla media" [00:32:16].
- INGRESSO: MANCA ("sulla base di un setup che dopo andremo a determinare" [00:33:30]). Solo: tocco della banda inferiore -> long ([00:33:18] "vanno a toccare la banda inferiore, poi vanno verso il primo target").
- STOP: MANCA. Regola generale: "lo stop loss va posizionato prima dell'ingresso" [00:11:03].
- TARGET: primo obiettivo = parte mediana; secondo = banda opposta (parte alta della deviazione standard) [00:33:37]. "Entri, primo obiettivo, e poi ci sara' una particolare gestione della posizione" [00:33:55] -> gestione MANCA.
- Filtri: NO se le bande si inclinano e divergono: "cercare un'inversione basata solo sul tocco della banda e' pericoloso" [00:34:59]. NO se al tocco l'angolo della banda si apre: "attenzione, quello e' il momento dove puo' partire di impulso... forzare un'inversione... contro un momentum" [00:42:50].
- Esempio (RACC, oro H4): "con deviazione costante un tocco della banda superiore rappresenta un'estensione eccessiva che spesso precede una rotazione ribassista verso la mediana" [00:40:52]; ma se all'apertura dell'angolo non e' inversione [00:41:06].
- Rischio: 1-2% per trade, 3% giornaliero (vedi sez. 3).

### 2.2 Strategia B: "trend following" con le bande (band reading / breakout da squeeze) - solo abbozzata
- Mercato/TF: MANCA (EURUSD, oro, DAX mostrati come esempi).
- Contesto: squeeze = "bande che si restringono e media mobile mediana piatta" [00:58:07-00:58:29]; "piu' e' lungo il periodo di contrazione, piu' l'energia accumulata" [01:00:08]. Non si conosce la direzione in anticipo.
- INGRESSO: "attendere il taglio della banda esterna accompagnato da un aumento dei volumi" [01:05:06]; "c'e' una strategia che prevede l'ingresso in direzione" quando l'angolo cambia in uscita dalla contrazione [00:44:45]. Livello/trigger esatto, timeframe, tipo ordine: MANCA.
- STOP, TARGET, gestione: MANCA. Detto solo: in direzione "non esco perche' esce dalla banda, esco per altri motivi ma non per le bande" [01:37:31]; "uscire da un'operazione solo perche' il prezzo ha toccato la banda esterna durante una fase di espansione ampia e' spesso prematuro" [01:37:20].
- Persistenza del trend (concetto): prezzo oltre la banda = "direzionalita' pura" [00:55:45]; media che insegue il prezzo [00:54:52].
- Filtri: volumi crescenti; pendenza della mediana; "in un trend solido la banda superiore si inclina verso l'alto, la inferiore verso il basso e il prezzo cammina vicino a una delle due" [01:33:21].

### 2.3 ORB (15 minuti) con filtro volumi - cenno, "l'ORB lo prenderemo piu' avanti" [01:43:45]
- Mercato: DAX; esempio "ORB di ieri" su 15 minuti [01:10:46-01:17:08]. Orario: "sono le 8... 8:30... sono le 9" [01:10:57-01:11:14] INCERTO (frase originale: "siamo 15 minuti sono le 4 alle 8 del mattino quindi 8 e 30 quindi 8 le mattino sono le 9"); "La candela delle 8" [01:13:17].
- INGRESSO: breakout del livello ORB (massimo/minimo del range 15 min). Breakout valido se i volumi (istogramma tick volume al TF della candela) sono crescenti e superiori alla barra precedente [01:18:04] e (preferibilmente) superiori di una soglia rispetto al riferimento (candela/istogramma di apertura). Soglia: INCERTO. Frasi: "entriamo a mercato al breakout solo se abbiamo 1 e mezzo rispetto all'orbe, quindi almeno la meta' di questo range, addirittura se fosse 1 a 1 e' ancora meglio" [01:06:25]; "io personalmente entro anche a 0.5... per me e' necessario che ci sia almeno 1 a 0,5" [01:07:35]; "io entro se questa barra e' superiore... del 50% rispetto alla media" [01:14:11]; "di solito si prende almeno 0,5, cioe' il 50% dei volumi superiori" [01:17:39]. Definizione del riferimento (media? candela di apertura?) e se "1,5 / 1 / 0,5" sono multipli del volume di riferimento: INCERTO.
- "Per break usiamo il sederino della candela che apre fuori" [01:15:21] INCERTO (probabilmente: la candela che apre fuori dal range).
- STOP / TARGET ORB: MANCA.
- Esempio mostrato: rottura con picco di volumi che poi decrescono = niente ingresso, rientra nell'ORB ([01:13:44-01:16:41]); "se su questo livello ho un volume sopra, non sotto... crescita senza volumi puo' salire ma le probabilita' che rientri nell'orbe sono superiori" [01:16:34].
- Caso peggiore ammesso: la rottura avviene con volume ancora "rosso" (sotto il massimo precedente) e diventa verde solo dopo [01:29:14]. Sui TF superiori e' difficile che un volume superi l'istogramma in apertura [01:28:54].
- Il volume e' tick volume del liquidity provider del broker (parziale su forex; reale solo su mercati centralizzati) [01:22:40, 01:18:53].

## 3. Regole generali di rischio / mentalita'
- Rischio per trade 1-2% del capitale, "ma solo per un giornaliero il 3%" [00:10:42] INCERTO sul significato ("massimo 3% giornaliero" probabile).
- Il piano deve legare perdita massima, singola operazione e insieme delle operazioni [00:10:49].
- "La regola principale assoluta: lo stop loss va posizionato prima dell'ingresso; non si entra mai semplicemente al tocco della banda" [00:11:03].
- "Il principale nemico non e' il mercato ma l'anticipazione" [01:41:30]; "cercare inversione prima della conferma statistica e' l'errore" [01:41:50]. Ammette di tendere ad anticipare [01:41:44].
- NO: non entrare solo perche' il prezzo "e' a sconto o troppo caro": aneddoto DAX 2008, long dopo -16%/-20%, stoppato, poi il mercato fece +15% [00:48:08-00:49:52].
- NO: le bande non sono ipercomprato/ipervenduto [01:33:53]; non confondere espansione delle bande con direzionalita' [00:25:01].
- NO: strategie con incrocio di medie mobili ("belle solo sulla carta", segnale in ritardo) [00:54:16]. La media serve come indicazione del trend, non come segnale.
- NO: restare in posizione per mesi sui CFD (swap) [01:20:33]; "chi sta in posizione per mesi con il CFD ha sbagliato il mercato" [01:21:16].
- RACC: yen (JPY) fortemente direzionale, stare con il trend, non contro [00:37:46].
- RACC: filtro preliminare per ogni operativita' = fase di mercato (laterale vs direzionale): in direzionale breakout, in laterale mean reversion [00:35:30-00:36:15].
- Parametri per strumento (RACC): indici volatili (DAX, Nasdaq, US30) "37.3" [00:34:42] (periodo 37, deviazione 3: lettura mia, INCERTO); valute "22" [00:34:48] INCERTO (altrove: "media a venti periodi" [00:17:10], default); oro: frase incomprensibile "e sull'ora levo" INCERTO. Con bande da 22 su indici in espansione "a voglia prendere stop... molto vicine al prezzo" [01:04:26]. In squeeze prolungato su indici passare da 37 a 22 "migliora" (risposta a Stefano) [01:02:35].
- Routine (FA/RACC): studio del DAX, poi bande, poi opportunita' solo con le bande, poi studio di Media 200 e Fibo H4 [00:19:24]. Compito domenicale: S/R su monthly/weekly/daily e verifica del comportamento delle bande rispetto a S/R e alla "presection" (zone laterali passate) [01:37:57-01:38:31].
- Fasi dell'EURUSD nella giornata: contrazione di notte, espansione all'apertura UK/Europa, contrazione verso mezzogiorno, espansione con i dati delle 14:30, poi contrazione serale [00:36:25-00:36:46]. Oro: "alle 3 del mattino cambia direzione molto spesso" [00:39:10]; "dalle due e mezza alle tre" [00:39:43]; "tra le sette e sette" [00:38:46] INCERTO.
- Setup grafico (piano): media 200, media 9, media 21, "la tr in magde e l'rsi e l'uvapp" [01:42:59] INCERTO (probabilmente ATR/MACD/RSI/VWAP: da verificare a schermo). Gerarchia TF, checklist e "regole d'oro" nel piano, ma non lette qui.

## 4. Momenti da vedere a schermo (max 15)
1. 00:06:04 - segnali dell'algoritmo MQL5 con parametri di default ("tutti short"): capire cosa disegna l'indicatore e le due strategie.
2. 00:11:51-00:12:53 - bande standard su EURUSD vs parametri indici: periodi/deviazioni effettivi.
3. 00:14:31-00:15:05 - trend forte, prezzo che scorre sulla banda con inclinazione.
4. 00:15:47-00:16:36 - "zona grande di presection" e obiettivo naturale (cosa chiama presection).
5. 00:32:54-00:34:18 - fase notturna in contrazione: tocco banda inferiore e rientro verso mediana; dove cade l'orario.
6. 00:41:47-00:42:01 - angolo della banda in contrazione ("guardate l'angolo"): come lo misura a occhio.
7. 00:46:48-00:47:27 - prezzo molto oltre la banda (EURUSD/oro): esempio di cosa NON fare.
8. 00:50:51-00:51:24 - contrazione lunga e rottura: livello di breakout.
9. 01:06:11-01:06:54 - riga tracciata sul volume medio e livello "1 a 1" sui volumi.
10. 01:11:18-01:13:40 - ORB DAX: range 15 min, candela che rompe, orario reale (server/IT).
11. 01:13:44-01:16:59 - volumi decrescenti sulla rottura, istogramma rosso/verde, falso breakout.
12. 01:23:30-01:26:07 - istogramma dell'apertura come riferimento e colore (verde se > precedente).
13. 01:35:35-01:36:28 - dopo espansione le bande si chiudono, perdita di vigore; mediana inclinata.
14. 01:38:34-01:39:16 - studio in D1: livelli S/R e ritorno alla mediana.
15. 01:42:52-01:43:54 - piano di trading: indicatori sul grafico (sciogliere "tr/magde/uvapp") e checklist/regime delle bande su H4.

## 5. Regole TESTABILI (parziali; nessuna completa)
- T1 Squeeze + breakout banda esterna con volumi > soglia. Dato: mediana piatta, bande che si restringono, rottura della banda esterna con volumi in aumento. MANCA: soglia numerica di "piatta" e di restringimento, durata minima, TF, stop, target, uscita, definizione esatta del filtro volume, direzione/ordine.
- T2 Mean reversion in contrazione: tocco banda con bande parallele strette, target 1 = mediana, target 2 = banda opposta. MANCA: definizione di "stretta/parallela", conferma di ingresso, stop, gestione dopo il TP1, TF.
- T3 ORB 15 min con filtro volumi (volume della candela di rottura > barra precedente e > soglia 0,5/1/1,5 di un riferimento). MANCA: riferimento volume, soglia certa, stop, target, orario di apertura nel server, regole di uscita.
- T4 Filtro di regime "non fare reversal se bande divergono/angolo si apre". MANCA: misura dell'angolo/soglia.
- T5 Parametri per strumento (indici 37/3, valute 22 o 20/2, oro ignoto). Da verificare i numeri (INCERTO).
Conteggio regole complete testabili: 0.

---------------------------------------------------------------
# FILE 2: EMILIANO_Pianifica_4_2026_04_26_18_33_08_800.txt (1h35, "Pasquetta")
---------------------------------------------------------------

## 1. Tema
Seconda lezione sulle bande di Bollinger: ripasso, matrice decisionale (laterali = rientro, inclinate = continuazione), prima strategia di inversione ("reversal") con conferma di candela, pattern Larry Williams a tre candele, RSI/divergenze, esempio dal vivo su EURUSD (cosa non fare), uso di NotebookLM, protocollo operativo e checklist pre-trade (documento "20 regole d'oro", non letto in dettaglio).

## 2. Strategie / setup

### 2.1 "Reversal" / mean reverting sulle bande (prima strategia semplice) 
- Mercato/TF: multi-TF M15, H1, H4, D1 [00:08:14]; esempi su Nasdaq e EURUSD. Orario: MANCA (nota sul Nasdaq: espansione all'apertura USA 15:30 [00:08:48]).
- Contesto/condizioni (confluenza di variabili, [00:20:26-00:21:20] "dobbiamo avere una confluenza"):
  1. Il prezzo esce dalla banda "in maniera importante, meglio e'" [00:20:35] (soglia di distanza: MANCA).
  2. Livello di supporto/resistenza (in confluenza) - "supporti e resistenze daily, weekly e monthly" [00:18:59]; livello vicino al prezzo, non a 70 pip [01:15:15-01:15:34]; in alternativa "media mobile, supertrend o qualsiasi cosa che funga da ostacolo" [00:16:44].
  3. Bande orizzontali o in restringimento al momento del tocco: "il prezzo tocca la banda superiore/inferiore mentre le bande sono orizzontali o si stanno restringendo" [00:22:33].
  4. Conferma: "la banda opposta non si apre verso l'esterno, rimane piatta o punta verso l'EMA" [00:23:32].
  5. Candela di conferma: la candela successiva deve "aprire all'interno della banda" (esce e poi rientra) [00:20:49; 00:48:13]; pattern ammessi: pin bar (ombra lunga verso l'esterno), engulfing (corpo che ingloba completamente la candela precedente; l'ombra non basta [00:29:21-00:29:33]), doji [00:21:04; 00:45:14-00:46:20]. Piu' lunga l'ombra, piu' forte il rifiuto [00:45:33]. Nel caso doji: "la candela ancora successiva ci potrebbe dare l'ingresso" [00:47:51] (cioe' la doji da sola e' indecisione).
  6. Volumi: "se il pattern di inversione si forma con volumi elevati" rende il setup piu' forte [00:51:25].
  7. Momentum: RSI 14 come validazione; il tocco della banda deve avere divergenza (non basta ipercomprato/ipervenduto 70/30) [00:37:31-00:39:44]. Lui stesso: "raramente opero con le divergenze" [00:43:43].
  8. Se il prezzo chiude fuori dalla banda, "si osserva la chiusura successiva" [00:34:50]; "finche' non vediamo la chiusura non facciamo niente" [00:37:16].
  9. EMA 200 nella checklist pre-trade (uso preciso: MANCA) [01:29:06].
- INGRESSO: sulla candela di rientro/conferma (apertura della candela successiva nel Larry Williams [00:50:17]); tipo ordine e prezzo esatto per le altre candele: MANCA.
- STOP: MANCA come regola. Nell'esempio EURUSD short: stop "sopra questo livello di massimo" (sopra la resistenza daily) [01:18:45]; "il calcolo dello stop loss" e' uno dei 5 step del protocollo ma non spiegato [01:28:02]. Nel protocollo c'e' uno "stop-loss dinamico", gestione "la vedremo la prossima volta" [01:28:33].
- TARGET: parte mediana (media 20/37) "obiettivo naturale" [00:21:20]; protocollo: "il rientro nella banda coincide con il tocco della banda mediana, che funge da S/R dinamico nel trend opposto" [00:51:03] INCERTO (frase confusa). Dopo la mediana: da Fibo/banda opposta? MANCA ("fin dove li porto?" [01:23:18] senza risposta).
- RR: "se non ho spazio almeno 1 a 1 e' inutile entrare, a meno che non stiamo facendo scalping" [01:10:37-01:10:46].
- Gestione (BE, parziali, trailing): MANCA (rimandata).
- Rischio %: MANCA in questo file.

### 2.2 Three-bar reversal (pattern Larry Williams) sulle bande - "massima affidabilita'" [00:48:33]
- Versione short descritta: candela A chiude sopra la banda; candela B fa un nuovo massimo (sopra A); candela C apre all'interno delle bande, rompe il minimo di B e chiude all'interno [00:48:56-00:49:59]. Ingresso: "all'apertura della candela successiva" [00:50:17]. Versione long: MANCA (accennato "viceversa" solo per l'engulfing [00:46:20]).
- Frasi INCERTE: "la candela C... chiude all'interno della candela B" [00:49:54]; "un massimo superiore e un massimo inferiore a precedente con la rottura di questo minimo" [00:50:11]; nome "Eri Williams / Levi / Larry" (trascrizione).
- TF/mercato/stop/target/filtri S/R: MANCA.

### 2.3 Trend following / band walking (continuazione) 
- Inizio trend (RACC, [00:28:36-00:30:21]): espansione di volatilita' (squeeze), "il prezzo cammina sulla banda mentre le bande si inclinano bruscamente nella direzione del movimento", la banda opposta si apre verso l'esterno (divergenza) [00:28:43]; mediana inclinata nella direzione [01:02:09]; conferma: il prezzo non riesce a tornare verso la mediana, ogni ritracciamento si ferma prima o sulla mediana: "il tocco della banda e' un segnale di continuazione e non di inversione" [00:30:08-00:30:21]. Attenzione al quadro: non lo chiama setup operativo con ingresso.
- Uscita dalla contrazione con cambio d'angolo: "il cambio dell'angolo avviene all'uscita della zona di breakout" [00:17:58]; il prezzo "scorre come uno scivolo" fino a un livello di S/R/media/supertrend [00:14:04-00:14:36].
- INGRESSO, STOP, TARGET, gestione: MANCA. "gestione di posizione la vedremo la prossima volta" [01:28:27].

### 2.4 Matrice decisionale (RACC) [00:34:15-00:34:50]
- Bande laterali/orizzontali/strette + prezzo nella parte alta o bassa -> aspettarsi rientro (inversione).
- Bande inclinate verso l'alto/basso, aperte -> aspettarsi continuazione.
- Prezzo chiude fuori banda -> si osserva la chiusura successiva.
- Esempio Nasdaq (FA, [00:24:30-00:34:01]): bande abbastanza orizzontali ma non in restringimento, banda opposta che non si apre, prezzo che scorre sulla banda superiore e rifiuta la mediana; nessun engulfing -> NON short, "mi aspetto un'azione di breakout" / "piu' una situazione long"; cambierebbe visione solo con engulfing/pin bar con rientro dentro la banda [00:33:20-00:33:47]. Orario: mercati europei chiusi, USA in apertura (indici americani aperti, DAX chiuso) [00:04:41-00:04:51]; non e' sua una operazione.

### 2.5 Parametri per strumento/ora (RACC/FA)
- DAX in apertura europea: 37/3 [00:07:49] ("valori doni 37.3"). Nasdaq/US/S&P: durante la sessione europea, con volatilita' compressa, ok usare 22; "cambiamo i parametri soltanto quando siamo nella piena volatilita' dell'indice americano quindi dopo le tre e mezzo" [00:31:05-00:31:13] -> 37/3 dopo le 15:30 (ora italiana, da verificare). Valute: 22 default [00:06:01] INCERTO come numero (potrebbe essere periodo 22 o 20,2). Il confronto su H1 mostra che con 22 il prezzo ha toccato la banda superiore 4 e 3 volte mentre con 37/3 non l'ha mai toccata [00:06:15-00:06:45].

### 2.6 Esempio dal vivo EURUSD (FA, trade dimostrativo) [01:09:35-01:25:41]
- Contesto: prezzi "ben oltre" la banda di Bollinger (EURUSD), nessuna candela di rifiuto, nessun rientro. Dice che entrare short "solo perche' escono dalla banda" e' sbagliato ("qua sono entrato malissimo" [00:18:37] / "qua non ho avuto la minima opportunita' di gestirla" [01:20:32]; frase esatta riferita a un'altra posizione, INCERTO).
- FA: dopo aver tracciato il livello D1 di resistenza (massimo storico di giornata, "1.15637" [01:16:49] INCERTO; altri prezzi "1.16.179 / 1.16" [01:14:53] INCERTO) piazza 2 ordini (2 lotti, "forse potremmo evitare di entrare con due lotti" [01:22:37]) short su quel livello, stop sopra il massimo ("lo stop di tutta l'operazione me lo metto la'" [01:19:50]); chiude un long precedente su EURUSD [01:23:52]; poi chiude tutto in stop ("uscito di stop") [01:25:31].
- Lezione RACC: "la cosa che dobbiamo assolutamente aspettare e' il rientro nelle bande" [01:25:54]; "se c'era il livello di resistenza con i prezzi che rientrano nelle bande con una candela di inversione, allora si' che posso fare la mia operazione" [01:26:08].

### 2.7 Fibonacci (RACC, rimandato)
- Fibo H4 con le bande: prossima lezione [01:05:39]. Fibonacci solo in contesto di trend, non in laterale [01:07:43]. Obiettivi delle bande: banda esterna -> mediana -> banda opposta [01:08:11-01:08:24]. Regole Fibo: MANCA.

### 2.8 Protocollo operativo (documento mostrato, solo indice) [01:27:38-01:29:12]
- 5 step di ingresso: zona di estremo, conferma dell'esaurimento, validazione multi-timeframe (non vista), verifica distanza dalla banda mediana e inclinazione (verso il trend o si sta appiattendo), calcolo stop loss. Pattern di rientro: pin bar, engulfing, three bar reversal A-B-C. Segnali di esaurimento sui bordi; "protocollo di inversione a 4 fasi". Checklist pre-trade: contesto bande (orizzontali/inclinate), pendenza della banda esterna (appiattimento o ancora inclinata), chiusura candela con rientro confermato dentro la banda, pattern di inversione, divergenza momentum, EMA 200. Routine pre-market: contesto, bias rialzista/ribassista, M5 per lo scalping. Contenuto numerico: MANCA (non letto).

## 3. Regole generali di rischio / mentalita'
- Stop prima, non entrare solo perche' il prezzo e' fuori dalla banda (ripetuto: [00:36:21-00:36:34], [01:09:53-01:10:17]).
- "Dobbiamo aspettare delle conferme... vendere o comprare solo perche' escono e' una scommessa" [00:36:30].
- Tocco della banda va validato da momentum (RSI) altrimenti e' una "trappola della volatilita'" [00:37:16-00:37:31].
- "Bisogna arrivare preparati con almeno supporti e resistenze daily, weekly e monthly" [00:18:45].
- In un'operazione senza spazio almeno 1:1 non si entra (salvo scalping) [01:10:37].
- Importante stare fermi finche' lo strumento non da' candela di rifiuto [01:12:21-01:12:34].
- Non fidarsi di una sola AI: doppio controllo (NotebookLM + Claude) [01:06:32-01:07:11].
- Setup di inversione fallisce quando "il prezzo e' chiaramente fuori dalla banda" per via di errata lettura della forza inerziale del trend [00:35:35-00:35:53].
- Nel NotebookLM: contenuti didattici, non regole (nessun valore di test).

## 4. Momenti da vedere a schermo (max 15)
1. 00:05:00-00:06:45 - Nasdaq M15/H1/H4/D1: bande 37/3 vs 22, tocchi sulla banda superiore (4 e 3 volte).
2. 00:13:24-00:15:34 - contrazione poi espansione, media che taglia le bande, divergenza delle bande.
3. 00:17:16-00:18:28 - cambio d'angolo all'uscita dal breakout, prezzo che scorre sulla banda e si ferma.
4. 00:24:30-00:27:00 - Nasdaq di oggi: bande orizzontali non in restringimento, nessun engulfing, perche' scarta lo short.
5. 00:31:28-00:33:54 - bias long e cosa lo cambierebbe (engulfing/pin bar con rientro).
6. 00:34:59-00:35:29 - prezzi fuori dalle bande in condizione di scarsa volatilita' e rientro.
7. 00:38:44-00:39:30 - RSI 14 sul grafico: "terra di nessuno" vs divergenza.
8. 00:42:13-00:44:22 - divergenza RSI (esempio di Ricky), linee su massimi.
9. 00:46:43-00:48:17 - esempio candele: massimo fuori banda, ombra di rifiuto, doji dentro, apertura dentro la banda.
10. 00:49:05-00:50:17 - three bar reversal A-B-C sul grafico (quale candela e' B e cosa e' "dentro la banda").
11. 01:02:03-01:03:30 - esempio di fallimento: bande che divergono, mediana inclinata, nessuna candela di rifiuto.
12. 01:08:14-01:09:18 - Fibo su un movimento: obiettivi banda esterna-mediana-banda opposta.
13. 01:09:35-01:12:21 - EURUSD fuori dalle bande e livello di presection: prezzi/orario.
14. 01:13:32-01:19:27 - livello D1 di resistenza, ordini short, stop sopra il massimo (prezzi esatti, lotti, orario broker).
15. 01:27:20-01:29:12 - documento "regole d'oro / protocollo operativo / checklist": va letto il testo completo (contiene le regole numeriche).

## 5. Regole TESTABILI
- T1 Three-bar reversal short (A chiude sopra la banda, B nuovo massimo, C apre dentro e rompe il minimo di B e chiude dentro; ingresso all'apertura della candela successiva). MANCA: stop, target, TF, mercato, versione long, filtro S/R/volumi/bande piatte, se B deve essere fuori banda, uscita.
- T2 Reversal con candela di rientro: tocco banda con bande orizzontali o in restringimento, banda opposta non si apre, candela successiva apre dentro e e' pin bar/engulfing (doji non sufficiente), target mediana. MANCA: soglie di "orizzontale/restringimento", definizione numerica di pin bar, stop, prezzo ingresso, S/R in confluenza (distanza), volumi.
- T3 Matrice regime (bande inclinate/aperte = nessun reversal, solo continuazione; piatte = reversal). MANCA: soglia pendenza, periodo di misura.
- T4 Band walking: continuazione finche' i ritracciamenti si fermano alla mediana. MANCA: ingresso, stop, uscita.
- T5 Filtro RR minimo 1:1 (distanza dal target vs stop). Completo come filtro ma serve stop.
- T6 Parametri bande per ora/strumento (22 prima di 15:30 IT sugli indici USA, 37/3 dopo; DAX 37/3 alle 9:00; valute 22). Da verificare i numeri (INCERTO).
- T7 Filtro RSI 14 con divergenza (da lui poco usato). MANCA: definizione di divergenza.
Conteggio regole complete testabili: 0 (T1 e T2 sono le piu' vicine; senza stop e target).
