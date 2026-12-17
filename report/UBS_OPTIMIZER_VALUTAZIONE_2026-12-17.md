# UBS Optimizer 2.5: valutazione dalla guida osservativa di Claude Desktop (17/12/2026)

Fonte: `UBS_OPTIMIZER_GUIDA_OSSERVATIVA_2026-12-17.md` (copia della guida di Claude Desktop; app aperta in sola osservazione, nessun pulsante operativo premuto, screenshot nello zip di Claudio, non nel repo). Etichette della guida: VISTO / LETTO nella Help / DEDOTTO.

## Cosa risulta (fatti)
- **L'app e' installata e gira** (v2.5, build 17/12/2026 07:34, indirizzo locale 127.0.0.1:8765, licenza valida fino al 17/03/2027, legata a un PC, stato 'non configurato'). Corregge la nota del 14/12 'noi non usiamo l'app' (era bloccata da Smart App Control il 07/12).
- **Portfolio:** correlazione su P/L GIORNALIERO CHIUSO (selettori settimanale/mensile), soglia cluster >= 0,7, 'meno correlato dei N selezionati', bilanciamento 'correlation-weighted', 'Find the smoothest portfolio' (obiettivo rendimento/DD, Sharpe, Sortino, RF, rettilineita), tetto 'portfolio max DD <= X% del deposito', 'Build a portfolio for me'. Lotti = 0,01 x deposito x rischio% / max DD a 0,01 lotti (come 'Max Risk Per Strategy' dell'EA). 'Salva configurazione' scrive un set per strategia con `Risk=123`, `MaxRiskPerStrategy_Value`, `HistoricalMaxDD` (o `Risk=0` + `StartLots` per le taglie personalizzate). 'Salva per un altro broker' = nomi simbolo e lotti minimi del broker di destinazione (avverte sugli orari server).
- **Test di stress:** B tick contro 1 minuto, C perturbazione di un passo su ogni input, D altri simboli (informativo), E costi piu alti (non letto), curva/duplicati/correlazione; Little_Helpers = copie del terminale di test per backtest in parallelo (uno per core); 'Messa a punto' (finetune con tre guardie); 'grado di forma A-F'.
- **Live:** confronto operazione per operazione fra conto reale (cronologia letta col terminale di test e la password INVESTITORE, in locale) e backtest.
- **Impostazioni:** agenti di test predefiniti = 'MQL5 Cloud Network (paid, fastest)'; terminale di test NON usato per trading; opzione 'Assistente IA (MCP)' OFF (se attiva un assistente sul PC legge esecuzioni, report, portafogli e risultati dei conti reali, e puo avviare operazioni; i dati vanno al fornitore dell'assistente).
- Esempio caricato nell'app: '44-strategy portfolio' (ICMarketsSC) utile netto 372.541 su 10.000 (3.725%), DD 31,7%, PF 1,73, 24.644 operazioni, correlazione media 0,04, rischio 10% per strategia: e il portafoglio d'esempio di Wim, in campione; NON e un'aspettativa.

## Lettura mia (da verificare, [DEDOTTO])
1. **Wim ha ragione sul punto tecnico:** l'app costruisce portafogli bilanciati e poco correlati partendo dalle strategie scelte. Non crea strategie nuove e non rende unici i trade del singolo set (varianti +-20%, strutturali e retest: 65-99% di ingressi in comune, R39/R40/R41); l'unicita e solo a livello di combinazione di set. E' quello che gia facciamo con EA nostri + miscele diverse fra conti.
2. **Correlazione giornaliera = ingannevole per set con pochi trade:** su 22 anni con 10-50 operazioni l'anno quasi tutti i giorni valgono 0 per entrambe le serie, quindi la correlazione giornaliera tende a 0 anche fra strategie che vincono e perdono negli stessi mesi (le nostre gambe oro: 0,4-0,6 mensile). Usare MENSILE (o settimanale), sempre su P/L chiuso (il flottante non c'e).
3. **Il giorno peggiore e il limite del 5% giornaliero non sono nel pannello** (si vede il max DD del portafoglio): i nostri cancelli (peggior giorno, Guardian 4,7%, chiusura del venerdi, festivi) restano da misurare con le nostre serie.
4. **Sizing 'Max Risk Per Strategy' (Risk=123) non e quello provato da noi:** i nostri set sono a lotto fisso (Risk=0, StartLots) e il lotto reale scala col prezzo per diversi motori. Un set uscito dall'app NON e il set provato: regola 'set consegnato = set provato' -> va rimisurato nel nostro tester prima di qualsiasi uso.
5. **Velocita:** Little_Helpers (backtest in parallelo) risolverebbe il nostro collo di bottiglia (un tester alla volta sul terminale principale); ma i simboli personalizzati (`US30F_T`, `NASUSD_T`, `TSLAD_T`, ecc., 7 GB) vivono nel principale e andrebbero duplicati.

## Cautele
- **Cambiare gli agenti predefiniti da 'MQL5 Cloud Network (a pagamento)' a 'Solo agenti locali'** prima di qualsiasi ottimizzazione: il cloud costa e manda set e dati fuori dal PC.
- Terminale di test: NON il principale BCM finche girano le righe R (un tester alla volta, il terminale va chiuso); candidato `C:\MT5_BCM_Opt` (portatile, usato per l'ottimizzazione 1, libero da dicembre) [da confermare che abbia un conto e l'EA installato]. Tester2 ha dato 'account is not specified' (30/11).
- Live con password investitore: resta in locale (mai in chat); regola FTMO su accessi da piu dispositivi/IP non verificata.
- MCP: lasciare OFF (invia dati al fornitore dell'assistente).
- Licenza scade il 17/03/2027 e vale per quel PC.
- Il video, i manuali 2-7 per esteso, i sorgenti dei test C/E non sono stati letti: le procedure della guida sono ricostruite dalle etichette.
- Nessun consiglio su taglie.

## Cosa si potrebbe fare (decide Claudio)
- **Pilota P1, portafoglio (zero tester, zero rischio):** importare nell'app i report .htm gia pronti dei nostri set (YenZoe R27, DowCla R29, NasLory R33, Emily R25, Stefy/ClauOro R37, JackTsla R68...) e confrontare la matrice di correlazione (giornaliera/settimanale/mensile) e il portafoglio 'meno correlato' con i miei numeri in Python (`CORR_*`); poi guardare i pesi che propone e farli girare nel mio simulatore challenge. Serve: la guida dice che accetta i report MT5; i nostri sono UTF-16 .htm del tester.
- **Pilota P2, riproduzione:** un set noto (YenZoe MEDIO su USDJPY, riferimento R27 W1 1,83/124 op) fatto girare dall'app e confrontato col nostro tester (come R8 per la 9.93): se coincide, l'app puo fare da secondo tester in parallelo.
- **Non adottare** per ora: sizing Risk=123 per la flotta, 'Salva configurazione' per set vivi, Live, MCP.
