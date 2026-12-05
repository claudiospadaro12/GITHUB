# Routine giornaliera da 00:00 con le strategie consigliate da Emiliano (ora ITALIANA, 05/12/2026)

Fonti: live di Emiliano 18/11 e 22/04 (Pianifica 1-2), `LEZIONI_LIVE_EMILIANO_PAOLO_2026-11-18.md`, `PIANO_ORARIO_STRATEGIE_2026-11-25.md`, `LIVE_ONDATA1/`. Sono trascrizioni automatiche: dove Emiliano non dice una cosa e' scritto MANCA. Server BCM = ora italiana in inverno (1 ora indietro in estate); server FTMO = ora italiana + 1.
**Premessa onesta:** tutte le strategie di Emiliano che abbiamo misurato in modo meccanico (notte, ORB, PTE/WOL, HAM, Post News, Fibo H4 + media 200) NON hanno mostrato vantaggio nei nostri test. Servono come allenamento con diario (preso/saltato/esito), non come promessa di profitto. Gli EA nostri (GoldenZoe, GoldenArtu, GoldichiClau, ClauBigben) girano da soli 24/5: non vanno toccati a mano.

| Ora IT | Cosa fa Emiliano | Regola che ha detto (e cosa MANCA) | Cosa abbiamo misurato |
|---|---|---|---|
| 00:00-07:30 | Niente di manuale. Segna il massimo/minimo della notte e della sessione asiatica ("diversi, entrambi importanti") | Orario esatto della "notte" MANCA | EA automatici 24h (GoldenZoe, GoldenArtu, GoldichiClau, ClauBigben) |
| Domenica sera / prima delle 08:00 | Prepara i livelli: weekly open (apertura della domenica), massimo/minimo della notte e del giorno prima, S/R daily-weekly-monthly, ultima candela D1 e contesto | "Alla sera della domenica l'unica cosa e' adeguare i weekly" | Strumento discrezionale (nessun test meccanico) |
| 08:00-09:00 | **Massimo/minimo della notte:** ordini pendenti a 3 pip (forex) o 10 punti (indici) dal livello, uno long e uno short; GBPUSD "il migliore". Stop oltre il massimo/minimo, o a meta canale se e lontano | Breakout o fade ambiguo; target, scadenza ordini MANCANO | **Breakout: 0/16 celle** (PF lordo 1,00-1,04, il filtro weekly+daily peggiora). **Fade dei bordi: NON testato** |
| 08:49-10:00 | **Analisi DAX** e **ORB DAX alle 09:00** (candela M15; Paolo: uscita, retest del bordo, seconda candela M5 di conferma, stop un po' fuori dalla linea). Entrata dopo le 9 ("meglio aspettare le nove") | Range, stop e target dell'ORB esatti MANCANO | ORB Nasdaq/S&P/oro/EURUSD: nessun vantaggio; DAX solo dal 2024: forward demo con retest 29 operazioni PF 0,78 |
| 08:49-12:00 | **Reversal sui livelli/VWAP:** short su VWAP + Fibo + mediana candela se non e' direzionale; se la candela H1 dopo apre sopra il VWAP si passa a long; stop stretto sopra lo spike; parziale a 20 punti + stop in pari; "una operazione al giorno" | Stop numerico e rischio MANCANO ("sopra 400" incerto) | Non testato (regole in parte discrezionali) |
| 10:00-12:00 | Reversal, trading range, PTE (candele doji nei canali), allieva: H4/H12/D1/weekly allineati + Bollinger | Soglie ("10 punti dalla banda") incerte | PTE e WOL su 28 cross: PF IS 0,76 / 0,66, nessuna candidata; HAM 0,48-0,80; Fibo H4 + media 200: 0 candidate |
| 12:00-14:00 | Nessuna strategia dichiarata (pausa) | - | - |
| 14:15 | Preparazione ai dati (news): BCE ~14:15-14:45, NFP 14:30; **Post News** (corso): BCE solo EURJPY, FOMC solo EURUSD, 2 ordini pendenti sulla candela della conferenza, TP 50 / SL 25 | NFP: azione 14:45 (rilascio + 15 min); scadenza 18:59 da confermare | Post News fedele al corso: BCE EURJPY IS 1,82 / OOS 1,31 / HO 0,70; FOMC EURUSD 0,93 / 1,22 / 1,90; 0 candidate; resta strategia manuale a bassa frequenza |
| 15:15 | Preparazione USA e Nasdaq | Nessuna regola | - |
| 15:25-15:29:59 | "Strategia dei 5 minuti": ordini pendenti alle 15:29:59 per "sfruttare un'inefficienza" (Nasdaq) | Vaga; in contraddizione con "stop sempre" | NON testata |
| 15:30 | **ORB oro a 5 minuti** | Range, ingresso, stop, target MANCANO | ORB oro: nessun vantaggio (20/11) |
| 15:45 in poi | **ORB sui mercati americani** (range da 15 minuti dopo l'apertura 15:30) | idem | Nasdaq M3 range 15/30: 20 set, 0 passano; forward demo ORB Nasdaq +352 su 20 operazioni; ORB OTT Dow -283 su 13 |
| 16:00-20:00 | Nessuna strategia dichiarata; si gestiscono le operazioni aperte | - | - |
| 20:30 (FOMC) | FOMC EURUSD/USDJPY M5: range di 2 candele dalle 20:30, ordini +-3 pip, SL 25, TP 50 (o 40 con ostacoli) | Date, scadenza ordini, orario di chiusura, doppio fill, rischio MANCANO | = Post News V3, chiusa come EA |
| 21:00-22:00 | **Ultima ora Nasdaq** (15-16 NY): setup "laterale poi breakout" dal documento di 180 pagine | Nessun dettaglio operativo | NON testata |
| 22:00-24:00 | Chiusura giornata; "chiudere prima del triplo swap del mercoledi"; venerdi chiusura prima del weekend | - | Chiusura del venerdi 20:30-21:30 server nei nostri EA |
| Sempre | "Sempre verdi": media 200, terzo livello di Supertrend, Bollinger; rischio per fascia | Parametri MANCANO | Bulge/Bollinger PF 0,83; Breaking Band v4/v4.2 0,87-0,95; media 200 PF 0,87 IS / 0,64 OOS |

## Il tuo piano personale (luglio): cosa resta valido
- Discrezionale solo nelle finestre buone: **apertura EU 08:00-10:00** e **apertura USA 14:30-16:00**; niente trade subito dopo le news; EA sul VPS 24/5.
- Per ogni operazione: diario (preso / saltato / esito). Obiettivo del tuo piano: PF > 1,3 su almeno 100 operazioni.
- Upcomers: operare solo a mano (decisione 01/12). FTMO Standard: EA con chiusura del venerdi.

## Cosa manca per trasformarla in regole testabili
Ordine (da Emiliano o dai PDF/live): ORB (range, ingresso, stop, target), fade della notte (target, uscita, scadenza), setup VWAP del reversal (stop numerico), ultima ora Nasdaq. Le live gia trascritte sono 139 (`LIVE_TESTI_INVENTARIO_2026-12-05.md`): la prossima ondata mirata cerca queste regole.
