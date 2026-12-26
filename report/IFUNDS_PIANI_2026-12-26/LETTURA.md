# iFunds: lettura del sito (26/12/2026)

Lettura in sola lettura, senza login, senza form, senza acquisti. Ogni dato ha URL e citazione breve. NON TROVATO dove mancava l'informazione.

**Nota di copertura:** questa e una lettura PARZIALE. Non ho ancora letto: About Us, Support, Leaderboard, Affiliates, Privacy, Risk Disclosure, Trustpilot, pagina Scaling, Trading, Platform/MT5, gli articoli help diversi dalle FAQ di trading, la tabella FX Minors dei simboli, e la combinazione completa piano x drawdown (vedi sezione 1).

---

## 1. Piani

Fonte: https://ifunds.io/instant-funding (Pricing). Il sito mostra un selettore di livello (Beginner, Advanced, Guru) e uno slider per il drawdown. I valori sotto sono quelli letti nella pagina; non ho testato ogni combinazione.

- Pro 25k: quota di partecipazione $1,600. Citazione: "Pro 25k ... $1,600". Profit split 50% e max drawdown 10% nello stato di default.
- Expert 50k: quota $3,000. Citazione: "Expert 50k ... $3,000".
- Master 85k: quota $5,000. Citazione: "Master 85k ... $5,000".
- Titolo pagina: "Instant Funding up to $500k". Citazione: "Instant Funding up to $500k".
- Livello Guru (tab): valori visibili $8,500, $15,000, $30,000. Non confermo a quali taglie corrispondano: NON TROVATO nella pagina.
- Livello Beginner (tab): valori visibili $250, $400, $700 e $500 (ricorrenti). Non confermo a quale taglia corrispondano: NON TROVATO.
- Sconti/promo sul prezzo: NON TROVATO sulla pagina Pricing. La pagina Promotions parla di "exclusive bonuses and discounts" senza numeri: https://ifunds.io/promotions.
- Pulsanti "Start now" puntano a /register?planId=7, 12, 13. Non ho cliccato.

Nota: la tabella ha colonne Account Type, Profit Split, Maximum Overall Loss, Evaluation, Maximum Daily Loss, Drawdown Type, Time Limit, Minimum trading days, Trading Leverage, Participation Fee. L'associazione dei valori alle colonne e mia deduzione dalla sequenza di testo.

## 2. Drawdown e split

Fonte: https://help.ifunds.io/article/instant-funding-faqs (ultimo aggiornamento indicato: "2 anni fa").
- Citazione: "Maximum Drawdown 10% -> Profit Split 50%; 8% -> 60%; 7% -> 70%; 6% -> 80%".
- Il drawdown si sceglie in fase di registrazione: "can be selected by the trader during registration. It ranges from 6% to 10%" e "without any extra fees" (FAQ). Quindi il prezzo non cambia con il livello (secondo la FAQ).
- Il drawdown e STATICO, calcolato sul saldo iniziale: "calculated as a percentage of the initial balance of the account" (FAQ).
- Esempio della FAQ: conto $10,000, max DD 10%, perdita massima $1,000, Disqualification Equity Level $9,000.
- Possibilita di cambiare il livello dopo l'acquisto: NON TROVATO.

**CONTRADDIZIONE:** la T&C (https://ifunds.io/terms-and-conditions, clausola 6.2) dice "the predefined Split percentage (50%)". Le FAQ dicono 50-80% a seconda del drawdown. Vedi sezione CONTRADDIZIONI.

## 3. Calcolo del drawdown

- Statico sul saldo iniziale: FAQ (sopra).
- Clausola 5.3 T&C (testo completo): "While trading on an 'Instant account' during any Calendar Day, the Customer's account equity shall not decrease more than the account maximum drawdown limit, present in the table below for demonstration purposes, from the initial balance of the account. Breaking the rule will lead to the account closure."
- Esempio della 5.3 T&C: "if the maximum account balance of the day is $12,300, the account equity cannot be lower or equal to $9,000 (when trading on a 10% account model)". Questo esempio e un drawdown che si sposta con il saldo massimo del giorno, non statico: CONTRADDIZIONE con la FAQ.
- Clausola 5.3.1: "Neither the equity nor the account balance may ever fall below the account's maximum total drawdown."
- Definizione 15.1.2: "'Calendar day' means every full 24-hour calendar day ... of the current time in the United Kingdom UTC+0."
- Tabella 5.3 (drawdown in $ per taglia, 10%): 5,000 -> 500; 10,000 -> 1,000; 25,000 -> 2,500; 50,000 -> 5,000; 85,000 -> "8,0500" (refuso, presumibilmente 8,500); 150,000 -> 15,000.
- Equity flottante incluso: 15.1.14 "Profit ... including unrealized profit or loss" (il profit e calcolato con equity). Il drawdown e sull'equity: 5.3 "account equity".
- Ricalcolo dopo prelievi, bonus, cashback: NON TROVATO.
- Disqualification Equity Level: FAQ (vedi sopra).

## 4. Payout

Fonte: https://ifunds.io/payouts
- "Get your profit share processed in 24 hours or we will pay you 10% extra, up to $1000!"
- "Withdraw any amount starting from $50. No hidden restrictions or conditions apply."
- "Your payouts are guaranteed to be processed within 24 hours during business days."
- "There's no limit to how often you can request."
- Metodi: "We support multiple withdrawal methods." Dettaglio: NON TROVATO (la pagina dice i nomi nel feed: USDT TRC20, USDC ERC20, USDT ERC20, Rise, ecc.).
- Ritardi del processo di invoice: T&C 6.5.1(c): "Invoices will be issued automatically no later than 7 Calendar days from the date on which iFunds receives the withdrawal request ... The invoices will be due in 14 days." CONTRADDIZIONE con "24 hours".
- Split applicato ai payout: 50% fisso (T&C 6.2) oppure 50-80% (FAQ). Vedi sezione 2.
- Fattura: T&C 6.5 e 6.5.1, auto-fattura (self-billing) con dati del cliente.
- Commissioni: "All fees and costs of effecting the payment charged to the Customer ... are borne by the Customer." (T&C 6.6).
- KYC: T&C intro: "complete the KYC verification process before receiving any Rewards".
- Minimo: $50 (pagina payouts). Massimo per richiesta o per mese: NON TROVATO.
- Regola del miglior giorno / consistenza: FAQ "Is there a consistency rule? No, iFunds funded accounts are not subject to consistency rules." Miglior giorno: NON TROVATO.
- Profitto minimo per giorni: FAQ "doesn't impose any minimum or maximum trading days limit".
- Reset del drawdown dopo prelievo: NON TROVATO.
- Il feed "Payout Live Feed" dichiara: "This is a list of randomly selected payout confirmations." (dato di marketing, non verificabile).

## 5. Scaling

NON LETTO. Il sito cita uno "Scaling Plan" nella T&C (15.1.16: "an exclusive trading option available to traders upon fulfilment of terms and conditions for Scaling Plan"), ma le condizioni non sono nel testo che ho letto. Pagina help "Ridimensionamento" (1 articolo, ultimo aggiornamento "2 anni fa"): non aperta.

## 6. Regole di trading

Fonti principali: FAQ (https://help.ifunds.io/article/instant-funding-faqs) e T&C (https://ifunds.io/terms-and-conditions).

- Daily loss: "iFunds funded accounts are not subject to a daily loss/drawdown limit." (FAQ).
- Max overall loss: vedi sezione 3.
- EA propri e di terzi: FAQ "Yes, you can use your own AutoTrading Expert Advisor or any third-party EA ... as long as it doesn't use any manipulation technique such as latency arbitrage HFT". CONTROPUNTO: T&C 5.10 vieta "any software, artificial intelligence, ultra-high speed, or mass data entry which might manipulate, abuse, or give you an unfair advantage".
- Copy trading: FAQ "Yes, you can copy trades ... using any trade copier without restrictions as long as the trading activity doesn't involve any manipulative techniques".
- VPS: NON TROVATO.
- IP multipli: FAQ "Yes, you can trade from any number of IP addresses without limitation."
- Hedging: NON TROVATO come regola esplicita. T&C 5.8 vieta "TRADES ... THE PURPOSE OF WHICH IS TO MANIPULATE TRADING, FOR EXAMPLE BY SIMULTANEOUSLY ENTERING INTO OPPOSITE POSITIONS".
- News trading / gap trading: T&C 5.11 vieta il gap trading: "PERFORM GAP TRADING BY OPENING TRADE(S): WHEN MAJOR GLOBAL NEWS ... ARE SCHEDULED; AND (II) 2 HOURS OR LESS BEFORE A RELEVANT FINANCIAL MARKET IS CLOSED FOR 2 HOURS OR LONGER".
- Weekend/overnight: NON TROVATO come regola esplicita.
- Tick scalping / durata minima: NON TROVATO.
- Numero massimo di operazioni al giorno, lotto massimo per simbolo, posizioni massime: NON TROVATO. FAQ "What is the maximum risk per lot? There is no maximum risk per trade rules".
- Leva (FAQ): FX Majors 1:100; FX Crosses 1:100; FX Exotics 1:25; Gold 1:200; Silver 1:100; Spot Indices 1:100; Futures Indices 1:100; Energies 1:100; Cryptocurrencies 1:10.
- Margine: vedi SIMBOLI.csv.
- Slippage/latenza: NON TROVATO.
- Forbidden practices (T&C 5.6-5.16): prezzi in errore, feed dati esterno o lento (5.7), posizioni opposte per manipolare (5.8), software/AI/ultra-alta velocita (5.10), gap trading (5.11), account sharing (5.12-5.14), grandi posizioni anomale rispetto ai trade precedenti (5.16). Il sito si riserva la decisione: "The iFunds reserves the right to determine, at its own discretion, whether certain trades ... are Forbidden Trading Practices" (5.17).
- Violazioni tollerate: T&C 11.5.2 "a repeated breach of any provision of the Agreement (i.e. more than three times) shall be considered a gross breach". La violazione della 5.3 (drawdown) e considerata grave anche se una sola: "The following (even if only one-off) violations shall also be considered gross violations: ... if the Customer engages in any of the Forbidden Trading Practices described in Clause 5.3".
- Account sharing: T&C 5.12-5.14 vieta che terzi operino sul conto.

## 7. Simboli

Fonte: https://ifunds.io/symbols. Commissioni: "commission-free and swap-free trading" (pagina). Margini e contract size in SIMBOLI.csv.
- Lotto minimo/massimo: NON TROVATO.
- Orari di sessione: NON TROVATO.
- Spread tipici: NON TROVATO.
- Disponibilita di BTCUSD: SI (crypto, margine 10%). Indici: SI (spot e futures). Petrolio: SI (USOIL, UKOIL spot e futures). Oro: SI (XAUUSD, margine 0.5%). Azioni (TSLA, AAPL): NON TROVATO nelle categorie lette. La pagina ha le categorie FX Majors, FX Minors, Cryptocurrencies, Metals, Spot Indices, Futures Indices, Energies: nessuna categoria azioni.
- FX Minors: NON LETTO (estrazione troncata).

## 8. Piattaforma e broker

- MT5: FAQ "All funded accounts are created and traded on MetaTrader5."
- Server, nome del broker/LP, fuso del server: NON TROVATO.
- Conto demo/simulato: la T&C dice che il trading e simulato: "All trading that the Customer performs through the Services is simulated only and the execution of a demo trade ... shall in no way constitute an instruction to trade in real financial markets" (3.1.3). Vedi CONTRADDIZIONI: il sito usa il termine "Funded"/"Payouts".

## 9. Societa

- Ragione sociale: "iFunds Ltd, a company registered in Saint Lucia, with Registration No. 2024-00154 and registered address at Ground Floor, The Sotheby Building, Rodney Village, Rodney Bay, Gros-Islet, Saint Lucia" (T&C intro).
- Payment agent: "Synerjic Ltd, a company registered in Cyprus, with Registration No. HE474148" (T&C intro).
- Nome diverso nelle definizioni: 15.1.10 "company IFUNDS LTD, with registered office at ... Saint Lucia".
- Legge e foro: T&C 12.1 "governed by the laws of United Arab Emirates" con foro UAE. CONTRADDIZIONE con sede a Saint Lucia (non necessariamente, ma da chiarire).
- Paesi ristretti (T&C 2.3): Russia, Iran, Iraq, North Corea, Syria, Afghanistan, Yemen, Libya, Somalia, South Sudan, Isreal, United States. Italia non nell'elenco.
- Contatti: ops@ifunds.io (T&C 10.2); pagina Support: https://ifunds.io/support (NON LETTA). Discord/Telegram: NON TROVATO.
- Data T&C: NON TROVATA (la pagina non mostra data di ultimo aggiornamento).
- Rimborso quota: "The Client is entitled to a complete refund of the Account fee within 5 days from the purchase, as long as no simulated trading activities have been performed." (T&C 2.6)
- Responsabilita massima: "LIMITED TO A MAXIMUM AMOUNT OF USD 3,000." (T&C 8.2)

## 10. Reputazione

- Trustpilot: NON LETTO.
- Recensioni sul sito (testimonianze, non verificate): https://ifunds.io/payouts. Esempi: "Very trustworthy and great prop firm to work with." e "Only- a maximum overall loss limit of 10%, not even the daily DD!" Sono recensioni selezionate dal sito, non un campione neutrale.
- Leaderboard: https://ifunds.io/top-traders: NON LETTO.

---

## CONTRADDIZIONI

1. **Split:** FAQ dicono 50/60/70/80% per drawdown 10/8/7/6%. T&C 6.2 dice split fisso 50%.
2. **Drawdown:** FAQ dicono statico sul saldo iniziale. T&C 5.3 usa un esempio con il saldo massimo del giorno.
3. **Calendar Day:** FAQ dicono nessun limite giornaliero. T&C 5.3 cita un limite "during any Calendar Day", e 15.1.2 definisce il giorno in UTC+0.
4. **Reale o simulato:** pagine marketing dicono "Funded", "Payouts", "Reward". T&C 3.1.3 e 3.1.4 dicono trading "simulated only" e "The funds ... are not real".
5. **Tempi di payout:** pagina payouts "guaranteed ... within 24 hours during business days". T&C 6.5.1(c) fino a 7 giorni per emettere la fattura e 14 giorni di scadenza.
6. **EA:** FAQ permette EA di terzi. T&C 5.10 vieta software che "might ... give you an unfair advantage". Da chiarire.
7. **Nome e giurisdizione:** "iFunds Ltd" (Saint Lucia) nel preambolo; "IFUNDS LTD" in 15.1.10; legge UAE in 12.1.
8. **Refuso:** T&C 5.3, tabella, "8,0500" per il conto da 85,000.
9. **Cashback:** pagina promotions dice che il cashback aiuta "to stay above the maximum drawdown". FAQ e T&C non ne parlano. Non chiaro se il cashback entra nel calcolo dell'equity.

## NOVITA rispetto al 12/12/2026

Non posso confrontare con il 12/12 in modo affidabile: non ho il testo di quella lettura. Confermo invece che questi punti noti restano invariati nella pagina letta oggi: split FAQ 50/60/70/80%; T&C 6.2 split fisso 50%; drawdown statico (FAQ); nessun limite giornaliero (FAQ); T&C 5.3 "Calendar Day"; EA di terzi e copy trading ammessi (FAQ); commissioni a zero e swap-free (pagina symbols).

Elementi che non ricordo come noti: prezzi Pro/Expert/Master ($1,600/$3,000/$5,000); pagina payouts con la garanzia "10% extra, up to $1000" e il minimo di $50; pagina promotions con cashback non prelevabile.

Data di ultimo aggiornamento della FAQ: "2 anni fa" (non una data esatta). Le pagine help sono tutte indicate "Ultimo aggiornamento 2 anni fa".
