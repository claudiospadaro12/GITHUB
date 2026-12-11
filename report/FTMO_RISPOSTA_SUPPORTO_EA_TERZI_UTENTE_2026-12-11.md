# Risposta del supporto FTMO a un utente sul Gold Reaper (mail del 20/10/2026, ricevuta da Claudio l'11/12)

**Fonte:** file `.eml` inoltrato da Claudio (un altro utente ha scritto a FTMO prima di comprare il Gold Reaper; risponde Rolando Gomez, Support Team, ticket DWL-DPDFV-378). Non vediamo la domanda dell'utente: il testo citato in fondo e solo la conferma di ricezione. Risposta di un addetto del supporto = non il regolamento (vale T&C/FAQ), ma e scritta e datata.

## Cosa dice (parafrasi)
1. **EA ammessi, ma devono eseguire la TUA strategia.** Con un EA di terzi si rischia di violare la regola **Maximum Capital Allocation** (FAQ 'How many accounts can I have').
2. L'EA deve rispettare i T&C della Challenge, **in particolare la clausola 7**.
3. **Una 'posizione' conta come richiesta**: ordine a mercato, limit, stop, **e ogni modifica o tentativo di inserire/modificare un ordine** (quindi trailing e SL/TP che si spostano pesano nel limite di 2.000 richieste al giorno).
4. **L'EA non deve connettersi dagli USA ne trovarsi negli USA.**
5. Altri possono usare lo stesso EA e quindi **la stessa identica strategia**: se si supera il limite di capitale su strategie identiche **il conto puo essere rifiutato** ('denied').

## Verificato oggi sul sito FTMO (11/12/2026, `curl`)
- **Max allocation:** 'identical or substantially similar trading detected across multiple FTMO accounts, including trades copied from or based on the same third-party source ... FTMO reserves the right to suspend the affected accounts'; limite **400.000 USD per trader o strategia** (prima dello scaling), sul capitale fittizio totale di tutti i conti e prodotti.
- **VPN/VPS:** generalmente ammessi; unica eccezione = **non accedere a MT5 dagli USA ne spostare la geolocalizzazione negli USA**.
- La regola 'EA non negli USA' del supporto NON compare nel testo della FAQ piattaforme: viene dal supporto.

## Per noi
- **VPS in Europa e basta** (Contabo: la regione USA Est del configuratore NON si sceglie; il VPS attuale e in UE).
- Il tetto da 400.000 USD riguarda tutti i conti uguali insieme (Claudio + fratello se i trade sono sostanzialmente gli stessi): ragione in piu per miscele diverse fra i due; con 80k + 80k siamo molto sotto, ma conta la somma.
- Per FTMO 'la tua strategia': i 4 EA scritti da noi sono la parte piu difendibile; i set sul motore UBS di Wim restano 'strategie basate su un EA di terzi' (stesso motore di molti utenti): il rischio e il tetto di capitale per strategie identiche.
- Clausola 7 dei T&C: da rileggere nel testo ufficiale (qui non verificata).
- Conferma la lettura gia fatta il 28/11 (`PROP_TERMINI_UFFICIALI_2026-11-28.md`): nulla di nuovo oltre alla regola USA e alla definizione di 'posizione' per le richieste.
