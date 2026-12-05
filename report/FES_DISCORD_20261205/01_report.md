# Report ForexEASolutions – 30/11/2026 → 05/12/2026

## Copertura
- #ultimate-breakout-system (chat): 144 messaggi
- #ea-update-notifications: 6
- #range-reaper: 130 (dal 04/12, primo messaggio del canale)
- #indicement-and-orb-master: 66
- #bitcoin-eas: 769
- #all-gold-eas: circa 1.230
- #general-trade-talk: 123
- #share-your-performance: 130
- #newbies-corner: 35
- #daytrade-pro 5, #your-ideas-for-my-eas 9, #backtesting-discussion 1, #plug-and-play-eas 1, #ubs-setfiles-chat 1
- Nessun messaggio dal 30/11: #important-announcements (ultimo 29/11), #luna-ai (27/11), #my-manual-ea-interventions (30/10), #links-to-ea-product-page, #product-manuals.
- #memes-and-funny-stuff: 17 messaggi contati, non letti nel testo.

## Le 10 cose più importanti
1. UBS 9.95 (02/12, Wim): fix del bug Max Daily Drawdown per le prop firm. https://discord.com/channels/1463054851205234690/1463173281426309152/1577732046078476481
2. UBS 9.98 (03/12, Wim): parametri "group closing" in sezione separata, tolti dalla sezione prop (erano definiti due volte). Chi usa la sezione prop deve ricontrollare i set. https://discord.com/channels/1463054851205234690/1463173281426309152/1578057267549442051
3. Range Reaper 1.95–1.97: 1.95 fix messaggi weekend + Friday Stop; 1.96 GMT detection; 1.97 broker con USDJPY a 5 cifre.
4. Pending orders: per Wim il messaggio "max pending order" non è un limite del broker, ma l'EA che sostituisce i pending più vecchi. https://discord.com/channels/1463054851205234690/1463074780675833970/1577192599918354514
5. Scalp C è molto sensibile a slippage e broker; molti report di SL consecutivi. ICM peggiore per l'oro secondo più utenti; TMGM lodato.
6. Scalp C standalone: Wim il 30/11 dice "probably in the future", il 01/12 "not this year for sure". Nessuna data ufficiale.
7. App UBS per portafogli non correlati: annunciata il 02/12, non risulta rilasciata. https://discord.com/channels/1463054851205234690/1463074780675833970/1577709004958728345
8. Set UBS aggiornati (30/11, Wim): "added more client sets", file UPDATED SETS UBS_V9.8.zip, 5,73 MB, non aperto. Nome da verificare rispetto alla versione 9.98.
9. Gold Reaper strategia 9: utenti divisi. Un utente l'ha tolta dopo tre mesi di perdite; un altro dice che si attiva solo con trade frequency "extreme". Esperienze individuali.
10. Filtro fake breakout High/Medium/Off: backtest di Hellsking (02/12) favorevole a High; altri usano Off con risultati diversi. Non verificato.

## Versioni
Vedi `02_versioni.csv`. Non trovati 9.9 e 9.91. Nessun annuncio per Indicement, Bitcoin Reaper, setfile editor o Autoloader.

## Set condivisi
Vedi `03_set_condivisi.csv`. I pacchetti di terzi sono backtest o dichiarazioni dell'autore, non verificate.

## Regole prop, ban, broker
- Ban o rifiuti di prop firm: non trovati.
- Randomizzazione, magic number, copy trading: non trovati.
- Lotti: Wim (05/12) sconsiglia il lotto fisso su alcune strategie; è possibile con `adjustlotsizetovariableValues` = false.
- Filtro news: può rimuovere ordini pending (spiegazione data da un utente al 04/12).
- Lotto minimo 0.01: su conti piccoli il rischio effettivo può superare quello previsto (osservazione di utenti).
- Broker: TMGM lodato; Vantage con slippage segnalato; ICM peggiore per l'oro; CFI e AXI con avvisi negativi di utenti non verificati.

## Bug e problemi tecnici
- Pending che si aggiungono e cancellano: suggerito riavvio MT5 e rimozione pending (non confermato da Wim).
- Trailing TP in negativo: spiegato come trailing TP; discusso.
- Licenza non trovata: il supporto automatico indica attivazione conto, URL WebRequest e 10–15 minuti.
- Ordini reaper spariti con filtro NFP: probabile filtro news.

## Testimonianze
Vedi `04_testimonianze.csv`. Sono risultati dichiarati, non prove.

## Domande aperte
- MaxTrades: BR_Aggr_5 con 5 trade aperti invece di 2 (malek, 05/12). Senza risposta.
- Limite di 3.000 messaggi al server TMGM (01/12). Senza risposta.
- Allegati non aperti: UBS_V9.8.zip, pacchetto malek, manuale RR 1.95, PDF, video Leo Executive.

Non è consulenza finanziaria. Le affermazioni degli utenti non sono verificate.

FINE LETTURA
