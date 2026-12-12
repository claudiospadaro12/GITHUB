# Prompt per Claude Desktop: analisi a fondo delle pagine di The Concept Trading (12/12/2026)

Da incollare in Claude Desktop (browser collegato). Solo lettura. Cosa sappiamo gia e cosa manca: `report/PROP_TERMINI_UFFICIALI_2026-11-28.md` (letto solo da pagine statiche; prezzi, promo, Contractor Service Agreement e server/VPS NON letti).

```
RUOLO: analista di regolamenti di prop firm. COMPITO: leggere A FONDO il sito di The Concept Trading (theconcepttrading.com, offers.theconcepttrading.com, e se esistono help center / FAQ / terms / legal / contractor agreement / area acquisto) e dirmi se e a quali condizioni posso usarci una flotta di Expert Advisor MT5. SOLA LETTURA: non acquistare, non registrarti, non inserire dati di pagamento, non scrivere password in chat, non accettare termini o cookie oltre il necessario per leggere. Se una pagina chiede un ordine o un login, fermati e dimmelo.

IL MIO USO (non inventare altro):
- 5-10 EA MT5 (alcuni scritti da me, alcuni set di terzi ottimizzati da me con magic e commento propri), conto da 80.000-100.000, VPS Windows in Europa (mai negli USA), 24 ore su 24.
- Gli EA tengono posizioni da minuti a qualche giorno, alcuni attraversano il weekend; operano su oro, Dow, Nasdaq, USDJPY, GBPUSD, Nikkei. Mai martingala, mai griglia, sempre stop loss.
- Obiettivo: capire se Concept e piu adatta di FTMO (FTMO: giornaliero 5%, totale 10% statico, EA ammessi ma tetto di capitale per strategia/EA di terzi, nessuna posizione nel weekend sul conto finanziato Standard).

PUNTO PER PUNTO (per ogni risposta: URL esatto + data/ora di lettura + citazione breve in inglese tra virgolette; se un dato non c'e scrivi NON TROVATO, se due pagine si contraddicono riportale entrambe e segnala la contraddizione):

1. PROGRAMMI E PREZZI. Elenco COMPLETO dei programmi/conti (Foundation, Traditional, Premier, Empire, Xtreme, altri): taglie disponibili, prezzo di OGNI taglia (anche 50k, 80k, 100k, 200k), eventuali sconti/Black Friday con SCADENZA e codice, rimborsabilita del costo, costo di reset/ripetizione, commissioni di attivazione. Dimmi cosa e un conto "instant"/"direct" e cosa richiede una fase di valutazione (quante fasi, obiettivo %, giorni minimi, limiti di tempo).
2. LIMITI DI PERDITA. Perdita massima totale (statica o trailing? su saldo iniziale, su equity o su saldo chiuso?), limite giornaliero (esiste o no, in quale programma), ora e fuso del reset, se il flottante conta, cosa succede quando si supera (conto chiuso, sospeso, solo la fase fallita).
3. EA E SOFTWARE. Testo ESATTO delle clausole su EA, bot, HFT, copy trading, copiatori, VPS, latency arbitrage, tick scalping, hedging, martingala, griglia, news trading, gap trading, stessa strategia su piu conti, stesso EA di altri utenti, set condivisi. Limite di ordini/richieste al giorno (se esiste). Obbligo di dichiarare gli EA? Serve approvazione preventiva?
4. WEEKEND, NEWS, OVERNIGHT. Si possono tenere posizioni nel weekend e overnight? Ci sono restrizioni sulle news (finestre in minuti) in valutazione e sul conto finanziato? Orari di mercato proibiti?
5. PIATTAFORMA E BROKER. Quali piattaforme (MT5, TradeLocker, altre), nome del broker/server, simboli disponibili (oro XAUUSD, US30, NAS100/USTEC, JP225, USDJPY, GBPUSD, Bitcoin), contratto/lotti, leva per asset, commissioni, spread tipici, swap (anche conti senza swap), orari di sessione. Si possono usare VPS/RDP? Servono licenze EA legate al numero di conto: il conto e fisso o cambia a ogni fase?
6. PAYOUT E PROFIT SPLIT. Percentuale di profitto, frequenza dei prelievi, minimo, prima richiesta (dopo quanti giorni), metodi di pagamento, commissioni, tempi dichiarati, scaling, regole di consistenza o best day, profitto massimo per operazione/giorno, obbligo di tenere un numero minimo di giorni di trading, inattivita (dopo quanti giorni scade il conto).
7. NATURA GIURIDICA. Chi e la societa (nome, paese, regolamentazione), il conto e di proprieta della societa (modello "contractor"?), cosa dice il Contractor Service Agreement o equivalente su proprieta del conto, diritto di chiusura "a discrezione", rimborsi, arbitrato, legge applicabile, tasse/documenti richiesti (KYC), residenti italiani ammessi?
8. REPUTAZIONE. Solo se la trovi su pagine pubbliche leggibili (Trustpilot, Reddit, Discord ufficiale, forum): problemi di payout, ban dopo il pagamento, cambi di regole, ritardi, EA contestati. Distingui chiaramente le testimonianze di utenti dai testi ufficiali e dimmi quante ne hai lette (non generalizzare da 2-3 post).
9. DIFFERENZE FRA PAGINE E DATE. Per ogni regola importante (EA, giornaliero, drawdown, weekend) dimmi in quale pagina compare, con la data di ultimo aggiornamento se indicata; segnala pagine vecchie o in contrasto con quelle nuove (promo vs regolamento: vale il regolamento).

FORMATO DELLA RISPOSTA:
- Prima una tabella riassuntiva (righe = punti 1-7, colonne = Concept / dato / fonte / NON TROVATO).
- Poi 5-10 righe di "cose che potrebbero farmi perdere il conto con i miei EA" (solo se supportate dal testo ufficiale, con citazione).
- Poi l'elenco di cio che NON hai potuto leggere (pagine con JavaScript, login, PDF che non si aprono) e che devo controllare io.
- Niente consigli di acquisto, niente stime di profitto: solo fatti e citazioni. Risposta in italiano, citazioni in inglese.
```

Dopo la lettura: incollami il risultato in chat (o salvalo come `CONCEPT_LETTURA_<data>.md` sul Desktop e allegalo): lo confronto con `PROP_TERMINI_UFFICIALI_2026-11-28.md` e con le regole degli EA (Friday-safe, 2.000 richieste/giorno, strategia unica).
