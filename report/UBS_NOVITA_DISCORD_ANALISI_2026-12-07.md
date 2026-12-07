# Discord ForexEASolutions 30/11 - 07/12/2026: cosa c'e' di nuovo per noi (letto 07/12)

Fonte: archivio `ForexEASolutions_2026-11-30_2026-12-07.zip` (Claude in Chrome, sola lettura, 28 canali, 4.609 messaggi, 359 allegati NON scaricati; i link CDN scadono in ~24 h). Letti per intero: aggiornamenti, UBS, Daytrade Pro, idee, prop, strumenti, Indicement/ORB, broker, supporto automatico (parte); per i canali grossi (all-gold-eas, range-reaper, bitcoin-eas, share-your-performance) letti solo i messaggi di Wim e le parole chiave: **non e' una lettura integrale**. Le immagini (risultati, screenshot) non sono lette.

## Versioni
- **UBS 9.95 (02/12): "IMPORTANT UPDATE IF YOU USE PROP FIRMS", corretto il bug del Max Daily Drawdown.** UBS 9.98 (03/12): parametri di "group closing" in una sezione a parte (prima erano doppi nella sezione prop). **UBS 9.99 (06/12): corretto il caricamento del GMT nel weekend.** Noi: motore 9.5, 9.93 identica al centesimo (R8). Nessun aggiornamento senza prova affiancata come R8; i nostri set (V9.0) non usano le sezioni prop/group.
- **Range Reaper (ex ORB Master) 1.95-1.98:** 1.95 aggiunge **Friday Stop (chiude tutte le posizioni e gli ordini prima del weekend)** e corregge i messaggi ripetuti a mercato chiuso; 1.96 GMT; 1.97 broker con USDJPY a 5 cifre; 1.98 GMT nel weekend. Un utente chiede il Friday Stop per simbolo (BTC fuori): non risposto.
- Bitcoin Scalp Pro 2.5 (02/12): broker senza decimali su BTCUSD. (BTC resta fuori su FTMO per lo swap.)

## Set e pacchetti
- `UPDATED_SETS_UBS_V9.8.zip` (30/11): gia letto il 05/12 (14 set nuovi).
- `AllSetsAndManuals.zip` (30/11): manuale Range Reaper 1.95 aggiornato. `XAUUSD_M5_Range_C28t6.set` (01/12): set oro di Wim per **Range Reaper (non UBS)**: serve l'EA, che non e' nostro.
- **`2026-12-05-TMGM_HalfPercent.zip` (malek, 05/12): 38 set scelti su 293 provati su TMGM, 0,5% per operazione, 22 di oro, 3 petrolio (XTIUSD, set di un utente 'youknowho'); backtest TMGM 2026 da 2.000 a 33.514 USD, DD massimo 5,35%, 'consigliati 4.000 USD'; il PDF spiega la scelta e i test 2020-2025 TMGM e Dukascopy.** Dichiarazioni dell'autore, non verificate da noi. Nuova classe di mercato per noi: **petrolio** (3 set; i file hanno sabato/domenica 00:00-00:00, che da' un avviso innocuo: cambiare in 00:00-00:01).
- Xencoo (05/12) segnala **magic number in conflitto fra i set UBS e gli EA nativi di Wim** (Goldbot One set UBS base 3000 contro 2000 nativo; Gold Phantom 4000 contro 75000; magic 2006 usato da Gold Reaper 6 nel portafoglio 44 e da Goldbot One). Per noi: i nostri magic sono 972xxx-985xxx, nessuna sovrapposizione con quelle basi.
- Strumenti di terzi: `UBS-Strategy-Lab-Share.zip` (Josh Baker, plugin AI per l'Optimization App + test in blocco, GitHub alphapapi-ctrl/MT5BulkBackTester); `Fridaypendingcleaner_20.ex5` (BK: chiude le posizioni prima della chiusura del venerdi di ogni simbolo, BTC a 22:50); Setfile Editor 7.9 online con 'Setfile Library' (tutti i set pubblici). Binari e plugin di terzi: non usati senza lettura.

## Messaggi di Wim che contano
- **02/12: 'nuovo aggiornamento UBS: l'App crea portafogli NON correlati per te, migliaia di portafogli, vuoi un setup unico per la tua prop? ora ce l'hai'.** (App in arrivo; l'Optimizer App sta nel gruppo Telegram.)
- Gold Scalp set C: set di scalper dentro UBS ('Scalp_H1_C' nella cartella breakout support/resistance), molto sensibile a broker e slippage (Vantage, TMGM, Tickmill citati bene; IC Markets e Darwinex male; Scalp A/B 'non funzionano come C senza modifiche' secondo Ash). **Versione standalone: 'non quest'anno'.** Un cliente IC Markets ha avuto un rimborso per slippage di 7 USD su un sell stop d'oro (25/11).
- Wim non gestisce lo slippage: 'lo accetto e uso piu broker e conti'. **Ferma di solito dal 20/12 al 06/01.**
- Gold Reaper: 'Max Allowed Total Drawdown' regola i lotti, NON e' uno stop rigido; per iFunds (nessun giornaliero, 10% totale) consiglia di far girare Gold Reaper e il secondo EA con 'max 5% di DD totale'. Il suo DD giornaliero e' 'dal massimo equity del giorno al minimo equity del giorno'.
- UBS: 'high/low SL' esiste nell'EA (manuale). Gold Reaper 5: il TP trascinato in negativo e' il trailing TP, comportamento voluto. 'MaxTrades' non limita sempre le posizioni aperte (malek: 5 aperte con MaxTrades=2, 12 volte nel 2026). Licenza UBS: il pulsante Remove restituisce lo slot (risposta di un utente, non di Wim).

## Prop (sono voci di utenti, NON fonti ufficiali)
- 'FTMO puo rifiutare il payout e bannare per un EA comune' (JB); consigli: costruirsi i propri set con UBS o mescolare piu EA per rendere unico il profilo (Ash, AndyEatSnake). **Concept Trading: 'legit, EA ammessi, payout ok, ma prezzi circa x3' (Trevize 06/12).** iFunds: un utente conferma 'nessun limite giornaliero' (coerente con l'Help). Bullwaves Prime = nuova prop (1 e 2 step, 5K-400K). Tiger Funded: piu utenti denunciano payout negati.

## Mercato
- **Indici: 'ogni strategia sta morendo lentamente' (Rainy-, 18+ strategie sospese nel 2026 incluso ORB), US30/US500/USTEC nessun risultato negli ultimi 12 mesi con Indicement (Josey Wales), movimenti giornalieri fatti in un'ora, anche l'oro 'troppi ritorni'.** Coerente con il nostro R30 (1 solo set indici su 8) e va ricordato per NasLory e DowCla: un solo regime recente.
- Luna: 'la piu redditizia fra quelle per diversificare' (Rainy-); il nostro test Luna +-1h non e' mai partito.

## Cosa NON c'e'
Nessuna nuova regola ufficiale delle prop, nessun set nuovo di Wim per indici o forex (a parte il Range Reaper oro), nessun annuncio di sicurezza. Allegati e immagini non letti.

## Proposte (decide Claudio)
1. Scaricare `2026-12-05-TMGM_HalfPercent.zip` e guardare petrolio e i 38 set (inventario, quali sono nuovi, simbolo petrolio su BCM/FTMO).
2. Se vuoi usare UBS 9.99 / l'App con i portafogli non correlati: prova affiancata come R8, non sostituzione.
3. Nessuna azione sui nostri EA.
