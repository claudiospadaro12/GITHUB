# Prompt per Claude Desktop: analisi del sito Contabo e scelta del piano VPS (08/12/2026)

Da incollare in Claude Desktop (con il browser collegato). Solo lettura: niente acquisti, niente modifiche.

```
RUOLO: analista tecnico. COMPITO: analizzare il sito e il pannello di Contabo (contabo.com) e trovare la soluzione migliore per il mio uso. SOLA LETTURA: non acquistare, non confermare upgrade, non cambiare piano, non toccare contratti o dati di pagamento, non scrivere password in chat. Se una pagina chiede conferma di un ordine, fermati.

IL MIO USO (non inventare altro):
- Windows Server con MetaTrader 5, 24 ore su 24. Oggi 4-6 terminali MT5 (conti prop FTMO, demo BCM Markets, 2 terminali Upcomers) e in futuro 3-4 terminali fissi sempre accesi, piu qualche Chrome/RDP. Nessun backtest sul VPS (i backtest girano su un altro PC).
- Il VPS "si impalla" spesso. Misure del 11/11/2026 sul mio piano: Cloud VPS 20 SSD (6 core, 12 GB RAM, 200 GB SSD, 6,30 EUR il server + 15,50 EUR la licenza Windows = 21,80 EUR/mese, contratto di 6 mesi). Con 6 terminali MT5 aperti e circa 20 finestre di Chrome la RAM era a 10,3 GB su 12 (86%). Un terminale arrivava a 3,4 GB, Chrome a piu di 3 GB.
- Priorita: fluidita e stabilita (niente blocchi, niente riavvii), poi costo. Gli EA girano in produzione su conti prop: un fermo costa soldi.

COSA DEVO SAPERE (rispondi punto per punto, con fonte: URL della pagina e data/ora della lettura; se un dato non c'e scrivi NON TROVATO, non indovinare):
1. Il mio piano attuale: nome esatto, core, RAM, disco, prezzo mensile con e senza Windows, durata del contratto, data di rinnovo (dal pannello "Aggiorna la tua istanza" o simile: SOLO leggere).
2. Tutti i piani che possono ospitare 4-6 terminali MT5 con Windows: Cloud VPS (SSD e NVMe), VDS (core dedicati), eventuali Dedicated. Per ognuno: core, RAM, disco, banda, prezzo mensile con Windows incluso, IVA inclusa o no, costo di setup, durata minima del contratto e sconti per periodi lunghi.
3. Differenza tra Cloud VPS (risorse condivise) e VDS (core dedicati): quale e piu stabile per MT5 24/7? Ci sono limiti di CPU o "steal time"? Cosa dichiara Contabo su prestazioni garantite e SLA/uptime?
4. Windows: la licenza e inclusa o a parte? Quanto costa per core/versione? Windows Server 2022/2025? Si puo portare la propria licenza? Limiti di sessioni RDP?
5. Cambio di piano (upgrade): differenza tra "Live Migration" e "New Deployment"; cosa succede ai dati, all'indirizzo IP, ai backup/snapshot, quanto dura il fermo (mi risulta fino a 48 ore: verifica), costo del cambio, si puo tornare indietro a un piano piu piccolo? Meglio fare l'upgrade sullo stesso server o ordinare un secondo VPS e migrare io a mano?
6. Regione/datacenter: opzioni disponibili (Germania, UK, USA, ecc.), se posso scegliere o cambiare la regione, e latenza tipica verso server di broker (cerca solo dati ufficiali Contabo; la latenza vera la misuro io).
7. Backup/snapshot: cosa e incluso, costo, frequenza, tempi di ripristino. Come posso salvare le cartelle MT5 prima di un upgrade.
8. Supporto: orari, canali (ticket, chat, telefono), tempi di risposta dichiarati, supporto nel weekend. Affidabilita: problemi noti, manutenzioni o fermi recenti, politica di aggiornamento di sicurezza (io so di un fermo il 19/10/2026 per una patch).
9. Piu IP: posso avere un IP aggiuntivo o un secondo VPS con IP diverso (utile per tenere separati conti di prop firm diverse)? Costi.
10. Alternative: se Contabo non e la scelta migliore per MT5 (latenza, stabilita, prezzo), elenca 2-3 alternative ufficiali (VPS per trading) con piani equivalenti e prezzi, SOLO da pagine ufficiali, senza consigli di acquisto.

RISULTATO RICHIESTO:
A) Una TABELLA: piano | core | RAM | disco | tipo (condiviso/dedicato) | prezzo/mese con Windows | contratto minimo | adatto a 3-4 terminali? | adatto a 6 terminali? | fonte (URL).
B) Le 2 soluzioni migliori per me (una prudente, una piu potente) con motivazione in 3 righe ciascuna, rischi e limiti. Usa la regola pratica: circa 2-3 GB RAM per terminale MT5 + 3-4 GB per Windows + margine del 30-40%; dichiara se i dati di Contabo la contraddicono.
C) La procedura di upgrade passo per passo che minimizza il rischio (copia delle cartelle, momento giusto, controlli dopo: terminali, licenze legate al numero di conto, Guardian, IP nuovo).
D) Elenco di cio che NON hai potuto verificare e delle domande da fare al supporto Contabo (scrivile pronte da incollare, in italiano e inglese).
E) NESSUN consiglio di acquisto: presenta opzioni e numeri; la decisione e mia.

REGOLE: niente invenzioni; ogni cifra con URL e data; se il sito mostra prezzi diversi in pagine diverse segnalalo; non incollare in chat dati personali, email, numeri di carta o password; salva il risultato in un file .md chiamato CONTABO_ANALISI_<data>.md in C:\Users\Master\Desktop\ABTG_RISULTATI\ e dimmi il percorso completo.
```

## Dopo la risposta di Claude Desktop
Allegare il file `CONTABO_ANALISI_<data>.md` (percorso: `C:\Users\Master\Desktop\ABTG_RISULTATI\`) nella sessione: lo confronto con le misure dell'11/11 (`report/CONTABO_COSTI_PER_MASSIMO_2026-11-11.pdf`) e con la regola dei 2-3 GB per terminale.
