# Guida osservativa: UBS Optimizer (Profalgo LTD / forexeasolutions)

Sola osservazione. Nessuna ottimizzazione, backtest, portafoglio o salvataggio è stato avviato. Nessun pulsante operativo è stato premuto. Le credenziali e i numeri di conto non sono riportati.

Legenda: [VISTO a schermo] = visto nella finestra dell'app; [LETTO nella Help] = dal manuale integrato nell'app; [DEDOTTO] = mia inferenza, da verificare.

---

## 0. Versione e stato generale

- Titolo finestra: "UBS Optimizer", indirizzo locale http://127.0.0.1:8765/ [VISTO a schermo]
- Versione app 2.5, build 2026-12-17 07:34 [VISTO a schermo] (Aiuto, angolo in basso a sinistra)
- Il manuale EA citato nella Guida rapida è "Ultimate Breakout System (UBS) · EA version 9.0 · UBS Optimizer, October 2026 edition", Profalgo LTD · forexeasolutions [LETTO nella Help]
- Stato in alto a destra: "non configurato - apri Impostazioni" e "Licenza valida fino al 17/03/2027" [VISTO a schermo]
- Lingua dell'interfaccia: italiano, con alcune voci e tutta la Help in inglese [VISTO a schermo]
- Tema: "Standard (oro su grigio)" [VISTO a schermo]. Altra opzione: "Forexeasolutions (Profalgo: blu navy, blu e giallo)" [VISTO a schermo]

## 1. Mappa delle schede (nome esatto)

Barra di navigazione, da sinistra a destra [VISTO a schermo]:

1. Nuova ottimizzazione
2. Esegue
3. Test di stress
4. Messa a punto
5. Portfolio
6. Live
7. Impostazioni
8. Aiuto

Il flusso di lavoro, come lo descrive la Guida rapida [LETTO nella Help]:
0 Configurazione (terminale di test, EA, conto) → 1 Ottimizza → 2 Esegue (risultati e candidati) → 3 Test di stress → 4 Portfolio → 5 Esporta set file → 6 Live (conto reale contro backtest).

### 1.1 Nuova ottimizzazione [VISTO a schermo]

Card 1 "Impostazioni di prova":
- Nome di esecuzione: testo libero (esempio nel campo: "ad esempio il tremolio di Goldbot One")
- Simbolo: scelta simbolo
- Intervallo di tempo: menu da M1 a MN1; predefinito H1
- Esempio da / Esempio per: date; esempio 01/01/2020 - 31/12/2023
- Modellazione: OHLC a 1 minuto (predefinito) · Ogni tick è basato su tick reali · Ogni tick (generato) · Solo prezzi aperti
- Ottimizzazione: Algoritmo genetico (predefinito) · Algoritmo completo lento (ogni combinazione)
- Criterio: Saldo massimo · Fattore di profitto massimo · Guadagno atteso massimo · Minuto di prelievo · Fattore di recupero massimo (predefinito) · Rapporto di Sharpe massimo · Personalizzato (EA OnTester: EP/RF/TR/MTR) · Criterio complesso max
- Agenti di test: Rete cloud MQL5 (a pagamento, la più veloce) (predefinito) · Solo agenti locali (questo PC) · Locale + Cloud · Farm di rete locale · Locale + Farm di rete locale · Tutto: Locale + Rete locale + Cloud
- Strategia di ingresso: 1. Supporto/Resistenza di breakout · 2. Volatilità Breakout · 3. Range Breakout (predefinito: 1)
- Modalità dimensione lotto: Dimensioni del lotto manuale (predefinito), Rischio massimo per strategia (%), Rischio massimo per operazione (%), Rischio massimo per operazione (in denaro), Molti per saldo
- Dimensione del lotto manuale: 0.01 lotti (predefinito)
- Deposito: 100000 (predefinito)
- Valuta: USD (predefinito)
- Sfruttare (leva): 500 (predefinito)
- Nota a piè di card: l'ottimizzatore considera solo la finestra in-sample; il resto resta come dati out-of-sample per i test successivi [VISTO a schermo]

Card 2 "Set di ottimizzazione" [VISTO a schermo]:
- "Scegli file": carica un file .set (nessun file selezionato al momento)
- Menu "templates from the UBS set collection (20)": 20 modelli, tra cui Goldbot One, Gold Reaper, Indicement US30/US500/USTEC, Daytrade Pro, bitcoin Scalp Pro, più gruppi "Range_Optimization", "Volatility" ecc.
- "Gestisci i miei modelli…"
- Auto-detect: menu Stile (Scalper / Intraday / Swing), pulsante "Rilevamento automatico degli intervalli di ottimizzazione". Il testo del pulsante dice che l'app misura il simbolo nel terminale di test (circa un minuto, il terminale deve essere chiuso) e scrive i range. [LETTO nella Help: sezione 4 del Manuale 1]
- "Impostazioni del generatore" (collassato): Intraday · Supporto/Resistenza al breakout

Card 3 (sotto, non esplorata completamente): "Inputs to optimize" con la tabella dei parametri, pulsante di avvio. [LETTO nella Help: Manuale 1, sezione 6 e 8]

Il pulsante di avvio ottimizzazione non è stato premuto. [VISTO a schermo: non premuto]

### 1.2 Esegue [VISTO a schermo]

- Menu "Importa un'ottimizzazione che MT5 ha già… (0 nella cache)" + pulsante "Importa". MT5 conserva ogni ottimizzazione nella sua cache di test; importandone una si ottiene la stessa tabella dei risultati.
- Tabella vuota: colonne AVVIATO, NOME, SIMBOLO, TF, FINESTRA, MODALITÀ, STRATEGIA, STATO, PASSA. Messaggio: "Nessuna esecuzione ancora".
- [LETTO nella Help, Manuale 2 "Runs"]: 1 Elenco delle esecuzioni; 2 Pagina esecuzione con tabella risultati; 3 Backtest rapidi ("Quick backtests") sul grafico; 4 Selezione candidati con criteri, famiglie (entry/exit similarity, max per famiglia); 5 tabella candidati.

### 1.3 Test di stress [VISTO a schermo]

- Menu "choose a run or a collection…"
- Pulsanti: Nuova collezione · Rinomina (disattivato senza selezione) · Elimina (disattivato) · Esporta zip… · Importa zip…
- Testo: si sceglie cosa testare: i candidati di un'esecuzione o una raccolta di file set personalizzati. Batch, schede dei punteggi e panoramica appartengono all'esecuzione o alla raccolta selezionata.
- Stato attuale: nessuna esecuzione, nessuna raccolta.
- [LETTO nella Help, Manuale 3]: 
  - Test A · Out-of-sample / full history: backtest su tutta la storia; ogni anno fuori dalla in-sample è valutato a sé.
  - Test B · Real ticks vs 1-minute OHLC: due backtest sulla stessa finestra recente, uno su tick reali e uno su OHLC; devono concordare.
  - Test C · Parameter perturbation: candidato con ogni input scelto un passo più basso e uno più alto; la maggior parte delle variazioni deve restare in profitto.
  - Test D · Other symbols: stesso set su altri simboli, senza riscalare. Solo informativo.
  - Test E · Higher costs (citato nei titoli, non letto nel dettaglio).
  - Curva, duplicati e correlazione; sezione 4 con regole di verdetto e override; sezione 5 con avvio batch, cartella report, Little_Helpers, stop/riprendi/elimina, Export/Import.
- [LETTO nella Help, Manuale 3]: menu contestuale su una strategia con test completo (A): "Ottimizza…" e "Finetune…" (la scheda Messa a punto si alimenta da qui).

### 1.4 Messa a punto [VISTO a schermo]

- Pulsante "Regole di ottimizzazione…"
- Testo: piccole modifiche agli input ottimizzati di una strategia attorno ai valori attuali, mirate al suo peggior andamento fuori campione. Una variante è accettata solo se l'andamento ottimizzato migliora, l'intera cronologia migliora e nessun anno non modificato (o il periodo nel suo complesso) peggiora oltre la tolleranza.
- Avvio: menu contestuale "Finetune…" nella scheda Test di stress.
- Stato: "Nessuna ottimizzazione ancora".

### 1.5 Portfolio [VISTO a schermo, con dati reali presenti]

Dati presenti al momento: un portafoglio "44-strategy portfolio (44)", tutte le 44 strategie selezionate, broker "ICMarketsSC" [VISTO a schermo]. Non ho modificato nulla.

Controlli in alto:
- Menu portafogli · Nuovo · Crea un portfolio per me… · Rinomina · Elimina
- "Importa i report dei backtest di MT5…" (pulsante arancio) · Esporta zip… · Importa zip…
- "Il portfolio è per il broker": "come testato" (ogni strategia presso il broker del proprio backtest) oppure "tutti i backtest di ICMarketsSC"
- Seleziona tutto · Deseleziona tutto · checkbox "ricalcola da solo"
- "Copia i N elementi selezionati in un altro portfolio…" · "Rimuovere i N elementi contrassegnati…"
- "Preparare tutto per il bilanciamento…"

Tabella membri (colonne): STRATEGIA · DA · SIMBOLO · NUMERO MAGICO · PERIODO DI BACKTEST · TESTATO LOTTI · NETTO · PF · RF · MAX DD · EQ÷DD CHIUSO · SCAMBI COMMERCIALI · rimuovi (per riga). Click destro: report MT5 o rinomina; passaggio del mouse: grafico di crescita della singola strategia. [LETTO nella Help, Manuale 5]

Correlazione:
- Matrice tra le strategie selezionate, base "P/L giornaliero chiuso", con soglia cluster ≥ 0,7 (un cluster in questo caso)
- Selettori: giornaliero / settimanale / mensile; soglia cluster
- Legenda: 1 = vincono e perdono negli stessi periodi; 0 = non correlate; negativo = si compensano
- Testo di guida: nei cluster mantenere il candidato marcato "mantieni" (miglior verdetto, poi miglior fattore di recupero)
- "Portafoglio sottostante = il meno correlato dei 44 selezionati" con un campo numerico (0 = tutte; 2 o più = mantieni solo le meno correlate) [VISTO a schermo]

Risultati (esempio reale visto a schermo, periodo 01/01/2020 - 03/11/2026):
- Utile netto 372.541 (3725,4%) · Massima estrazione 3175 (31,7%) · Fattore di recupero 117,34 · Sharpe 5,73 · PF 1,73 · Scambi 24.644 · Correlazione media 0,04
- Rischio massimo 10% per strategia su 10.000 di deposito
- Dimensioni lotti: "come testato", "taglie personalizzate", "saldo al massimo prelievo", "saldo dell'utile netto", "rischio massimo per strategia (come da Expert Advisor)", "deposito", "rischio per strategia"
- Max DD da: "il report MT5, backtest completo" · "il report MT5 solo quando i periodi corrispondono" · "ricalcolato per il periodo del portafoglio" · "il file originale del set (HistoricalMaxDD)"
- Grafico con passaggi: "Show total and individual strategies / only the total / individual strategies only"; "profit (from 0)" o "balance (from the deposit)"; zoom trascinando.
- Periodo: "il periodo coperto da tutte le strategie selezionate" · "tutta la storia" · "periodo personalizzato"
- Pulsanti in basso: "Esegui il backtest su MT5…" e "Salva la configurazione completa del portfolio…". NON premuti.

Pannello "Max risk per strategy" / bilanciamento (da schermo e da Help):
- Modalità "correlation-weighted (daily)" [VISTO a schermo]
- "portfolio max DD ≤ ... % of the deposit" (campo obiettivo, ora 31,7% del deposito di 10.000) [VISTO a schermo]
- "group budgets (0 set)"
- "Find the smoothest portfolio…" (cerca il peso migliore per strategia). NON premuto. [LETTO nella Help, Manuale 5 sezione 5.6: obiettivo a scelta (rendimento annuo ÷ DD penalizzato dalla stagnazione, raccomandato; Sharpe; Sortino; fattore di recupero; rettilineità), con limiti: pavimento, tetto, spread massimo tra pesi, passo, numero di tentativi casuali]
- "Equalise the profits", "All to 10 %" [VISTO a schermo]
- Formula [LETTO nella Help, sezione 5.4 e schermo]: lotti = 0,01 × deposito × rischio% ÷ max DD a 0,01 lotti, arrotondati per difetto allo step del simbolo e portati al minimo; è la stessa logica della modalità "Max Risk Per Strategy" dell'EA.
- Salvataggio della configurazione completa (sezione 6 Help): crea un file set per ogni strategia in una nuova cartella con il nome del portafoglio. Campi scritti nei set: per modalità "max risk per strategy" Risk = 123, MaxRiskPerStrategy_Value = rischio %, HistoricalMaxDD = max DD a 0,01 lotti. Per "custom sizes/balance" sono usati Risk = 0 e StartLots, ecc. [LETTO nella Help]
- ForceSymbol: "un ForceSymbol vuoto ottiene il simbolo testato e il timeframe testato" [LETTO nella Help]. Lo scopo di "salva portafoglio per un altro broker" è far usare i nomi simbolo e i lotti minimi del broker di destinazione; il pannello avverte sugli orari del server [LETTO nella Help, sezione 2.9 e 6].

Scheda Live: vedi 1.6.

### 1.6 Live [VISTO a schermo]

- Menu "no account yet" · "Aggiungi un account…" · "Modifica" · "Elimina" (non attivi)
- Testo: la cronologia di un conto reale, letta tramite il terminale di test con la password di investitore (sola lettura). Non è possibile effettuare o modificare operazioni. Confronto con un backtest degli stessi file, operazione per operazione. La password resta su questo PC e non viene esportata.
- Per iniziare: nome utente, server di trading e password dell'investitore.
- [LETTO nella Help, Manuale 6]: sezioni "Adding a live account", "Fetching the history", "The account page", "A comparison", "Reading the result" (segno della differenza di prezzo, tessere, per strategia, operazioni abbinate, operazioni senza partner), "Why live and backtest differ".

Nota: non ho aggiunto alcun conto. Nessuna credenziale è stata inserita.

### 1.7 Impostazioni [VISTO a schermo]

Sezioni nell'ordine:

**Aspetto**: Tema (vedi 0).

**Terminale MT5 utilizzato per i test**: va usato un terminale NON usato per il trading o per i grafici. Ogni ottimizzazione avvia e chiude questo terminale, che deve essere chiuso prima di iniziare un'esecuzione. L'EA deve essere installato lì e la lingua deve essere inglese.
- Installazioni rilevate (elenco): MT5_Backtest; BCM Markets MT5 Terminal (Program Files); FundedNext_Manuale; Mt5_Ftmo_Prova; MT5_BCM_Opt (anche la variante "portable data"); MT5_BCM_Tester2. Nei percorsi visibili non ho letto dati sensibili.
- Campi: terminal64.exe, Cartella dati, Consulente esperto (menu EA), Conto nel terminale (menu, rilevato automaticamente; 1 conto trovato), pulsante "rileva di nuovo"; Accedi / Password / Server (campi del conto, non compilati né letti); Deposito predefinito 100000; Valuta predefinita USD; Leva predefinita 500; Ore massime per ottimizzazione 48; Agenti di test predefiniti (menu come in Nuova ottimizzazione, predefinito "MQL5 Cloud Network (paid, fastest)"); Timeout del backtest (minuti) 60; Base numerica magica predefinita 510000; Copia i report MT5 nella cartella (facoltativo) D:\UBS\reports; Copia i file .set generati nella cartella (facoltativo) D:\UBS\sets.
- Pulsante "Salva settings" (non premuto).
- Modalità: "questo terminale funziona in modalità normale (installata)". Per la modalità portatile scegliere la voce "(dati portatili)" in Installazioni rilevate. [VISTO a schermo]
- [LETTO nella Help, Manuale 7 sezione 4]: campi, modalità portatile, cartelle di output.

**Specifiche dei simboli · dimensioni minime del lotto**: l'app apprende lotti minimi e step dalla sonda di rilevamento. Un lotto inferiore al minimo viene alzato dall'EA (esempio nel testo: un backtest "a 0,01 lotti" su un indice con minimo 0,1 negozia 0,1). Pulsanti: Salva manualmente · Misurare nel terminale. Stato: nessun simbolo ancora rilevato [VISTO a schermo].

**Ora del server del broker · Fuso orario GMT e ora legale**: campi per ora legale invernale/estiva, "le date degli Stati Uniti / le date dell'UE", "L'orologio continua a funzionare", "Salva manualmente". Stato: "Nessun broker noto al momento" [VISTO a schermo]. La funzione Measure avvia il terminale di test per circa un minuto e legge le interruzioni del fine settimana (come l'EA AutoGMT); il terminale deve essere chiuso e la password del conto deve essere salvata [LETTO nella Help].

**Little_Helpers · diversi backtest contemporaneamente**: una copia aggiuntiva del terminale di test per eseguire batch in parallelo, uno per core. Campi: Quanti; checkbox "Scarica i tick reali con il terminale principale"; pulsanti "Crea/aggiorna i Little_Helpers", "Reimposta tutti gli helper…", "Spazio su disco…". Stato: nessun helper. Il terminale di test deve essere chiuso durante la creazione. [VISTO a schermo]

**Assistente IA (MCP)**: opzione per consentire a un assistente IA installato su questo PC (es. Claude Desktop o Claude Code) di leggere esecuzioni, report, portafogli e risultati dei conti reali, e di avviare operazioni. Solo su questo PC. Non riceve numeri di conto né password, ma ciò che legge viene inviato al fornitore dell'assistente. Stato: OFF. NON modificato. [VISTO a schermo]

**Registro delle applicazioni e diagnostica**: log giornalieri in "C:\UBS Optimizer\UBS Optimizer data\logs" (3 file, 4 KB), conservati 30 giorni. Pulsanti: "Salva il file zip diagnostico", "Apri la cartella dei log". Non premuti. [VISTO a schermo]

**Modifiche**: elenco versioni, dalla più recente. [VISTO a schermo]
- 2.5 (2026-12-16): ricerca del portafoglio più fluido non blocca più la pagina; correzione inserimento manuale dell'ora server del broker.
- 2.4 (2026-12-15): barre di avanzamento, aggiornamento rapido in portafogli grandi, backtest di portafoglio sui propri simboli.
- 2.3 (2026-12-05): correlazione per più di 300 candidati, selezione non sovrapposta.
- 2.2 (2026-12-04): grandi test di stress si aprono rapidamente; EA V9.98.
- 2.1 (2026-12-02): proposte di portafoglio bilanciate dai test di stress.
- 2.0 (2026-11-30): orari di trading per set della libreria; spazio disco dei Little_Helpers; simboli personalizzati sugli helper; EA V9.93.
- 1.9 … 1.0: storico in Impostazioni.

### 1.8 Aiuto [VISTO a schermo e LETTO nella Help]

Menu a sinistra: Guida video · Guida rapida · Manuale 1 · Nuova ottimizzazione · Manuale 2 · Esegue · Manuale 3 · Prove di stress · Manuale 4 · Messa a punto · Manuale 5 · Portfolio · Manuale 6 · Live · Manuale 7 · Impostazioni · Domande frequenti · Il grado di forma.
Pulsante "Open in a new tab" sopra il riquadro di lettura. Pulsante "Open on YouTube" nella scheda video.

**Guida video**: un solo video, "UBS APP VIDEO GUIDE V1 0" (Profalgo by Wim Schrynemakers), titolo in riquadro "UBS OPTIMIZATION APP QUICK VIDEO GUIDE – Step-by-step walkthrough". Durata NON letta (non avviato). Il video si riproduce nel riquadro solo con PC connesso a Internet. [VISTO a schermo e LETTO nella Help]

**Manuale 1 · Nuova ottimizzazione** (indice, sezioni principali) [LETTO nella Help]:
1. Prima di iniziare (cos'è un'ottimizzazione; cosa fa la scheda; cosa deve esserci)
2. Card 1 · Impostazioni di prova (campi; modellazione, algoritmo e criterio; strategia di ingresso; modalità lotto; in-sample e out-of-sample)
3. Card 2 · Set di ottimizzazione (tre modi: file .set; modello UBS; Auto-detect)
4. Auto-detect in dettaglio (stile; cosa misura; cosa scrive e regole; "What was set and why"; controlli dei lotti; combinazione con un set caricato)
5. Impostazioni del generatore (generali, stile, Range Breakout, range delle distanze, salvataggio/caricamento/reset)
6. Card 3 · Inputs da ottimizzare (organizzazione tabella; modifica valori e range; input bloccati; spazio di ricerca sensato)
7. Salvataggio: set file e modello
8. Avvio ottimizzazione (finestra di conferma; durante; a fine)
9. Tre procedure guidate (A: modello in 10 minuti; B: Auto-detect da zero; C: proprio file set)
10. Quando qualcosa non funziona; 11. Glossario

**Manuale 2 · Esegue** [LETTO nella Help]: 1 scopo; 2 elenco esecuzioni (colonne, apertura ed eliminazione, importazione da MT5); 3 pagina esecuzione (intestazione, durante, esecuzione fallita); 4 tabella risultati (colonne metriche e input, ordinamento/filtri/export, segni sulle righe, click destro); 5 backtest rapidi; 6 selezione candidati (perché, criteri, famiglie, classi di candidati e base magic number, tabella); altre sezioni fino al 7 (troncato nella lettura).

**Manuale 3 · Prove di stress** [LETTO nella Help]: 1 scopo, quattro test; 2 scelta (esecuzione o raccolta; raccolte di set personali; libreria UBS; candidati); 3 i test A–E, curva, duplicati, correlazione, numero di backtest per batch; 4 regole di verdetto e override, cosa l'app forza sempre; 5 avvio batch (cartella report, Little_Helpers), stop/riprendi/elimina, aggiunta di test, condivisione con altro PC (Export/Import).

**Manuale 4 · Messa a punto** [LETTO nella Help]: 1 idea e trappola (tre guardie); 2 avvio (menu destro, finestra regolata, input da muovere, set di una raccolta, regole che bloccano l'avvio); 3 cosa gira (ottimizzazione nella finestra regolata, backtest sulla storia completa, seguire un job); 4 confronto e verdetto (tabella, cinque controlli, grafico, accettazione di una variante, ottimizzare di nuovo, altri passaggi); 5 cosa diventa una variante accettata; 6 regole; 7 risoluzione problemi; 8 glossario.

**Manuale 5 · Portfolio** [LETTO nella Help]: 1 scopo e posto nel flusso; 2 portafogli e membri (creazione, aggiunta da esecuzione, import report MT5, tabella membri, lotti testati, menu destro, periodo, export/import zip, broker del portafoglio, "Build a portfolio for me"); 3 correlazione; 4 risultato (titolo e grafico, statistiche, "Max DD from", tutte le operazioni, "Run backtest in MT5"); 5 dimensioni lotti (come testato, personalizzate, saldo su max DD/utile, max risk per strategia, rifinitura, Find the smoothest portfolio); 6 Salva configurazione completa; 7 due procedure (A: dal set meno correlato ai file set; B: aggiungere un backtest esistente di un altro EA); 8 risoluzione; 9 glossario.

**Manuale 6 · Live** [LETTO nella Help]: 1 scopo, cosa serve, cosa resta sul PC; 2 aggiunta conto; 3 storico; 4 pagina conto (set collegati); 5 confronto (finestra, backtest dell'app, backtest propri, backtest di portafoglio); 6 lettura risultato (segno delle differenze, tessere e curva, per strategia, operazioni abbinate, senza partner, note); 7 perché live e backtest differiscono; 8 risoluzione.

**Manuale 7 · Impostazioni** [LETTO nella Help]: 1 requisiti (Windows, secondo terminale MT5, terminale portatile o normale, EA e storico prezzi); 2 installazione e avvio (cartella app, avvio, uso da telefono/tablet, cosa scrive e dove, build di test e licenza, log e zip diagnostico); 3 aspetto; 4 terminale di test (campi, modalità portatile, cartelle output); 5 specifiche simboli e fuso orario server; 6 Little_Helpers (cos'è, creazione, uso, rimozione, spazio disco, simboli personalizzati); 7 cosa l'app impone in ogni test; 8 consegna dell'app ad altri.

**Domande frequenti** [LETTO nella Help]: sezioni 1 Cos'è e cosa serve; 2 Licenza e installazione; 3 Nuova ottimizzazione; altre sezioni non lette per intero.

**Il grado di forma A–F** [LETTO nella Help]: 1 la curva graduata (giorni, drawdown, stagnazione); 2 cinque parti valutate da 0 a 1 (Straightness, Years, Drawdown, Stagnation, Concentration; per ciascuna è indicata la soglia 1 e 0); 3 punteggio ponderato; 4 la lettera; 5 esempio; 6 come viene usato.

### Licenza e avvertenze [LETTO nella Help, Manuale 7]

- Licenza legata a un PC: l'app mostra la pagina di licenza al posto delle schede se manca una chiave valida. Il codice del PC va inviato a Profalgo; la chiave inizia con "UBS1-". Chiave di altro PC, danneggiata o scaduta viene rifiutata.
- Data di scadenza: controllata con l'orario di internet quando disponibile, altrimenti con l'orologio del PC; retrodatare l'orologio può essere rilevato. (testo troncato, non letto per intero)
- Il primo avvio può mostrare un avviso di Windows SmartScreen per editore sconosciuto: il manuale indica "Maggiori informazioni › Esegui comunque". NON seguito, come da regole.
- Avvio: doppio clic su UBS Optimizer.exe (o start_app.bat nella versione sorgente). Una finestra console deve restare aperta; chiuderla ferma l'app. [LETTO nella Help]
- Non chiudere MT5 durante un'ottimizzazione e tenere chiuso il terminale di test durante l'esecuzione. [LETTO nella Help / avviso a schermo]
- Il terminale di test non deve essere quello usato per il trading. [VISTO a schermo]
- Cartella dati: "C:\UBS Optimizer\UBS Optimizer data\..." (log). [VISTO a schermo]
- Su MT5 fuori da Program Files e agenti locali: NON letto nel dettaglio, DA VERIFICARE nelle sezioni 2.1–2.2 del Manuale 7 e in Domande frequenti.

---

## 2. Procedure: "Come faccio a..."

Le procedure sono ricostruite dalle etichette e dalla Guida rapida [LETTO nella Help]. Non le ho eseguite.

**Preparare il terminale di test**: Impostazioni → Terminale MT5 utilizzato per i test → scegliere la voce in Installazioni rilevate → verificare EA in "Consulente esperto" e lingua inglese → selezionare il conto nel menu "Conto nel terminale" → Salva impostazioni. [DEDOTTO per la sequenza, il testo è VISTO]

**Avviare una nuova ottimizzazione**: Nuova ottimizzazione → inserire nome, simbolo, intervallo, finestra in-sample, modellazione, algoritmo, criterio, agenti, strategia di ingresso, modalità lotto e deposito → scegliere un set (file .set, modello UBS, oppure Auto-detect) → controllare la tabella Inputs da ottimizzare → avviare (pulsante in fondo, non ancora visto) → conferma → attendere in Esegue. [LETTO nella Help, sezione 8]

**Trovare i candidati e lanciare i test di stress**: Esegue → aprire il run → selezionare i candidati → Test di stress → scegliere run o raccolta → avviare il batch (test A, B, C, D) → leggere i punteggi e la curva. [LETTO nella Help, Manuali 2–3]

**Affinare una strategia**: Test di stress → clic destro su una strategia con test A completo → "Finetune…" → Messa a punto mostra le varianti accettate. [LETTO nella Help, Manuale 4]

**Costruire un portafoglio**: Portfolio → selezionare le strategie → guardare la matrice di correlazione → scegliere "correlation-weighted", il tetto di drawdown, la modalità lotti → controllare la curva e le statistiche. [LETTO nella Help, Manuale 5 e VISTO a schermo]

**Salvare il portafoglio per un altro broker**: Portfolio → "Il portfolio è per il broker" → scegliere il broker → verificare simboli, lotti minimi e orari del server → "Salva la configurazione completa del portfolio…" (crea file set in una cartella). [LETTO nella Help]

**Confrontare il conto live con il backtest**: Live → Aggiungi un account (nome utente, server, password investitore) → storico → leggere la comparazione. [LETTO nella Help, Manuale 6]

**Creare un batch di test di stress più veloce**: Impostazioni → Little_Helpers → Quanti / Crea/aggiorna. [LETTO nella Help]

---

## 3. Glossario (campi osservati)

- **In-sample / out-of-sample**: finestra su cui si ottimizza / dati lasciati fuori per i test successivi. [LETTO nella Help]
- **Modellazione OHLC a 1 minuto / tick reali / tick generato / prezzi aperti**: come l'MT5 simula le barre. [VISTO a schermo]
- **Algoritmo genetico / completo**: ricerca casuale-evolutiva o combinazione per combinazione. [VISTO a schermo]
- **Fattore di recupero (RF)**: profitto netto diviso per massimo drawdown. [DEDOTTO dal nome e dai valori]
- **Fattore di profitto (PF)**: profitti lordi diviso perdite lorde. [DEDOTTO]
- **Max DD / drawdown massimo**: massima perdita dal picco di equity. [LETTO nella Help]
- **EQ÷DD chiuso**: rapporto tra equity e drawdown calcolato sulle chiusure. [DEDOTTO]
- **Numero magico**: identificatore degli ordini per strategia. [VISTO a schermo]
- **Max risk per strategy**: lotti calcolati per rischiare una % del deposito per strategia, come nell'EA. [LETTO nella Help]
- **HistoricalMaxDD**: max drawdown a 0,01 lotti scritto nel set. [LETTO nella Help]
- **ForceSymbol**: simbolo forzato nel set, utile per un altro broker. [LETTO nella Help]
- **Little_Helpers**: copie aggiuntive del terminale di test per backtest paralleli. [LETTO nella Help]
- **Shape grade A–F**: giudizio sulla forma della curva di crescita. [LETTO nella Help]
- **Live (password investitore)**: accesso in sola lettura al conto. [VISTO a schermo]

---

## 4. Domande aperte

1. Durata del video "UBS APP VIDEO GUIDE V1 0": non letta (il riquadro non è stato avviato).
2. Manuale 2 (Esegue), Manuale 3 (Test di stress) sezioni 3.2–3.7 e 4–5, Manuale 4, Manuale 5 sezioni 5.1–5.3 e 7–9, Manuale 6 sezioni 2–8, Manuale 7 sezioni 2.1–2.4 e 5–8, e le Domande frequenti oltre la sezione 3: non letti per esteso.
3. Testo del pulsante per avviare un'ottimizzazione (in fondo alla Card 3): non visto nella finestra.
4. Significato esatto di alcune sigle del Criterio personalizzato (EP/RF/TR/MTR): non verificato.
5. Vincoli del tipo "MT5 fuori da Program Files" e limiti di agenti locali: da confermare nella Help.
6. Dati del conto già presenti nel terminale (BCM): non annotati di proposito.
7. Il portafoglio già caricato (44 strategie, broker ICMarketsSC) è un dato dell'utente: non analizzato oltre la lettura.

---

## 5. Cosa NON ho potuto vedere o fare

- Non ho avviato alcuna ottimizzazione, backtest, batch, export, salvataggio, né cambiato alcuna impostazione.
- Non ho aperto né toccato MetaTrader 5 e le sue cartelle.
- Non ho compilato campi di accesso. Non ho letto né trascritto password, chiavi di licenza, numeri di conto.
- Screenshot: 8 immagini numerate nella cartella "screenshots" (01 Nuova ottimizzazione, 02 Esegue, 03 Test di stress, 04 Messa a punto, 05 Portfolio, 06 Live, 07 Impostazioni, 08 Aiuto), ridotte al 60%. Non ho aperto il menu a tendina del video né le altre sezioni a schermo intero.
- Il video non è stato avviato. Il contenuto dei manuali citato è stato letto dal DOM della pagina Aiuto, non dai PDF.
- Non ho consultato il video e non ho aperto il manuale in una nuova scheda.
- Non ho installato nulla e non ho aggirato avvisi di Windows.
