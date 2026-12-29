# Castagna Capital: analisi approfondita degli 8 video (29/12/2026)

Fonte: i testi in `YT_CASTAGNA_dati/` (sottotitoli automatici: contengono errori di trascrizione). Letti per intero i video 1-5 e 7; i video 6 (guida 14 modi 2026), 8 (14 modi 2027) e 44z (100.000 euro in 12 mesi) letti solo nei punti che toccano il trading. Fotogrammi non riletti. **Analisi descrittiva: nessun test, nessuna previsione scritta prima.** Questo file corregge e sostituisce la lettura del 28/12.

## 0. Correzioni a quanto scritto il 28/12
- Il "limite di perdita giornaliero 300 EUR e settimanale 600 EUR" NON compare in nessun testo: non e verificabile (veniva forse da un fotogramma). Nei testi c'e solo la regola "max 20% su un titolo", "si vende tutto a fine giornata" e "gabbia dei parametri molto stringenti".
- Ieri avevo letto per intero solo 2 video e sfogliato 2; ora sono letti 6 su 8 per intero e i 2 restanti nei punti utili. Gli ultimi quattro (guadagnare con l'AI, 100.000 euro in 12 mesi) sono contenuto di business/consulenza, **non toccano il trading** salvo una frase: "i bot di trading con l'AI: spazzatura, se qualcuno te li vende e perche non funzionano" (video 3-_3qPDdifA, 08:00).

## 1. Cosa sono i video

| Video | Contenuto | Utile per noi |
|---|---|---|
| 7A9O15nq5Yw (18 min) | Esperimento cripto: 100 euro -> 1.000 in una settimana, segnali da Claude, ordini a mano su Kraken | Si: numeri e regole complete |
| EG4yKGT7DEc (15 min) | v1.0 paper (8 ETF, compra e tieni, 100.000 dollari finti) su Alpaca | Si: architettura e "memoria" |
| 5zJIWf5EzPI (27 min) | v2.0 con 10.000 euro veri, day trading su 16 titoli, 22 operazioni | Si: il caso piu serio |
| sNe7hv5ln-4 (23 min) | Claude/ChatGPT collegati al conto (server MCP del broker), investimento di lungo periodo, 1.029 euro investiti | Parziale: come l'AI fa le domande e cambia idea |
| LwHYIyPx_2Y (17 min) | Guida a Claude per principianti (prompt a 5 righe, Projects, Artifacts, connettori, prezzi) | Poco |
| 3-_3qPDdifA, yt4jPGafmeY, 44zHZkALel0 | Modi di guadagnare con l'AI (agenti, chatbot, consulenza) | No (solo la frase sui bot di trading) |

## 2. I tre sistemi, ricostruiti dai testi

**A. Cripto (7A9)**. Prompt: 100 euro, obiettivo 1.000, 7 giorni, Kraken. Regola di ingresso scritta da Claude: RSI < 32 + "crossover rialzista" + volume +25% rispetto alle ultime 6 candele (3 condizioni insieme); uscita: take profit 8% (15% aggressivo), stop 4%, stop duro 6%; una posizione alla volta, **tutto il capitale in una volta**, **leva x3**; API Kraken senza permesso di prelievo. Telegram con pulsante di conferma; lui esegue tutto "alla lettera".
Risultato: 18 operazioni, 100 -> 116,76 euro in 7 giorni, migliore +8,6% (Ethereum). **Con la leva x3: +16,76; senza leva: +5 euro; comprare e tenere Bitcoin: +1,81.** Due crolli notturni di Solana alle 3:00 (-11,5%). Lavoro stimato 42 ore (circa 0,40 euro l'ora). Incoerenza nel testo: "7 trade di cui 2 vincenti e 1 perdente, win rate 67%" (7 non quadra con 3).

**B. v1.0 (EG4)**. 8 strumenti (S&P 500, tecnologia, small cap, Apple, Microsoft, Nvidia, oro, titoli di stato), obiettivo "battere l'indice", compra e tieni, conto paper da 100.000 dollari su Alpaca, 5 ordini in una settimana: **-0,12% contro +0,76% dell'indice**. Regola che ha agito: "mai oltre il 20% su un titolo" ha respinto un raddoppio su Nvidia. Meccanismo di memoria: prima di spegnersi Claude scrive una nota "al se stesso di domani". Costruzione: file contratto `.md` (obiettivo, vincoli solo paper, strumenti, orari, Telegram), 15-30 minuti, poi prova "avvocato del diavolo" (rompere il sistema in almeno 6 modi: 3 buchi veri trovati).

**C. v2.0 (5zJ)**. 16 titoli (60 profili scaricati), day trading puro (tutto chiuso a fine giornata), broker italiano con server MCP/CLI, esecuzione sulle borse tedesche (EX, Gettex) mentre il segnale e sul prezzo di New York (Yahoo, poi Alpaca/IEX). **Ruoli:** analista (AI: legge notizie al mattino, spiega i gap, cita le fonti, decide "esagerazione o notizia vera"), tecnico (codice: prezzi al minuto, 3 strategie + radar), gestore (AI: si/no con motivo in una frase), risk manager (codice: limiti, spread, quando comprare). Approvazione manuale di ogni ordine da Telegram; proposta scaduta dopo 10 minuti, tasto "riproponi".
**Idea di edge dichiarata:** sull'ultimo triennio, i titoli che aprono con gap sotto -4% recuperano in media circa +0,4% in giornata, quelli sopra +4% restituiscono circa -0,4%; "solo chi legge la notizia sa quale crollo rimbalzera". Fonte: una ricerca fatta fare a Claude, non un test.
**Risultato:** 4 giorni di operativita, 22 operazioni (6 + 4 + 4 + 8), **-89,36 euro** (-0,89% su 10.000). Perdite elencate: Coinbase -32, Micron -32, Nvidia -18,80, AMD -14,88: insieme -97,68, quindi le altre 18 operazioni sono a +8,32 in totale. Posizioni da circa 1.900 euro (19% del capitale). Problemi: dati gratuiti Yahoo inadatti (passato ad Alpaca), 2 segnali persi per "non disturbare", 1 per caduta della connessione del Mac, regole troppo strette i primi due giorni, settimana di mercato difficile. Conclusioni sue: servirebbe approvazione automatica, VPS, almeno due mesi, e resta "scettico sul day trading".

**D. Investimento guidato (sNe)**. L'AI fa prima un questionario (una domanda alla volta, "non propormi niente"), poi propone: 80% azionario globale / 20% obbligazionario; dopo la domanda "e se c'e la bolla dell'AI?" cambia in 50% globale / 20% sviluppati ex USA / 10% USA equiponderato / 5% obbligazioni (nel testo la somma e 85%: il resto non e detto o e un errore di trascrizione), 10 tranche da 1.000 euro. Primo acquisto: un ETF globale lanciato il 18/08/2026, 4,5 miliardi di dollari; lui stesso nota che "ti suggerisce le risposte" e che ha poco storico. Costi dichiarati 0,07% annuo.

## 3. Cosa dicono i dati (verifica dei numeri)

1. **Il risultato del v2.0 non distingue niente.** 22 operazioni, -4,06 euro a operazione in media. Illustrazione con un'ipotesi mia (non misurata): se ogni operazione muove di circa +-1% su 1.900 euro (+-19 euro), l'errore standard sulla somma di 22 e circa 89 euro, cioe esattamente il risultato: indistinguibile da zero. Non e una prova ne a favore ne contro.
2. **Costi e differenze di mercato non misurati.** Segnale a New York, ordine in euro a Francoforte: spread, ritardo e cambio EUR/USD non misurati, una commissione a zero solo sopra 250 euro con abbonamento. Sono le stesse due fonti che a noi hanno mangiato l'edge dell'oro (slippage reale 1,95 dollari/oncia contro 0,5 del tester).
3. **Cripto: il guadagno e la leva, non il segnale.** +16,76 con leva x3, +5 senza, +1,81 tenendo Bitcoin; 18 operazioni; il crollo notturno e stato evitato "per caso" dal sistema.
4. **"Prima e ultima mezz'ora" e "breakout di apertura": decaduti.** Concorda con i NOSTRI test: momentum prime/ultime 30 minuti su Nasdaq/S&P 2010-26 (27/11) = effetto del paper presente nel 2011-14 (PF lordo 1,16/1,23) e sparito dopo; ORB su Nasdaq/S&P/oro e ORB Master DAX: 0 candidati.
5. **"I gap eccessivi rientrano": da noi sugli INDICI non regge.** Gap fade Nasdaq e S&P M1 2010-26, 32 celle: 0 candidate (migliore Nasdaq IS 1,14 / OOS 1,02; il casuale sulla griglia arriva a 1,23). Il suo universo e un altro (singole azioni, gap > 4%, con filtro notizie): **non e stato testato da noi**. Una parte meccanica si puo testare (gap < -4% su singole azioni, senza notizie, con controllo casuale): ho i M1 Dukascopy di Tesla e Apple (2017-26), non di un paniere.
6. **Il "giudizio dell'AI" non e testabile all'indietro.** Un modello che legge le notizie di un giorno passato le conosce gia o ne conosce l'esito: qualsiasi backtest del filtro "notizia vera/falsa" e contaminato. Solo test in avanti (paper) con un numero alto di casi. Lui stesso ammette che "funzionava nel 2021, nel 2024 un quinto".
7. **Instabilita del giudizio.** Nel video D l'AI cambia l'intero portafoglio con una sola domanda ("bolla AI") e gli suggerisce le risposte del questionario: un "gestore" LLM e sensibile alla formulazione. Per questo lui tiene le regole (limiti, spread, 20% per titolo) in CODICE e l'AI solo per il contesto.

## 4. Confronto con il nostro sistema

| Tema | Castagna | Noi |
|---|---|---|
| Validazione | 4-5 giorni, 22 operazioni, nessun controllo | Finestre IS/OOS/hold-out, ingressi casuali, costi e slippage misurati, contatore prove |
| Limiti | Risk manager in CODICE (20% per titolo, spread, chiusura a fine giornata) | EA di flotta: Guardian, FestiviGuard, Shield (codice). **TRADING AI sul VPS: i limiti sono ISTRUZIONI in CLAUDE.md; unica barriera dura = lista `ask` dei permessi, con permessi larghi nel resto** (lettura del 28/12) |
| Approvazione | Telegram, scadenza 10 minuti, tasto "riproponi" | Telegram, conferma entro 15 minuti |
| Memoria | Nota al se stesso di domani | CLAUDE.md (molto lungo), diario |
| Esecuzione | Mac Mini, un solo punto di guasto, poi VPS | VPS |
| Avvocato del diavolo | Prompt di rottura (3 buchi) | Revisori della Sala |
| Dati | Gratis, problemi (Yahoo) | Feed di broker, import controllati (orologio, qualita) |

## 5. Spunti, in ordine di valore e rischio (nessuno e gia fatto)

1. **Codice, non istruzioni, per i limiti del TRADING AI (alto valore, basso costo).** Il suo principio "AI per il giudizio, codice per le regole" e giusto e a noi manca: portare i controlli del `limiti.py` (fail-closed, 12 test gia scritti nel repo GITHUB, `trading_ai/limiti/`) nel progetto `Trading-Ai` come passaggio obbligato prima di ogni strumento d'ordine (gancio sulle chiamate d'ordine), con limiti messi da Claudio. Prima di fare niente decide lui se il sistema resta in sola demo.
2. **Token di Telegram: la frase del video e fuorviante.** Dice "nessuno puo usare questo bot tranne me perche la chiave e salvata li": il token non limita chi scrive al bot; serve l'elenco dei chat id autorizzati (e, per noi, token mai in chiaro come e successo il 28/12).
3. **Briefing mattutino e diario serale automatici** con fonti (per la routine manuale): fattibile dentro il progetto Opzioni/TRADING AI; non e un edge, e organizzazione.
4. **Tasto "riproponi" / scadenza del segnale:** per la routine manuale e per il bot, costo basso.
5. **Test meccanico del gap su singole azioni (opzionale):** criteri e previsioni prima; mia stima di trovare qualcosa < 20% (indici 0/32); costerebbe una riga di scarico di un paniere Dukascopy + un simulatore; solo se Claudio lo vuole.
6. **Lezione di metodo dal video LwH (prompt a 5 righe, "una chat nuova per ogni lavoro, Projects"):** coincide con la nostra regola di risparmio crediti. Il `CLAUDE.md` di GITHUB e enorme e viene iniettato a ogni turno: spostare le note datate in un archivio letto solo su richiesta ridurrebbe il costo di ogni risposta. Lo propongo, non lo faccio senza il suo via.

## 6. Cosa NON prendere
- Il day trading sulle azioni con approvazione manuale (lui stesso e scettico).
- Qualsiasi cifra come "risultato": sono 4-7 giorni, tutti sponsorizzati o con link di affiliazione (broker che "ha contribuito a rendere possibile il video", promozione Kraken, newsletter e community a pagamento).
- Le strategie del v2.0: non sono nei video (tre strategie e "radar" mai descritte); il PDF e i prompt stanno nella descrizione, non nel repo.

## 7. Lacune
Non letti per intero i tre video "guadagnare con l'AI" (non sul trading); fotogrammi non riletti; prompt, PDF e guide della descrizione non disponibili; le tre strategie del v2.0, la soglia della "gabbia" e le regole di ingresso restano sconosciute.
