# Discord ForexEASolutions, estratti della settimana 13-21/12/2026 (letti il 21/12)

Fonte: `DISCORD_SETTIMANA_20261221_1224.zip` = 28 file di testo salvati da Claude in Chrome (uno per canale) + elenco con la copertura dichiarata. Sola lettura, nessun test. Ogni frase sotto e' il contenuto di messaggi di utenti o di Wim, non una verifica nostra.

## Copertura (dal flag di ogni file, NON verificata sul server)
- Completi come dichiarato (fine entro il 20-21/12 o canale vuoto): ea-update-notifications (14-21/12, 12 msg), important-announcements, luna-ai (15-21/12, 101 msg), propfirm-discussion (14-19/12, 29), broker-discussion (13-20/12, 93), vps_discussion, indicement-and-orb-master, daytrade-pro, newbies-corner, manual-trade-discussion, memes, usefull-tools, plug-and-play-eas; vuoti: backtesting-discussion, product-manuals, my-manual-ea-interventions, links-to-ea-product-page, karnek_questions.
- **Parziali o con fine prima del 21/12:** ultimate-breakout-system (solo 13/12, 14 msg + il file 10-21/12 che finisce anch'esso il 13/12: i giorni 14-21/12 NON sono coperti), all-gold-eas (17-18/12), bitcoin-eas (14-15/12), automated-support (13-16/12), share-your-performance (17-18/12), general-trade-talk (18-19/12), range-reaper (solo 20-21/12, perde 13-19/12). Il flag COMPLETA controlla solo l'inizio: per questi canali non si sa se ci siano messaggi piu recenti.

## Versioni e novita (ea-update-notifications, Wim)
- **UBS 10.0 (14/12), 10.3 (16/12, scritto cosi), 10.05 (21/12):** infopanel con curva di performance e crescita, **10.05 corregge un bug della randomizzazione ("importante se usate randomizzazioni")**. Noi abbiamo il motore 9.99 e Randomization=0 nei nostri set: il bug non ci tocca; la 9.99 resta paritaria con la 9.5 (R42), le versioni 10.x non sono provate da noi.
- 17/12: tutti gli EA usano come BACKUP le date notizie fisse (NFP, tassi, CPI) aggiornate al 2027.
- Range Reaper 2.0-2.4 (2.3: gestione degli stop rifiutati perche troppo vicini al prezzo, nuovo gruppo "Rejected stop orders"; 2.4: bug randomizzazione). Manuale aggiornato `Range_Reaper_MT5_Manual.zip` (20/12, non letto).
- Promo commerciali (EasyAlgos con conti IC Precision, Gold Reaper al 50% su MQL5): non rilevanti.

## Max Daily Drawdown di UBS (Wim, 11-13/12)
Sempre in PERCENTUALE, dal massimo al minimo dell'equity della giornata, sempre equity completa dell'account; la chiusura per equity minima/massima e il blocco giornaliero chiudono SOLO i trade del proprio portafoglio sul grafico (non l'account intero); con due grafici/istanze l'equity totale non cambia chiudendo uno e il secondo scatta lo stesso. **Per noi: la protezione integrata di UBS non sostituisce il Guardian a livello di conto.**

## Prop firm (propfirm-discussion, automated-support, general-trade-talk)
- Digital_Wim (supporto, 14/12): nessun modo garantito per evitare il ban; i parametri "Propfirm unique trades" (Randomization, AdjustEntry) non garantiscono nulla; chiedere alla prop se EA e impostazioni sono ammessi. (Coerente con Wim 30/11 e 08/12.)
- Utenti (non verificabili): Josh Baker, Ash, Mr.B, Eugen, kinerG dicono che Gold Reaper e gli EA 'confezionati' vengono rifiutati/bannati (copy trading), "UBS con set propri" e' la raccomandazione; Eugen 19/12: un utente col Gold Bundle FTMO e stato bannato, "la randomizzazione non ha aiutato", risposta "yes" alla domanda se l'account e stato bannato. Ben/Josh: conti prop e DD 9-10% con slippage e spread in volatilita; "alcune 2 step hanno consistency (trade piu grande <= 50%)" poi corretto da Ash: 1 step si, 2 step no; payout rifiutati per rischio > 1% a un manuale (MT, di seconda mano).
- **Josh Baker (Australia, 14/12): "FTMO inserisce artificialmente 250 ms di ritardo sui conti sim"** = affermazione di UN utente, non verificata: collega con R82/R83 (DowCla perde lo stop stretto con ritardo >= 250 ms, soglia fra 100 e 250) ma solo come ipotesi; il ritardo reale del nostro VPS non e misurato.

## Slippage di dicembre (broker-discussion)
Molti utenti riportano slippage anomalo in dicembre su Vantage, ICT/IC, Ultima (somme da >2.000 sterline a >10.000 su 3 conti; reclami ai broker; Vantage "chiude a UE/UK il mese prossimo" secondo un account manager); Ahmed Ibrahim: tutto dai gold scalper UBS, gli altri asset no; Mavrik: 0,84 USD/oz di slippage medio sull'oro "non e male". Coerente con la nostra misura sulla challenge (oro ingresso 2,5 USD/oz, 03-18/12) e con il PF sensibile allo slippage dei set a guadagno medio basso.

## Altro
- Wim 18/12: tiene tutto acceso a Natale (14 VPS, 40+ conti); AC 13/12: Wim "di solito" spegne. I nostri set chiudono comunque 24/12 e 31/12 con FestiviGuard.
- GBoss/Gurman (13/12): idea di raggruppare i set in cluster (US500/USTEC/US30 al 9:30 = un solo trade tre volte; EURUSD/GBPUSD/AUDUSD su un movimento del dollaro) = stessa lettura delle nostre correlazioni; nessun dato.
- Malek (13/12): per TMGM serve il VPS a New York; set XTIUSD strat05 con MaxSpread negativo (scritto dall'autore originale).
- Strumenti di terzi (Dairy Desk 6.31 con scheda slippage per broker, Strategy Ledger Pro, Cowntdown con guardia pendenti prima del weekend, un editor che spiega i parametri S/R): non testati.
- VPS: ForexVPS lento con molte istanze MT5; consigli: barre massime 1.000, pannelli nascosti, notizie e eventi disattivati (come nella guida di Wim).
- Nessun set nuovo con allegato .set nei canali letti (solo il manuale Range Reaper).

## Cosa non e stato fatto
Canali con file parziali da rileggere (7), nessun messaggio dei canali privati/ruoli, allegati non aperti, nessun test lanciato.
