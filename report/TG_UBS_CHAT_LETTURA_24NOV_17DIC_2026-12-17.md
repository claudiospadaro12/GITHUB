# Chat Telegram "Ultimate Breakout System Chat": nuovo export, messaggi 24/11 - 17/12/2026 (letto 17/12/2026)

Fonte: 18 pagine `messages*.html` (16/05/2025 - 17/12/2026, 17.039 messaggi; 586 dal 23/11). Solo le pagine: lo zip `Nuovo_Archivio_WinRAR_ZIP.zip` contiene solo css/js/immagini dell'export, NESSUN allegato (cartella `files/` assente). Quindi si vedono i nomi dei file ma non i set.

## Allegati non-immagine dal 24/11 (nomi)
- Gia noti: UBS Library pack 2026-11-30 (due volte), UBS Optimizer Setup 30/11, 02/12, 04/12, 05/12, 15/12, 16/12, UBS_Manual_V9_8.pdf, Portfolio report.html, setfile editor 7.9 / 8.0, Ba Sa "New srategies - Nov 2026 - v2.zip", Gurmanpreet .md.
- Nuovi, ma poco utili per la flotta: `ClenFX Evenbetter.zip` (24/11, 130 KB, strategia combinata su Bitcoin con DD obiettivo 30%; l'autore ammette un momento di perdita totale per uno spread BTC anomalo), `BaSa_ETH_Risk per Strategy.zip` (17/12, set ETH di Ba Sa convertiti nel nuovo formato da Sebastian Deyter), `ubs_autopsy3.23.py` (Malek, script di analisi). Cripto: escluse su FTMO/Upcomers per lo swap ~30% annuo.

## Messaggi di Wim (83 dal 23/11) - cosa conta
- 02/12 Portfolio Generator nell'App (portafogli "bilanciati e pronti per il tuo broker"); 14/12: si imposta il "max total drawdown" del portafoglio con il metodo "max risk per strategy" e l'App aggiusta il valore per ogni strategia (esempio: 14,9% per strategia = 18% di DD totale).
- 01/12: "UBS non fa davvero grid trading, il DD a saldo basta". 12/12: una ri-ottimizzazione che cambia tanto = il set originale non era robusto (conferma la nostra lettura di R4).
- Concorso mensile: servono strategie PROPRIE, set, e login investitore di un conto demo/live.
- Nessun messaggio su ban, prop firm o regole EA.

## Altri messaggi utili
- Prop (solo aneddoti, non regole): Alex 11/12 sconsiglia le challenge (esecuzione peggiore, tempi, regole), Ash 11/12 "oltre 19k$ di payout da prop con UBS", Rm 01/12 payout incassati ma conto perso per il DD di ottobre, Till 30/11 "payout rifiutati" (prop non nominata), Mistermember 12/12 "puoi usare gli EA finche non puoi". Il testo di MC su FTMO/EA (28-29/11) non e nel periodo letto.
- Slippage: 03-05/12 su Vantage con Gold Scalp C (circa 5 EUR a ingresso, salto di 15$ in 2 secondi): Till lo attribuisce al successo del set su un solo broker. Conferma esterna che i breakout soffrono lo slippage in prop/live.
- Wisam 30/11: i mercati azionari USA stanno per estendere gli orari di negoziazione (DJ30, NAS100...): i set UBS sono ottimizzati sugli orari convenzionali; nessun backtest possibile, valutare se restringere le finestre orarie (la nostra flotta indici non e stata rimisurata).
- Piotr 07/12: con UBS 9.99 Daytrade Pro EURUSD apre circa il doppio delle operazioni che con la 9.93 (ordini pendenti ripetuti sullo stesso livello dopo un fill). Non riguarda i nostri set (R42: YenZoe, Emily, DowCla identici su 9.5 e 9.99); Daytrade Pro resta fuori dalla flotta.
- Argento: set condivisi da Bruh hurB (IS 2025, OOS 2026 stabile) e Till (IS 2023-24); lotto ATR condiviso, ordini raggruppati fra portafogli. Nel nostro R69 i set di Till non passano; i set di Bruh hurB non sono nell'export (solo immagini).
- Piotr 01/12: i backtest sui Little_Helpers scrivono report tedeschi anche se il terminale e inglese (nota per l'App: report non nella lingua attesa).

## Conclusione
Nessun set nuovo da testare: gli allegati reali non ci sono e quelli nominati sono cripto o gia noti. Per leggere i set di Bruh hurB / Ba Sa ETH servirebbe l'export CON la cartella `files/`.

## Aggiornamento: cartella `files` ricevuta (zip `TG_FILES_NUOVI_20261217_1716`)
- **Elenco completo dei file non-immagine della chat: 627 file (405 .set, 105 archivi). Tutti i 405 nomi .set sono GIA nel nostro inventario** (0 nomi sconosciuti): la chat e coperta, nessun set perso.
- `ClenFX Evenbetter.zip` (24/11): portafoglio "combinato" di 20 set in due versioni (Ultima/Vantage, stessi set, solo nomi/cartelle diversi) con rischio per strategia 2,0, DD obiettivo 30% dichiarato dall'autore: Bitcoin x3, DaytradePro EURUSD, EURUSD_D1_F356, EURUSD_i, gbpusd_H1, GER40_S5, nas100_H1_G, US100_1/4, US30 b/c, USDJPY A341, usdjpy_H1_SL30, XAUUSD H2A10, strategy7_H1, scalp C, XTIUSD XTO06/XT207. Tutti noti per nome. Gia misurati da noi: F356/A341 (R73/R74), US100_1/4, US30 b/c, nas100_H1_G, gbpusd_H1 (R22, tick 1,03), Daytrade Pro. **Mai misurati: EURUSD_i, GER40_S5, usdjpy_H1_SL30, XTO06/XT207 (petrolio, 25 mesi di storico su BCM)**; ulteriori piste non-oro scorrelate di bassa priorita.
- `BaSa_ETH_Risk per Strategy.zip`: 3 set ETHUSD H1 di Ba Sa (a3, b, c2), test Vantage ogni tick 2021-01..2026-12-15 con report .htm e png; cripto = swap ~30% annuo su FTMO/Upcomers, non per la flotta.
- `New srategies - Nov 2026 - v2.zip` e` il pacchetto Ba Sa gia letto (R47/R48).
- `ubs_autopsy3.23.py` (Malek, anche 3.22, 3.4, 3.6): strumento locale in sola libreria standard che, dal log del Strategy Tester, attribuisce ogni operazione al suo set e produce un report HTML di "autopsia del drawdown". Non eseguito (script di terzi).
