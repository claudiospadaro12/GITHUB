# A_pianifica12 - Emiliano, Pianifica 1 e 2 (corso ABTG)

Nota generale di qualita': Whisper small, molti errori su numeri/termini. Ho marcato INCERTO dove la frase non e' affidabile. Ora italiana salvo diversa indicazione. I livelli di prezzo DAX citati a voce (364, 376, 345, 351, 360...) sono troncati (mancano le migliaia): non usabili come numeri.

---------------------------------------------------------------------
# FILE 1: EMILIANO_Pianifica_1_2026_04_22 (durata 01:30:27, live del 22/04/2026)
---------------------------------------------------------------------

## 1. Tema
Ripasso dei "tre pilastri" (basi/broker, strategia, mindset) con parti su margine, leva, due broker. Poi analisi dal vivo del DAX (D1/H4/H1, Fibonacci, struttura, weekly open, VWAP, pre-section, supporti/resistenze) con un'idea operativa short; parte finale con l'osservazione di una allieva (Paola) sulla dashboard Bollinger e spiegazione del Strategy Tester MT5 / ottimizzazione / parzializzazione.

## 2. STRATEGIE / SETUP

### 2.1 Analisi top-down del contesto (DAX) - metodo, non setup chiuso
- Mercato/TF: DAX, D1 -> H4 -> H1 (operativo consigliato H1 per chi inizia), VWAP in M15/H1. Orario: mattina presto, analisi alle ~08:49 IT (00:19:46).
- Contesto: "dobbiamo vedere anche il contesto" - ultima candela D1 + giorni precedenti (00:27:38-00:27:50). Candela di forza: "quando mi apre con questo tipo di forza, la candela successiva fara' sempre un movimento rialzista" (00:36:01) [lo dice per H4 rialzista; regola generale non confermata].
- Struttura: massimi/minimi crescenti, cambio di struttura quando si rompe (00:30:37-00:30:57); canale crescente unendo i punti (00:31:11).
- Fibonacci: "esclusivamente quando abbiamo un trend... in una fase laterale non si puo' utilizzare"; si prende dal minimo "da dove inizia il trend, non prima, non dopo" (00:29:31-00:30:00). Livelli di Fibo e "parte mediana della candela" come riferimenti (00:32:37-00:32:43).
- Pullback vs continuazione: "per me questo e' un pullback finche' non va oltre"; la candela di domani deve aprire sopra la parte mediana per essere continuazione (00:32:29-00:33:07).
- Livelli da monitorare sempre: "Weekly open line. Massimo/minimo della notte, massimo/minimo del giorno prima" (00:35:29-00:35:34). Weekly open = prezzo di apertura della domenica sera (00:35:08-00:35:17): "se stanno sotto continua lo short, se stanno sopra va long. Questo e' lo spartiacque" (00:39:26-00:39:35; la trascrizione dice "last baluardo", INCERTO sull'esatta formulazione).
- Supporti/Resistenze: tracciare daily, weekly, monthly; "alla sera della domenica l'unica cosa e' adeguare i weekly" (00:38:46-00:38:56). Si uniscono massimi con massimi/minimi con minimi; guardare "gli spike isolati" per tracciare i livelli (00:56:12-00:56:19). INCERTO: su unire spike vs corpi dice prima "e' giusto unire uno spike con una candela senza spike? No" (00:54:23-00:54:31) poi "devo sempre unire massimi minimi sugli spike" (00:54:49): la frase e' ambigua.
- Pre-section (aree di congestione passate): "quando i prezzi arrivano a toccare il floor della mia zona di presection... prendo al riferimento meta' del canale" come "ultimo baluardo" (00:40:45-00:41:18). Come regola lavora "sempre nell'area di congestione" (00:40:39).
- Conferma in multi time frame: "la resistenza daily corrisponde anche una resistenza weekly?" (00:56:45).
- Strategia da scegliere secondo il mercato: "stammattina faccio di riserva dei reversal sui livelli, perche' e' aperto gia' fortemente long... oppure aspettiamo l'ORB e l'ORB ci dice la direzione della giornata" (00:43:03-00:43:20). INCERTO su orario/range ORB (frase troncata "le ore, due minuti l'orb").
- Mancano: soglie numeriche di "forza" della candela, definizione di "ostacolo", TF di ogni condizione, orario esatto.

### 2.2 Short sul DAX a confluenza di resistenza (esempio dal vivo, 22/04)
- Mercato/TF: DAX, H1 operativo, confluenza con D1/H4. Orario: tra le 08:49 e le ~10 IT (la ripresa da 00:43 in poi).
- Contesto richiesto: giorno precedente fortemente short, candela odierna long fino sui massimi ("veniva da una giornata short importante, quindi il movimento poteva esaurirsi", 00:46:18-00:46:28); prezzo sotto weekly open; ostacoli: Fibo, mediana candela, VWAP H1, resistenze daily/weekly (due livelli, 00:57:48).
- INGRESSO: "quando arriva sul VWAP, io tendero' a shortarlo in corrispondenza di Fibonacci e della mediana della candela" (00:46:30-00:46:44); "In primistanza lo shorto" al livello di resistenza (00:58:02-00:58:10). Dettaglio: "io mi metto short 1 e 2... il secondo livello me lo metto in prossimita' del massimo della candela" (00:58:49-00:59:05). Ordini: "un ordine di un terzo sotto e un ordine di due terzi sopra" (00:46:58-00:47:04) - l'allocazione 1/3 - 2/3 e' "come money management che vi ho insegnato".
- STOP: "stop stretto" sopra il livello/spike. Numeri: "me lo metto sopra 400" (00:59:10) INCERTO (unita' e riferimento non chiari); "sopra lo spike non lo posso mettere" INCERTO (00:59:10). Vantaggio dichiarato: "il vantaggio competitivo? Lo stop!" (00:58:26).
- TARGET/uscita: parziale a 20 punti ("di solito un giusto trade-off della parzializzazione e' a 20 punti", 01:23:57-01:24:03); poi "fino alla prima zona di liquidita'" (01:06:14-01:06:19); obiettivo dichiarato = zona di liquidita' (01:24:21-01:24:28).
- GESTIONE: a 20 punti si porta a casa meta' e "porto lo stop in pari" (01:23:42-01:23:57; 01:06:24-01:06:31 "da 20 punti io mi porto a casa meta' posizione e sono pronto a rientrare"). Dice che chi non parzializza deve almeno mettere stop in pari ([01:24:58]). Trade-off dichiarato: se parzializzi guadagni meta' dell'obiettivo (01:25:05-01:25:42).
- RISCHIO: "uso la leva quando ho lo stop stretto" (00:59:52); esempio "100 contratti, 10 punti = 1000 euro" (01:00:17) INCERTO (quantita'). Ritiene "un'operazione al giorno, una, non due" (01:07:03). Obiettivo 20 punti/giorno (01:01:27-01:01:41).
- Filtri/condizioni di annullamento: se la candela H1 successiva apre sopra il VWAP H1 -> long, non short (00:49:42, 00:51:30-00:51:40); se non e' laterale non entra; "non e' direzionale, direzionale e' lo squilibrio... l'opportunita' e' quando e' laterale" (01:06:36-01:06:47, frase confusa, INCERTO).
- Dice di NON fare: attendere sotto/ordine sotto quando le candele di forza precedenti indicano che il prezzo superera' il livello ("e' inutile che sto sotto", 00:45:04-00:45:10); unire spike con candela senza spike (00:54:23).

### 2.3 Long se apre sopra il VWAP (variante, solo a parole)
- INGRESSO: "quando mi apre sopra il VWAP" (VWAP H1 o M15) la candela successiva (00:49:42-00:49:47; 00:52:27-00:52:33). TF: M15 VWAP sotto (sostiene) vs H1 VWAP sopra (barriera) = informazioni contrastanti (00:50:12-00:51:11).
- STOP/TARGET/gestione: MANCA ("valong fino a dove?" resta senza risposta, 00:51:45).

### 2.4 Osservazione di Paola sulla dashboard Bollinger ("Griglia Cross BB") + setup di Christian Bertacchi
(NON e' Emiliano che la descrive: e' una allieva, empirica "ho cominciato venerdi', non ho statistiche" 01:16:05-01:16:16; Emiliano la verifica come "corrette nella forma" 01:07:50.)
- Strumenti: dashboard su un grafico, setup di Christian Bertacchi su un altro (grafico a linea), supporti/resistenze sul terzo (01:11:22-01:11:39).
- Regola descritta: partire dall'H4 quando "H4, H12 [INCERTO: 'K12'], D1 e weekly sono in trend" (frecce tutte nella stessa direzione) (01:12:30-01:12:39; conferma 01:15:01-01:15:08). Guardare dove il prezzo sta rispetto alla banda Bollinger sup. (buy) / inf. (sell) e se le bande sono in squeeze o aperte (01:12:44-01:12:52).
- Filtro distanza: "il prezzo non deve essere troppo distante dalla banda" perche' fuori banda puo' ritracciare (01:15:19-01:15:39); soglia "all'interno dei 10 punti" (01:15:54-01:15:59) INCERTO (unita'/riferimento).
- Poi verifica S/R che favoriscono/ostacolano (01:13:05-01:13:26). Ingresso consigliato dopo le 09:00 ("sarebbe sempre meglio aspettare le nove", 01:14:41-01:14:52).
- Strumenti citati: FRANCO SVIZZERO/YEN e NZD/JPY INCERTO ("Franti Svizz, Royenne e New Zealand, Ienne").
- STOP/TARGET/rischio: MANCA.

### 2.5 Cenni (non descritti come regole)
- "Scalping cambio supertrend con incrocio di medie" (media veloce/lenta, 14/50/100/200 come parametri da ottimizzare) (01:19:17-01:19:51): solo come esempio di ottimizzazione nel tester; regole di ingresso/uscita MANCANO.
- Strategia "meccanica" di Giuseppe De Marco (target 50 pip) citata come esempio che, con S/R, migliora (01:26:43-01:27:29): regole MANCANO.

## 3. Regole generali di rischio/mentalita' (File 1)
- Il trading e' un'impresa, tre pilastri: basi, strategia, mindset (00:05:51-00:06:34).
- Strategia = setup + stop loss + take profit; "se manca anche solo uno... non e' una strategia" (00:11:54-00:12:17).
- Money management centrale: "il focus... come posso assicurarmi di perdere il meno possibile se ho torto" (00:12:40-00:12:53).
- Psicologia "80%" del successo, tecnica 20% (00:13:28-00:13:40); demoni: paura, avidita', fretta, overtrading ("killer numero uno", 00:13:50-00:14:08).
- Piano di trading e trading journal "non negoziabili" (00:15:15-00:15:33).
- Regola per le decisioni: "non si prendono mai nel mezzo della battaglia" (00:11:38).
- Due broker: tenere sempre due broker, strategie applicate "in base al broker che state utilizzando" perche' prezzi/medie differiscono (00:09:24, 00:18:38-00:18:58).
- Margin call su BCM: chiusura al 50% di margine, dalle posizioni piu' grandi in perdita (00:08:39-00:08:56); Onam INCERTO "26%" (00:09:59-00:10:08); leve 1:500 / 1:1000 (00:10:13-00:10:21, 00:21:44-00:21:48).
- Leva contrattuale (del broker) vs leva finanziaria (scelta da noi): esempio 1.000 euro con leva 1:10 = 10.000 (00:20:54-00:22:39). Citato "rischio 3% del conto" e capitale necessario per rischiare 1-2% (00:23:17-00:24:30), "con 1000 euro non si fanno i soldi" ([01:02:21]).
- Dice che il suo win rate e' ~82% ("8,2 operazioni positive su 10", 00:48:07-00:48:14) e che non fa correre le posizioni (scalper): "devo entrare bene" (00:48:27-00:48:33). E' un'affermazione personale, non verificata.
- "Parla ad alta voce" durante l'analisi (01:25:54-01:26:09); discrezionalita' + strategia > esecuzione meccanica (01:27:36-01:27:58).
- Condivisione delle dashboard (01:08:49-01:10:23).

## 4. MOMENTI DA VEDERE A SCHERMO (File 1)
1. 00:29:19-00:30:17 - Fibonacci sul DAX D1: da dove inizia il trend; quale candela/minimo usa e dove arriva il prezzo.
2. 00:30:45-00:31:36 - struttura a massimi/minimi crescenti e canale crescente: quali punti unisce.
3. 00:35:40-00:36:10 - candela H4 di forza + weekly open: dove sta il weekly open rispetto al prezzo.
4. 00:36:46-00:36:57 - "inefficienza" coperta da candela ribassista: quali candele e quali gap.
5. 00:39:54-00:41:18 - area di pre-section (zona di congestione) e meta' canale: come la disegna.
6. 00:42:30-00:42:50 - VWAP H1/M15 (versione "ponderata per volatilita'" regalata): aspetto e posizione.
7. 00:49:54-00:51:11 - VWAP M15 sotto vs H1 sopra il prezzo: discrepanza.
8. 00:53:42-00:54:57 - linea bianca che unisce spike con candela: esempio di cosa NON fare.
9. 00:55:44-00:57:57 - resistenza daily su livelli ~360/364 e ~351/376: livelli esatti, spike isolati.
10. 00:58:49-00:59:21 - posizionamento ordini short (1 e 2) e stop: dove sono rispetto alla resistenza e allo spike.
11. 01:03:54-01:04:35 - target raggiunto (30-37 punti), ordine superiore cancellato.
12. 01:11:19-01:13:44 - schermo di Paola: dashboard Bollinger, grafico a linea del setup di Bertacchi, frecce in trend.
13. 01:17:09-01:20:33 - Strategy Tester MT5, finestra input/ottimizzazione (medie, supertrend).
14. 01:23:42-01:25:28 - parzializzazione sul DAX e zona di liquidita' obiettivo.

## 5. Regole TESTABILI (File 1) e cosa manca
1. Filtro direzionale "weekly open": sopra = solo long, sotto = solo short. Manca: TF su cui valutare, con quale prezzo (chiusura/tick), come combinarlo con altri segnali, uscita.
2. Candela di forza H4 -> la successiva continua nella stessa direzione. Manca: definizione numerica di "forza" (punti/ATR/range), orizzonte, TP/SL.
3. Short su resistenza + VWAP + Fibo + mediana candela con ordini 1/3 e 2/3, parziale a 20 punti, stop in pari. Manca: livelli (come si identificano in codice), distanza dello stop (numero INCERTO), definizione di "confluenza", stop iniziale, TP finale, TF, filtro "contesto" (giorno prima short ecc.), formula VWAP (e' un indicatore regalato).
4. Parzializzazione a 20 punti con stop a pareggio sul DAX. Manca: percentuale da chiudere (dice "metà" a 01:06:24 e 01:25:05), come scalare l'indicatore ai diversi mercati.
5. Fibonacci solo in trend. Manca: definizione di trend, scelta dei punti di swing, livelli da usare.
6. Dashboard Bollinger multi-TF (H4,H12,D1,W1 in trend + prezzo vicino alla banda). Manca: definizione di "trend" della dashboard (indicatore non fornito), soglia distanza (INCERTO), uscita/stop/TP.
7. Stop "tecnico" non a distanza fissa. Manca: algoritmo di scelta.

---------------------------------------------------------------------
# FILE 2: EMILIANO_Pianifica_2_2026_04_25 (header: durata 03:29:00; il testo termina a 01:30:08; registrato 25/04/2026)
---------------------------------------------------------------------

## 1. Tema
Inizia a meta' sessione (nessun saluto) con calendario dati e comunicazioni (documento di profilazione dei trader, live serale alle 21:30). Poi: impostazioni delle Bande di Bollinger (indici vs valute), analisi dal vivo del DAX con supertrend/weekly/media 200/pre-section, gestione di un ingresso alla rottura con "ordine di copertura", ORB 15 minuti, gestione ordini intorno ai dati macro delle 09:45, e strategia semplice con Bollinger + S/R. NOTA: dice "oggi e' il primo aprile" (00:06:38) ma il file e' registrato il 25/04: INCERTO (probabile errore di trascrizione/ripresa). Le ultime 2 ore del file (durata 03:29) non sono nel testo: probabile lacuna.

## 2. STRATEGIE / SETUP

### 2.1 Bande di Bollinger - settaggi per mercato
- "Noi abbiamo dei settaggi differenti a seconda se andiamo a tradare le valute, gli indici o le commodity" (00:09:18-00:09:26).
- Indici (DAX, US30/"DAX US", NASDAQ, S&P "meno volatile ma va bene", UK): "37, 3" (deviazione/periodo non chiari, INCERTO: Whisper scrive "37 300", "373", "37, 3") (00:11:51-00:12:21; 01:24:30-01:25:09). Bande piu' ampie perche' volatilita' maggiore (00:11:17-00:11:28).
- Valute: valori standard, trascritti "22"/"20 22" (probabile 20, 2; INCERTO) (00:09:34-00:10:02; 01:25:09-01:26:44; 01:28:23-01:28:29). Dice che con i valori "37,3" sulle valute "non te ne va mai a prendere" (01:25:41).
- Lettura: bande che si allargano = aumento volatilita'; restringono = contrazione (00:12:36-00:13:42). "Non basta... che i prezzi escono dalle bande" (00:11:03-00:11:10).
- Spostamento all'H4: "se i prezzi dovessero andare sulla media 200 in H4 e sono fuori dalle bande e' probabile che possano scendere" (00:13:13-00:13:20) - condizione citata come "ulteriore" da prendere in considerazione. Manca: altre condizioni.

### 2.2 Bollinger + S/R (strategia "semplice, alla portata di tutti")
- Descrizione: "identificare un livello di supporto e resistenza weekly o monthly, in concomitanza della fuoriuscita dei prezzi dalle bande" (00:55:12-00:55:27; 01:04:41-01:05:16).
- Ingresso: INCERTO - frase di ingresso troncata: "prendo quando esce dalle bande io entro in posizione se..." (00:57:48-00:58:19). Resto MANCA.
- Mediana delle bande come "spartiacque": prezzi sopra = parte alta (direzione probabilmente long), sotto = bassa (01:06:10-01:06:25; 01:08:53-01:09:26: "obiettivi sono sempre probabilmente all'interno della parte alta"). Quindi: bande da usare "nella parte alta, nella parte mediana e nella parte bassa" (01:05:25-01:05:37).
- TF: "dall'M1 al monthly... M1 e M5 danno falsi segnali, tendenzialmente io lavoro in H1 e H4" (01:07:14-01:07:30). In volatilita' compressa: "quando le bande sono state superate io andro' nella parte mediana" (01:07:38-01:07:59) INCERTO.
- Stop/target/rischio: MANCA. Dice solo che uscirebbe/lascerebbe l'ordine e che "questa strategia e' voluta in scalping" (00:58:46) INCERTO.
- Mercato 'a metà': tocco della banda alta su M5 "si ferma e fa una sorta di resistenza" (01:27:03-01:27:19), frase confusa.
- Dice che prepara documentazione con "tre" strategie Bollinger (01:22:40-01:23:16): non descritte.

### 2.3 Strategia della "media 200 H4" (nome citato da lui: "strategia della media 200", 00:08:07-00:08:14)
- Mercato/TF: DAX, H4 (media 200 H4), con S/R weekly e D1.
- Descrizione: "la strategia prevede di mettere sulla media 200 un ordine sotto, un ordine sopra a una distanza di circa 25 punti" (00:21:09-00:21:14; INCERTO: trascritto "un istante circa 25 punti"). Nell'esempio il livello weekly e' a 57 punti dalla media, quindi decide: ordine 1 sotto il livello weekly; ordine 2 in concomitanza della media 200 (00:21:23-00:22:11, INCERTO sul numero esatto "57").
- Contesto: mercato rialzista forte, prezzo arrivato su resistenza weekly + media 100/200 + fine volatilita' giornaliera (00:19:42-00:20:36). Prima rottura di supertrend D1 e primo obiettivo = livello weekly.
- STOP/TARGET/rischio: MANCA nei dettagli. Stop "da un punto di vista tecnico" (00:20:44 e 01:20:31-01:20:44; vedi gestione).
- Regola collegata: se il prezzo sfiora l'ordine e rimbalza, non inseguirlo, eventualmente riposizionare l'ordine sotto (00:50:24-00:50:52).

### 2.4 Strategia "supporti e resistenze" (livello weekly/monthly)
- "Ho un livello di supporto weekly o monthly, un livello di resistenza... vado a piazzare un ordine sotto, un ordine sopra il livello" (00:21:37-00:21:58).
- Due ordini: il primo sotto il livello weekly, il secondo in concomitanza della media 200 (00:22:06-00:22:11). Distanza dal livello: "non lo metto mai esattamente su un livello, o un pip sopra o sotto, lo metto da 5, 6 pip, voglio essere eseguito" (00:42:01-00:42:08).
- Conferme da cercare: confluenze su altri TF (00:41:36-00:41:52; "floor passato, supporto weekly, pre-section"). Livello piu' importante determinato da "supporti/resistenze, pre-section, floor passati di supertrend, medie" (00:37:41-00:37:49).
- Stop/target: MANCA (solo "stop sotto il livello tecnico").

### 2.5 Supertrend (valori usati nei grafici)
- "primo supertrend 10,2,5" e "10,3,5" quello "che segue i prezzi da distante" (00:15:41-00:15:51). INCERTO "10,2,5/10,3,5" = ATR 10, moltiplicatore 2,5 / 3,5 (3?) - trascrizione non chiara. In CLAUDE.md i moltiplicatori 2,5/3/3,5 sono noti, ma qui non lo dice chiaramente.
- Importanza: "secondo e terzo (supertrend) acquisiscono un valore piu' importante" soprattutto in D1 (00:16:05-00:16:30); su M15/M30/M1 il primo e' "insignificante", il secondo e il terzo sono livelli importanti (00:52:07-00:52:20).
- Idea di entrata: ordine sul secondo vs terzo supertrend (00:52:20-00:52:57, 01:14:01-01:14:10): "se vi sfiora... sposti l'ordine nella seconda area" (INCERTO, frase confusa).

### 2.6 Rottura dei massimi/minimi della notte (pre-apertura DAX)
- "L'unica strategia che qua ci permetteva di entrare era la rottura dei massimi della notte, minimi e massimi della notte" (00:23:28-00:23:34). Condizione: mercato rialzista, candela di forza aperta sopra il livello (00:23:03-00:23:20); orario: pre-apertura/apertura DAX (apertura 09:00 IT, segnali ~09:00-09:11).
- Ingresso: "sono entrato alla rottura della candela" (00:24:31); ingresso "con stop" (00:24:07-00:24:15). Stop: sotto l'area di confluenza (00:26:12-00:26:23). Gestione: riduce la size se "fa fatica" (00:26:36-00:26:47). Target/uscita: MANCA (primo livello dove si puo' fermare).
- Mancano: parametri esatti, finestra della "notte" (non definita in questo file), size.

### 2.7 "Ordine di copertura" (hedge) - tecnica di gestione
- Descrizione: ordine "uguale e contrario" alla posizione, per bloccare la perdita come se fosse uno stop (00:28:10-00:28:32): "ordine di copertura... blocco la perdita, e' pari partito, piu' venti, meno venti" (00:28:49-00:28:56); "meno 20 contratti" (00:28:32).
- Quando: se l'operazione "fa fatica" a salire; posizionato alla rottura del minimo della candela / del trading range (00:28:38-00:29:41; 00:34:49-00:35:12). "La utilizzo in scalping su strumenti molto volatili" (00:29:17-00:29:28; 00:44:06).
- Poi: lascia la posizione di copertura in profitto su un livello ben identificato (supporto D1/weekly/pre-section) e tiene solo quella in perdita; stop dell'altra sotto/sopra livello tecnico (00:36:43-00:37:01; 00:39:26-00:39:55). Cosa da evitare: "se non individui bene la zona... la perdita potrebbe ampliarsi" (00:40:02-00:40:15).
- Rientra con ordini in direzione del bias (20 contratti long alla rottura del massimo, "valorizzo la mia posizione del doppio", 00:30:53-00:31:18) INCERTO sul dettaglio.
- Dice di rilasciare lo short solo dopo che i due ingressi sono eseguiti e con lo stop sopra i due livelli (00:41:11-00:41:26). "E' una strategia non semplice" (00:29:12).
- Dice di NON fare: entrare long sullo stesso livello mentre si e' short ("aumentiamo il rischio", 00:54:18-00:54:25) INCERTO.
- Alternativa di emergenza: pulsante destro mouse -> "operazioni in blocco -> chiudere tutte le posizioni" (00:44:56-00:46:18).

### 2.8 ORB (accennato)
- "Andiamo ad applicare adesso la candela 15 minuti, andiamo a vedere cosa ci dice l'ORB" alle 09:11 (00:35:17-00:35:28) -> range ORB 15 minuti (INCERTO se "15 minuti" e' il range dell'ORB DAX). Una domanda allieva su "lavorare all'interno dell'ORB" (00:35:34-00:35:58) resta senza risposta nel testo. "L'unica cosa che non abbiamo ancora fatto e' l'ORB" (01:12:16-01:12:21). Regole ORB complete: MANCANO.

### 2.9 Gestione ordini/notizie
- Dato macro alle 09:45 (PMI): "stiamo attenti alle 09:45" (00:00:54); "French... si e' disostato di tantissimo" (01:21:15) INCERTO sui valori (-1,1 atteso / 1,4). Regola: spostare/ritirare ordini se non seguiti; "lo stop e' sempre da un punto di vista tecnico... a volte ci ostiniamo a metterlo dove non e' tecnico e poi il mercato riprende" (01:20:31-01:20:52); uscita anticipata con notizia (01:23:52-01:23:57).
- Spostare ordini quando il prezzo "sfiora" ma non li prende e il minimo accelera: "se mi sfiora e io sono vicino e' molto probabile che lo superi" (01:21:59-01:22:21). "Non inseguite mai i prezzi" (00:50:24-00:50:52).
- Posizione dello stop: sotto il supertrend/livello tecnico; "lo metto a 23-149" (00:49:55) INCERTO.

### 2.10 Strumento di sizing
- Tool "in automatico" in cui si trascina una linea tecnica (livello di stop) e calcola la size corretta dal rischio % (01:10:28-01:10:57); lo mette nell'area riservata. Processo dichiarato: setup -> stop (1, 2, 3% del conto) -> size (00:56:08-00:56:30); critica a chi usa size costante e stop tecnico (00:56:32-00:56:56).

## 3. Regole generali di rischio/mentalita' (File 2)
- Processo: piano di trading, journal, statement completo, documento di profilazione (00:01:35-00:04:00; 00:05:41-00:06:21).
- "L'approccio deve essere statistico... 80% quindi otto volte su dieci l'operazione va a target, avete un bias in piu' per tenere le posizioni" (01:00:50-01:01:21). Affermazione sua, non verificata.
- Lo stop deve essere tecnico; stop 1-3% del conto (00:56:15-00:56:30).
- Se "fa fatica": ridurre la size (00:26:36-00:27:10).
- Non inseguire i prezzi (00:50:41-00:50:52).
- "Quando si e' in difficolta' e non si capisce, chiudere tutto" (00:46:01-00:46:18, ordine in blocco).
- Con ordine non piu' valido: toglierlo (00:58:19-00:58:33; 01:14:43-01:14:48).
- "Non rilasciate la posizione perche' vedete che il mercato va in un'altra direzione" (00:58:33) INCERTO.

## 4. MOMENTI DA VEDERE A SCHERMO (File 2)
1. 00:08:22-00:10:02 - inserimento Bande di Bollinger e cambio settaggio 22 vs 37,3: parametri esatti nella finestra.
2. 00:11:28-00:12:21 - confronto bande classiche vs 37,3 sul DAX.
3. 00:14:31-00:16:30 - D1 DAX: supertrend primo/secondo/terzo e parametri nella finestra (10,2,5 / 10,3,5).
4. 00:18:57-00:19:42 - tracciamento livello weekly (massimi/minimi contrapposti) sul DAX.
5. 00:20:09-00:20:36 - H4: media 100/200, resistenza e fine volatilita' giornaliera: confluenza.
6. 00:22:06-00:22:34 - posizionamento dei 2 ordini (sotto livello weekly e sulla media 200).
7. 00:24:07-00:24:40 - ingresso alla rottura al DAX: candela, livello, stop.
8. 00:27:42-00:28:56 - ordine di copertura: dove lo piazza (-20 contratti) e cosa blocca.
9. 00:31:10-00:31:40 - ordine long sopra il massimo con stop: posizione relativa.
10. 00:38:22-00:39:35 - D1 massimi/minimi contrapposti per scegliere il livello di supporto dove liberare lo short.
11. 00:42:17-00:42:28 - confluenza: M15/D1 supertrend, bande e tre livelli su cui rilascia.
12. 00:47:19-00:50:00 - scelta fra livello di supporto e livello di pre-section piu' in basso per l'uscita e stop a "23-149".
13. 01:02:09-01:03:14 - grafico con ordine al mercato: valorizzazione e stop.
14. 01:05:25-01:06:25 - bande di Bollinger: parte alta/mediana/bassa del canale.
15. 01:14:01-01:16:24 - ordine sul secondo supertrend spostato (rottura minimo, accelerazione) e stop.

## 5. Regole TESTABILI (File 2) e cosa manca
1. Settaggio Bollinger per tipo di mercato: indici 37,3 (?), valute standard. Manca: valori certi (periodo/deviazione), commodity (nessuna indicazione).
2. Media 200 H4 su DAX con 2 ordini ai due lati (25 punti) + livello weekly. Manca: distanza esatta (INCERTO), stop, TP, filtri, orario, come si trova il "livello weekly" in codice.
3. Supporti/resistenze weekly/monthly con 2 ordini a +/-5-6 pip dal livello. Manca: definizione del livello, stop, target, gestione, rischio.
4. Rottura dei massimi/minimi della notte alla pre-apertura in mercato rialzista (candela di forza sopra). Manca: finestra "notte", stop numerico, TP, condizioni "bias rialzista", size.
5. Ordine di copertura (hedge) -20 contratti alla rottura del minimo candela. Manca: condizioni precise per "fa fatica", regole di rilascio, rischio; in piu' la nota: nei conti con hedging solo.
6. Mediana Bollinger come spartiacque long/short. Manca: ingresso, stop, TP, TF fisso (H1/H4 "tendenzialmente").
7. Esclusione/rinvio ordini a ridosso di notizie (09:45 PMI) se il dato si discosta molto. Manca: soglia "molto".

---------------------------------------------------------------------
# Problemi di qualita' della trascrizione (sintesi)
- File 1: dopo 00:03:42 una sezione audio breve (00:04:15-00:05:45) e' molto rovinata; numeri DAX troncati; parola "TREPETRO"/"trading" confusa; frasi di Q&A mescolano voci diverse (allievi) senza etichetta.
- File 2: inizia a meta' discorso; discrepanza durata (03:29:00 vs testo fino a 01:30:08) e "primo aprile" vs 25/04; parametri Bollinger e supertrend ambigui; molte frasi centrali su ingresso Bollinger troncate (00:57:48-00:58:19).
