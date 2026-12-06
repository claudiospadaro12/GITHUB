# Routine del trade manuale (demo BCM 50503635) - scheda, checklist e diario (06/12/2026)

**Cosa e':** la tua scheda per le fasce in cui sei al PC (mattina 08-12, pomeriggio 14-18, sera 20-22:30, ora italiana), per i tre gruppi di setup che fai a mano: **E** apertura EU e livelli della notte, **U** apertura USA, **F** Fibo H4 + Supertrend + media 200. Si usa sul **demo BCM 50503635 per allenarsi**; niente EA che aprono ordini su questo conto (gli EA girano sugli altri), solo l'`ABTG_ORB_Semi` in modo AVVISO e il pannello `ABTG_LottoRischio` (calcola il lotto, non apre ordini).
**Premessa onesta:** nei nostri test meccanici nessuno di questi setup ha mostrato un vantaggio (notte, ORB, Fibo H4 + media 200: PF 0,6-1,0; le regole di Emiliano sono incomplete). La scheda serve a una cosa: **raccogliere un diario pulito per misurare se il TUO filtro aggiunge qualcosa** (il tuo obiettivo: PF > 1,3 su almeno 100 operazioni; guardo i numeri dopo 30-50 casi). Nessun consiglio su lotti o rischio: il rischio per operazione lo scegli tu e lo scrivi nel diario PRIMA.

## Orari: ora italiana contro server BCM
Inverno (adesso, fino a fine marzo): **ora IT = server BCM**. Estate: server = IT - 1 h (BCM e GMT+1 fisso); le tre settimane in cui USA ed Europa hanno ora diversa spostano di 1 h l'apertura USA: controlla sempre Market Watch contro l'ora italiana. Nella scheda scrivo l'ora IT; nel diario metti sia ora IT sia ora server.

## Scheda oraria (ora italiana)
| Ora IT | Cosa guardi / fai | Setup | Regola mancante che scrivi TU nel diario |
|---|---|---|---|
| 07:30-08:00 | **Preparazione (10 min):** apertura settimanale, max/min della notte (22:00-08:00 server) e del giorno prima, ultima D1, news del giorno (calendario), contesto. Attiva il tasto UNICO del pannello per disegnare Supertrend, EMA200, livelli | E/F | quali 2-3 livelli sono "i tuoi" oggi |
| 08:00-09:00 | **Fade/breakout dei livelli della notte:** ordini pendenti a +-10 punti dal livello (indici) o 3 pip (forex), uno long e uno short; GBPUSD "il migliore" (Emiliano) | E1 | stop (oltre il livello o a meta canale), target, scadenza dell'ordine, uscita se non scatta |
| 09:00-10:00 | **ORB DAX alle 09:00** (candela M15; entra dopo le 9, retest del bordo, conferma con la M5 successiva) | E2 | range, ingresso, stop, target |
| 09:00-12:00 | **Reversal su livelli/VWAP** (short su VWAP + Fibo + mediana se non direzionale; parziale a +20 punti e stop in pari) | E3 | stop numerico, quando e "non direzionale" |
| 12:00-14:00 | **Pausa.** Nessuna operazione. Segni il diario della mattina | - | - |
| 14:15 | **Preparazione news** (BCE 14:15-14:45, NFP 14:30: azione a 14:45). Niente trade nei 15 minuti dopo la notizia (tuo piano) | - | se entri: perche |
| 15:15-15:25 | **Preparazione USA** (livelli, news del pomeriggio, Nasdaq/Dow) | U | - |
| 15:30-15:35 | **ORB oro a 5 minuti** (range = prima candela M5 dalle 15:30; l'`ABTG_ORB_Semi` in modo avviso ti avvisa al tocco e gestisce stop dal range, parziale, trailing, chiusura 21:30 IT) | U1 | ingresso a mercato o dopo retest, quale filtro |
| 15:45+ | **ORB indici USA** (range dei primi 15 minuti dalle 15:30) | U2 | idem |
| 16:00-18:00 | Gestisci le operazioni aperte; ricontrolla H4 (16:00) | U/F | - |
| 20:00-20:30 | Chiudi H4 (20:00): rivedi Fibo/Supertrend/media 200 | F | - |
| 20:30 | **FOMC** (solo nei giorni FOMC): range di 2 candele M5, ordini +-3 pip, SL 25, TP 50 (40 con ostacoli) | U3 | date, scadenza ordini, orario di chiusura |
| 21:00-22:00 | **Ultima ora Nasdaq** (15-16 NY): "laterale poi breakout" | U4 | tutte le regole (il documento da 180 pagine non le da) |
| 22:00-22:30 | **Chiusura:** diario completo; niente posizioni aperte prima del triplo swap del mercoledi e prima del weekend (regola di Emiliano) | - | - |
| H4 (08:00, 12:00, 16:00, 20:00 IT inverno) | **Fibo H4 + Supertrend + media 200:** guardi solo a candela H4 chiusa | F1 | quando e "segnale": livello Fibo, Supertrend, distanza dalla media |

## Checklist prima di ENTRARE (8 punti: se uno e "no", NON si entra o si segna "saltato" con il motivo)
1. Sono nella fascia di questo setup e non sono nei 15 minuti dopo una notizia?
2. Ho scritto PRIMA nel diario le regole di oggi (range/livello, ingresso, stop, target)? (colonna `regole_scritte_prima`)
3. Lo stop e a un livello vero (non "a occhio") e ho calcolato il lotto con il pannello `ABTG_LottoRischio`?
4. Il rischio in % e quello che avevo deciso per questo setup (lo scegli tu, lo scrivi)?
5. Non ho gia un'operazione sullo stesso simbolo/direzione (no raddoppi, no hedging)?
6. Il segnale e chiuso (candela chiusa), non "quasi"?
7. Il peggior caso di oggi (tutti i miei stop colpiti) e dentro il limite che mi sono dato?
8. Se perdo, non rientro per recuperare: aspetto il prossimo segnale previsto dalla scheda.

## Diario
File `report/DIARIO_MANUALE/DIARIO_MANUALE_TEMPLATE.csv` (una riga per segnale, **anche i saltati**): data, ora IT, ora server, conto, simbolo, setup (E1 notte, E2 ORB DAX, E3 reversal/VWAP, U1 ORB oro, U2 ORB indici, U3 FOMC, U4 ultima ora, F1 Fibo/Supertrend/media), preso/saltato, direzione, ingresso, SL, TP, rischio %, lotti, `regole_scritte_prima`, `news_entro_15min`, `checklist_ok`, uscita, esito in R, motivo di uscita, note. Per le operazioni dell'ORB Semi c'e anche `Common\Files\ABTG_ORB_Semi_diario.csv` (automatico). **Come lo leggo:** dopo 30-50 righe PF, R medio e quota di vincenti per setup, e il confronto fra "checklist_ok = si" e "no" e fra preso e saltato (il tuo filtro vale solo se i presi battono i saltati); dopo 100 operazioni il giudizio sul tuo obiettivo PF > 1,3. Se un setup resta senza regole complete lo dichiaro "discrezionale": nessun test meccanico possibile.

## Prima settimana (proposta, 5 giorni, un setup per fascia)
Lun-ven mattina: E1 (livelli notte) e E2 (ORB DAX); pomeriggio: U1 (oro 15:30) e U2 (indici 15:45); sera: solo diario e F1 sulle H4 chiuse. Alla fine della settimana guardiamo il diario: quali regole mancanti hai dovuto inventare, e li le scrivo come regole testabili.
