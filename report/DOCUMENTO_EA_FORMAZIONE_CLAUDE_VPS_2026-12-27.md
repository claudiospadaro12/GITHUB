# DOCUMENTO DI FORMAZIONE PER IL CLAUDE DEL VPS - GLI EA DELLA FLOTTA SOPRA SOGLIA
Data: 2026-12-27. Preparato da Claude (sessione cloud) per Claudio. Uso interno: contiene nomi, magic e percorsi.

**Scopo:** dare al Claude che lavora col PowerShell sul VPS e sul PC dei backtest tutto quello che serve per capire ogni EA (filosofia, ingresso, SL, TP, uscite, comportamento, rischi) e per RIFARNE IL BACKTEST da solo, con gli stessi parametri e gli stessi cancelli con cui li abbiamo giudicati.

**Onesta sulle fonti (leggere prima):**
- I parametri di ogni set sono letti dai file `.set` del repo (stessi byte consegnati e provati). Dove un numero viene da una misura, e indicato il documento di origine nel repo.
- Gli EA di Wim (motore UBS, Gold Reaper, Goldbot One, Gold Phantom) sono `.ex5` chiusi: non e mai stato letto ne ricostruito il codice. Il loro comportamento e descritto dal manuale UBS (`report/UBS_MANUALE_TESTO_2026-11-21.txt`) e dai set; dove non si sa, e scritto "non noto".
- Le righe PowerShell del repo: quelle che hanno gia restituito uno zip di risultati dal PC dei backtest sono provate dall'uso; le altre non sono mai state collaudate su Windows (nel cloud non c'e PowerShell). Ogni scheda dice quale round e stato eseguito davvero.
- Nessun numero qui e un'aspettativa di guadagno: sono misure su finestre storiche, quasi tutte con l'oro e gli indici in rialzo nel 2024-26, e quasi tutti set di terzi ottimizzati dal fornitore su periodi che includono parte dei nostri test. Nessun consiglio su taglie o lotti: li sceglie Claudio.

## 1. Regole generali del progetto (valgono per tutti gli EA)

**1.1 Obiettivo.** Una flotta di EA scorrelati per i conti prop (challenge FTMO 80k 2-Step e conto reale BCM 10105439). Ogni EA entra in flotta solo se passa i cancelli scritti PRIMA del test; le soglie non si abbassano mai dopo aver visto i risultati. Categoria B = "candidato in osservazione": e una decisione di Claudio, non una promozione dei cancelli.

**1.2 Cancelli (soglia nostra).** Cambiano un poco per famiglia, ma lo schema e questo (da `ea_triage_routine/config/soglie.json` e dai criteri `report/UBS_R*_CRITERI_*.md`):
- PF in campione e fuori campione: PF IS >= 1,25 e PF OOS >= 1,15 (EA nostri da zero, `verdetto.py`); per i set UBS di terzi: PF >= 1,20 a 1 minuto in ogni blocco e PF >= 1,15 a tick reali, con rapporto tick/1 minuto >= 0,75.
- Operazioni: almeno 200 totali (EA nostri), almeno 50-100 a 1 minuto e 30-50 a tick (set UBS, secondo i criteri del round).
- Anni positivi >= 60-70%; plateau dei vicini (+-20%) >= 80% con PF > 1; costi doppi PF >= 1,0-1,10; senza i 3 migliori trade PF >= 1,05-1,10.
- Rischio: DD dell'anno peggiore su 80.000 entro 0,8-1,2x l'obiettivo del profilo (PROP 3% / MEDIO 6% / ALTO 10%); peggior giorno chiuso PROP <= 1,5-2%, MEDIO <= 3-3,5%, ALTO <= 4-4,7%; mai oltre il Guardian 4,7% giornaliero / 9,5% totale.
- Controllo con ingressi casuali: cancello duro (rango >= 95) per i sistemi a pattern; per i sistemi trend/long-only e una bandiera (rango >= 90).
- Venerdi: ogni set della flotta chiude il venerdi (20:30 ora BCM = 21:30 ora FTMO) e non lascia pendenti oltre il weekend; hard SL > 0 sui set UBS con stop virtuali.
- Contatore prove: ogni prova aumenta il numero di confronti; piu prove = piu falsi positivi. Mai scegliere sull'hold-out.

**1.3 Profili.** PROP / MEDIO / ALTO cambiano quasi solo il lotto: i trade sono identici, PF e percentuale vincenti uguali, profitto e DD scalano in proporzione (eccezioni: Reaper, Phantom, MaxBotOro, che cambiano MaxAllowedDD / MaxRiskPerStrategy). Per i set UBS i profili sono dimensionati su DD obiettivo 3 / 6 / 10% di 80.000 (`StartLots`, `Risk=0` = lotto manuale). Per gli EA nostri da zero: GoldenZoe rischio 0,5 / 0,9 / 1,3% equity; GoldichiClau 0,15 / 0,30 / 0,50% saldo; ClauBigben 0,5-0,9% saldo; GoldenArtu 0,5-0,9%.

**1.4 Orologi (regola fissa).**
- BCM: server GMT+1 FISSO tutto l'anno. Con l'ora legale italiana il server e 1 ora indietro rispetto all'Italia, con l'ora solare e uguale.
- FTMO: server = New York + 7 ore tutto l'anno (inverno GMT+2, estate GMT+3); 21:30 FTMO = 20:30 BCM d'inverno USA e 19:30 BCM con ora legale USA. Dopo i cambi d'ora controllare sempre Market Watch contro l'ora italiana.
- I set UBS con `Time_Source=2` usano l'ora del broker che li ha scritti (spesso server NY+7): su BCM gli orari vanno spostati di -1 h (US standard) / -2 h (US DST). Controllare SEMPRE l'orologio delle finestre di un set di terzi prima di lanciare un test (errore gia fatto con gli ORB Master e con Apple).
- Nel tester il simbolo nativo BCM usa le SESSIONI ATTUALI del simbolo per tutta la storia: a Natale/Capodanno il venerdi dell'oro BCM e chiuso e i test su XAUUSD nativo non hanno nessun venerdi (R43 e R115 invalidi per questo). Prima di lanciare un test sull'oro nativo controllare le sessioni (`RIGA_CONTROLLA_VENERDI_XAU.txt`).

**1.5 Dati e simboli personalizzati sul PC dei backtest.** Il tester BCM nativo ha indici solo dal 26/09/2024. Per i test lunghi si usano cloni creati con gli script `ABTG_Import*`: `NASUSD_T`, `SPXUSD_T`, `D30EUR_T` (cloni dei nativi con tick size 0,01 e tick reali 2025-26), `U30USD_T` (Dow, tick reali), `US30F_T` (Dow FTMO 2020-26 importato, orario convertito a BCM), `NASUSD_F_T` / `SPXUSD_F_T` (Nasdaq/S&P 2012-26 da CSV in ora NY, spread fisso, qualita 0%), `TSLAD_T` / `TSLAS83_T` / `TSLA13_T` (Tesla Dukascopy, volume massimo 10.000, stops level 0), `AAPLS5_T`, `USOILD_T`, `DAXD_T`, `DAXD14_T`, `DOWD_T`, `225JPY` e `225JPY_EXT`. Se un simbolo clone non esiste il test esce in secondi con "cannot select symbol in market watch".

## 2. Come si rifa il backtest di un EA (procedura)

**2.1 Parametri del tester (file `.ini` che la riga genera).** Per ogni passata la riga scrive:
```
[Experts]  AllowLiveTrading=false  AllowDllImport=false
[Tester]
Expert=<percorso relativo del .ex5 sotto MQL5\Experts>
ExpertParameters=<nome del file .set copiato in MQL5\Profiles\Tester>
Symbol=<simbolo o clone>   Period=<H1|H4|D1|M15...>
Model=1 (1 minuto OHLC)  oppure  Model=4 (ogni tick basato su tick reali)
Optimization=0   ForwardMode=0   ExecutionMode=0 (ritardo zero)   Visual=0
FromDate=AAAA.MM.GG   ToDate=AAAA.MM.GG   Deposit=80000   Currency=EUR   Leverage=100
ReplaceReport=1   ShutdownTerminal=1   Report=<nome>
[TesterInputs]  (solo gli override della riga, es. Risk=0 e ForceSymbol=<clone>)
```
Deposito standard dei test di flotta 80.000 EUR; conto reale 1.409 EUR (round R77); alcuni EA nostri provati a 100.000 (GoldenArtu, Ichimoku). Il lotto reale dei set UBS NON e sempre uguale a `StartLots` (scala col saldo e col prezzo in molti set: verificarlo sul report).

**2.2 Schema di una riga di test UBS (R-line).** Tre pezzi: (a) uno zip di `.set` sul Desktop (`UBS_Rnnn_SET.zip`); (b) un file `JOBS_Rnnn.csv` con colonne `job;zip;file;simbolo;tf;anno;fine;gruppo;imp;mod` (mod 1 = 1 minuto, 4 = tick reali; `imp` = override `Chiave:tipo|...`); (c) la riga lunga `backtest_pipeline/righe/RIGA_LANCIA_UBS_Rnnn.txt` e la riga corta `report/RIGA_UBS_Rnnn.txt`, che scarica la riga lunga a un commit inchiodato, ne verifica lo SHA256 e la lancia. Il tester e `backtest_pipeline/righe/ANNO80K_WIM_TESTER_SEL.ps1` (variante `_WEEK` per le finestre con data d'inizio, `_DELAY` per il ritardo di esecuzione). Regole: terminale principale BCM CHIUSO (il portatile `C:\MT5_BCM_Opt` puo restare aperto), UN tester alla volta, nessun EA attaccato al profilo, motore `Ultimate_Breakout_EA_WSC_V9.5.ex5` (o `FES_V9.99`: parita verificata in R8 e R42) in `MQL5\Experts\WIM`. Output: zip `ANNO_ORO_GRADINI_UBSRnnn_<data>.zip` in `Desktop\ABTG_RISULTATI`; i report `.htm` sono UTF-16 con etichette ITALIANE (Fattore di Profitto, Profitto Totale Netto, Numero di Operazioni di Trading Totali).

**2.3 Come si giudica.** (1) Il controllo deve riprodurre il round precedente (stesse operazioni, PF entro +-0,03-0,05). (2) Si leggono PF, operazioni, DD equity, peggior giorno, anni positivi, posizioni a cavallo del sabato (con volume aperto, non con coppie in/out). (3) Si confrontano i cancelli del round, scritti prima, con le previsioni scritte prima. (4) Ogni numero va con i limiti: 1 minuto gonfia i set veloci H1/H4 (PF 1,8-2,7x a volte), il tester a tick non simula slippage in prezzo (solo ritardo), swap BCM di oggi applicato a prezzi vecchi distorce i test lunghi sull'oro (ripesare con 5,5%/anno).

**2.4 Parser.** Esistono parser `backtest_pipeline/ubs_rNNN_parse.py` per ogni round; per un round nuovo adattare quello piu vicino (`ubs_r103_parse.py` per set con profili e venerdi, `ubs_r58_parse.py` per EA con regimi, `allinea_parse.py` per PF per anno).

## 3. Il motore UBS (Ultimate Breakout System) - come funzionano i set

Tutti i "set nostri" (Golden*, StefyGold, NasLory, DowCla, ecc.) sono file `.set` caricati sullo stesso EA di Wim (`Ultimate_Breakout_EA_WSC_V9.5.ex5`, provato anche con FES V9.93 e V9.99: risultati identici in R8 e R42). Cio che e "nostro" e: magic, commento, lotti, hard SL, chiusura del venerdi, nome; per DowCla, YenZoe, ScalpTommy, DowMax, LoryDaq e ZoeNikkey i parametri di strategia sono quelli della variante scelta con regola scritta. Le varianti +-20% non rendono i trade unici (80-99% degli ingressi uguali): la scorrelazione la danno miscele di EA diversi, non le varianti.

**Modelli di ingresso (`Run_Strategy`)**: 1 = Breakout Support/Resistance (verificato dai set); 2 = Volatility Breakout (DowCla, Kira/ArtuTsla); il terzo (Range Breakout) non e usato dai nostri set.
- **Support/Resistance:** trova massimi/minimi "pivot" sul timeframe `ST1_Timeframe` (0 = quello del grafico): un massimo conta se ha `ST1_HL_strength_L` candele piu basse a sinistra e `ST1_HL_strength_R` a destra, entro `ST1_countback` candele. Piazza ordini PENDENTI STOP appena oltre il livello: Buy Stop sopra il massimo (+`ST1_UpDiff`), Sell Stop sotto il minimo (+`ST1_DownDiff`). Non ordina se il prezzo e a meno di `ST1_MinDist_to_HL` dal livello; due ordini restano distanziati almeno `MinDist_orders`; gli ordini scadono dopo `ST1_Expiration_hours` ore. `Entry_Timing` = ogni quanto cerca segnali. `MaxTrades` = operazioni aperte contemporaneamente. Nessuna regola di trend: prende le rotture.
- **Volatility Breakout:** quando la candela (o le ultime `VolCandles` candele) sul timeframe `VolTimeframe` supera `DevFactor` volte l'ATR (`AtrPeriod`, su `VolAtrTimeframe`) e almeno `minSize` pip, entra nella direzione del movimento. A 1 minuto il PF puo essere gonfiato (misurato su un set vicino: fattore 6,43), quindi i set volatility vanno sempre confermati a tick.
**Uscite (identiche per tutti i modelli):**
- `Exit_stop` = stop loss iniziale, `Exit_limit` = take profit, entrambi in "pip" del set (vedi unita sotto).
- `Exit_TrailSL_*`: stop mobile. `size` = distanza dietro il prezzo, `Start` = profitto richiesto per partire, `step` = miglioramento minimo, `Stop` = oltre il quale non si aggiusta.
- `Exit_TrailTP_*` ("Trailing TP"): NON lascia correre i vincenti. Quando il trade va contro per `Start`, il TP viene avvicinato al prezzo (a `size` dal prezzo corrente): basta un piccolo rimbalzo per chiudere in piccola perdita o in pari invece di arrivare allo stop pieno. E il comportamento previsto: un trade che chiude con commento `tp` in perdita non e un errore (misurato in R70: DD dimezzato, ma il netto cala nei regimi di ribasso).
- `Exit_BE_start` / `Exit_BE_extra_pips`: break-even. Se 0 e spento (nella maggior parte dei set e spento: il break-even misurato su GoldichiClau e ScalpTommy taglia i vincenti e non e stato adottato).
- `Exit_HL_*`: trailing sui pivot (spento nei nostri set). `GridSettings`: spento ovunque (la griglia e vietata da molte prop).
**Unita ("pip") e Variable Values.** Ogni distanza e moltiplicata per un fattore: se `ATRDefault > 0` il fattore e ATR(`ATR_Period`, `ATR_Timeframe`)/`ATRDefault` (si allarga con la volatilita); se `ATRDefault = 0` e `DefaultValue > 0` il fattore e prezzo corrente / `DefaultValue` (si scala col prezzo); se entrambi 0 le distanze sono fisse. Sull'oro 1 pip = 0,01 USD (verificato); sugli indici 1 pip = 0,01 punto-indice (verificato su JP225: stop = 1,21% del prezzo). Per gli altri simboli l'unita va verificata sull'S/L reale di un ordine pendente.
**Stop virtuali e hard SL.** Non e accertato se `useVirtualStops=1` nei nostri set sia OFF (stop veri sul broker) o STANDARD (stop dentro l'EA): da verificare sul grafico vivo con `report/RIGA_CONTROLLA_STOP.txt` (S/L visibile sul server = stop vero). `VirtualSL_Safety_Hardstop_dist` e uno stop VERO piazzato questa distanza OLTRE lo stop virtuale, solo come protezione da disconnessione: nel tester non cambia nulla (provato R113). I set della flotta lo hanno > 0 per norma.
**Venerdi.** `UseTradingTimeZones=true`, `KillPending=true`, `KillOpen=true`, `FridayEnd=20:30` (BCM; 21:30 nei file `FTMO/`): il venerdi alle 20:30 chiude le posizioni e cancella i pendenti. Con `KillPending=false` i pendenti restano nel weekend (GinoLeo, vedi scheda). Nei giorni di chiusura anticipata (festivi) serve `ABTG_FestiviGuard` (EA che non apre mai ordini, chiude posizioni e cancella pendenti per magic nei giorni del calendario).
**Lotti.** `Risk=0` = lotto manuale `StartLots`; `AdjustLotsizeToVariableValues=true` scala il lotto con il fattore dei Variable Values; `MaxLots` e il tetto. `Risk=999`/`123`/`1234` sono altri metodi (rischio %, rischio per strategia): NON usarli senza rimisurare.
**Filtri e protezioni del set:** NFP filter (acceso in alcuni set: chiude aperte e pendenti 50 minuti prima e 30 dopo), IR/CPI spenti, `PropFirmMaxDailyDD=0` (il limite giornaliero e affidato al Guardian), `Randomization=0` (decisione di Claudio: l'unicita viene da set/magic/commento propri e dalle miscele diverse).

## 4. Indice degli EA sopra soglia (stato al 27/12/2026)

Legenda stato: **F** = caricato sul conto FTMO challenge; **R** = nel profilo del conto reale BCM; **B** = candidato in osservazione per decisione di Claudio (non promosso dai cancelli); **S** = set pronti ma non caricati.

| EA | Tipo | Mercato / TF | Stato | PF chiave misurato |
|---|---|---|---|---|
| GoldenZoe H4 (v1.15) | nostro da zero | XAUUSD H4 long | F | Python IS 1,35 / OOS 1,74; con venerdi IS 1,26 / OOS 1,23 / HO 2,02 |
| GoldenArtu (v1.04) | nostro da zero | XAUUSD D1 (intraday) | F | tick 2,38 (30 op); sim. 2,04 / 1,70 / 2,39 |
| ClauBigben | nostro (Factory) | GBPUSD H4 | F, B | IS 1,26 / OOS 1,46 / HO 1,40; tick 1,19 |
| GoldichiClau (v3.12) | nostro da zero | XAUUSD H1 long | F, B | IS 1,32 / OOS 1,20 / HO 1,33; tick 1,41 |
| GoldenCla (K035) | set UBS | XAUUSD H1 | R | PF 3,03 (R20 7 anni) |
| GoldenMax (K033) | set UBS | XAUUSD H1 | R | PF 3,00 (R20) |
| GoldenTommy (K064) | set UBS | XAUUSD H4 | R | PF 2,09 (R20) |
| GoldenLory (K030) | set UBS | XAUUSD H1 | R | PF 1,75 (R20) |
| GoldenNiky (K015) | set UBS | XAUUSD H4 | R | PF 1,62 (R20) |
| GoldenEmily (K014) | set UBS | XAUUSD H1 | F, R | PF 1,60 (R20); R25 2,00 |
| ArtuGolden | set UBS | XAUUSD D1 | R | R37 passa; tick 2,18 |
| ZoeGoldie | set UBS | XAUUSD D1 | R | R37 passa |
| StefyGold | set UBS | XAUUSD H1 | F, R | R37 passa; tick 2,53 |
| GoldHarbor | set UBS | XAUUSD D1 | R | R37 passa |
| MaxGold | set UBS | XAUUSD H1 | R | R37 passa |
| ClauOro | set UBS | XAUUSD D1 | R | R35B 6/6; tick 1,91 |
| EmilyXau | set UBS | XAUUSD H1 | S | R58 passa; tick 4,29 |
| LoryXau | set UBS | XAUUSD H1 | B, S | A 1,13 (sotto 1,15) / B 1,95; tick 1,82 |
| GinoLeoPro / GinoLeoRush | set UBS | XAUUSD D1 | R (Pro) | R38 passano; PF 2,0-2,4 |
| YenZoe | set UBS | USDJPY D1 | F, R | R27 A 1,83 / B 2,10; tick 2,21 |
| DowCla | set UBS (volatility) | US30 M15 | F, R | R29 PF 2,76; tick 2,33 |
| ScalpTommy | set UBS | US30 H1 | F | R63 1,34 / 1,46 / tick 1,47 |
| DowMax | set UBS | US30 D1 solo short | F | R95 1,67 / 1,74 / tick 2,26 |
| NasLory | set UBS | Nasdaq H1 | F | R33 1,56; tick 1,25 |
| LoryDaq | set UBS | Nasdaq H1 | F, B | R103 tick 1,55-1,57; regimi 2013-16 debole |
| ZoeNikkey | set UBS | Nikkei 225 H1 | S | R49 1,25 / tick 1,38 |
| KiraTsla / ArtuTsla / JackTsla | set UBS | Tesla H1/H1/H4 | F (Artu, Jack) | R66-R68; Jack passa anche a spread reale |
| ReapKiraGold | EA di Wim | XAUUSD H1 | R | PROP/MEDIO ok (R38); ALTO no |
| MaxBotOro (Goldbot One) | EA di Wim | XAUUSD D1 | R | R46 MEDIO v3 passa; tick 1,37 |
| TommyPhantom (Gold Phantom) | EA di Wim | XAUUSD H1 | S | R45 v2 DD ok; tick 2,06 |

Non inclusi in questo documento perche sotto soglia o fuori flotta: Bulge, Breaking Band, ORB/ORB Master di Wim (R30, R75, R97), Easy Trend, Midas/Mida, Post News, famiglie dei corsi, Luna e Stability Pro (griglia), Daytrade Pro (weekend, USDJPY fragile), AAPP07/AppleLory (B senza set), UsoilMax (candidato debole, senza set), Bitcoin (swap ~30% annuo). Vedi `report/CATALOGO_EA_2026-12-26.pdf` e `report/REGISTRO_UNICO_STRATEGIE_2026-11-25.md`.

## 5. Schede EA

### 5.1 Gli EA nostri da zero (codice sorgente nel repo)

### GoldenZoe H4 - trend following long sull'oro (`mql5/Experts/GoldenZoe_H4.mq5`, v1.15)

- **Filosofia:** trend following puro sull'oro: compra quando il prezzo rompe il massimo delle ultime 55 candele H4 e tiene la posizione finche il trend regge, con uno stop mobile largo. Solo long (il test sullo short non trova edge: 0/84 celle, `GOLDENZOE_SHORT_*`). Poche operazioni, ognuna puo durare giorni.
- **Ingresso:** a ogni nuova candela H4: se la candela appena chiusa (shift 1) chiude SOPRA il massimo delle 55 candele precedenti (shift 2..56) -> BUY a mercato all'apertura della candela successiva. Opzionali (spenti): `InpEntryN` (canale piu corto) e `InpTrendEMA` (filtro EMA).
- **Stop loss:** iniziale = 3 x ATR(14) della candela del segnale (fisico sul broker). Stop mobile chandelier: a ogni nuova candela lo stop sale a (massimo dall'ingresso - 3 x ATR) e non scende mai.
- **Take profit:** nessuno: l'unica uscita e lo stop (iniziale o mobile). Una posizione alla volta; dopo un'uscita si aspetta il segnale successivo.
- **Lotto:** `InpRiskPercent` dell'equity sulla distanza dello stop (`InpLotMode` 0 = valore del tick, 1 = OrderCalcProfit per CFD in valuta diversa dal conto).
- **Venerdi:** versione v1.14+: `InpFridayClose=true`, `InpFridayCloseHour=20` (ora SERVER della candela H4 di apertura): dalla prima candela del venerdi con ora >= 20 chiude e non apre; `InpFridayReentry=1` = dopo la chiusura rientra solo su un NUOVO breakout. Senza chiusura il 55% delle operazioni attraversa il weekend e la durata mediana e 3,8 giorni.
- **Filtro news:** opzionale e spento (v1.10): misurato inutile/costoso (`NEWS_FILTRO_*`).
- **Magic / commento:** default 972301; set di flotta PROP 972311 / MEDIO 972312 / ALTO 972313, versione venerdi 972321 / 972322 / 972323; commento `GoldenZoe Buy` / `GoldenZoe Sell`. Set: `forward_demo/GoldenZoe_set_*_Venerdi.set`.
- **Misure:** Python FTMO oro M1 2004-26: PF IS 1,35 / OOS 1,74 su 381 operazioni (costi FTMO), plateau 26/26, costi x2 PF 1,28, DD totale a 0,5% per trade 4,8% / 0,9% 8,6% / 1,3% 12,5%; battuto il casuale (PF 1,52 contro 1,23 con ingressi casuali, 98 percentile). Con la chiusura del venerdi (V2): PF 1,32-1,39, R annuo -16%, costi x2 PF 1,09 (al limite). Per regime (ripesato, `ALLINEA_PF_RIPESATI_*`): rialzo 1,70, ostili 0,90 su 170 operazioni, laterale 0,84 (2018 0,43, 2021 0,49): DIPENDE DAL RIALZO. Dicembre 2026 coerente con questo profilo (oro in inversione).
- **Limiti:** pochi trade (~17/anno), stesso mercato di tutte le gambe oro, swap BCM a punti fissi distorce i test lunghi su BCM (usare `validator.ripesa` con swap 5,5% annuo), ingressi con slippage su stop breakout.

**Come rifare il backtest.** (1) Python di riferimento: `backtest_runner/simulatore/tre_leve.py` e `ea_factory/fastsim.py` con la specifica `ea_factory/specs/EAF_GoldenZoeF.json`; verdetto `ea_factory/tribunale.py` (PF IS/OOS, costi x2, plateau, ingressi casuali). (2) MT5: copiare `GoldenZoe_H4.mq5` in `MQL5\Experts\EAF`, compilare, lanciare `report/RIGA_EAF_RUN_pilota1.txt` (jobs `ea_factory/jobs/pilota1.csv`: XAUUSD H4, 1 minuto, deposito 80.000, finestre IS 2004.01.01-2014.12.31 / OOS 2015.01.01-2022.12.31 / HO 2023.01.01-2026.11.01, input `InpRiskPercent=0.5|InpFridayClose=true|InpFridayCloseHour=20|InpFridayReentry=1|InpMagic=972321`). Attenzione: sul BCM l'IS 2004-14 esce debole per lo swap di oggi sui prezzi vecchi (IS netto -17k su lordo +3k); il tribunale giudica con costi corretti, MT5 e solo prova di implementazione (`ea_factory/PILOTA1_RISULTATI_2026-12-01.md`).

### GoldenArtu - breakout giornaliero dopo compressione (`mql5/Experts/GoldenArtu.mq5`, v1.04)

- **Filosofia:** dopo un giorno COMPRESSO (poca volatilita) l'oro tende a rompere un livello vicino: si piazzano due ordini stop, uno per lato, e si prende la rottura, senza tenere nulla la notte. Un solo trade al giorno. Edge specifico dell'oro: non si trasferisce al forex (0/10 coppie) ne agli indici (Nasdaq, S&P, Dow, Euro Stoxx; `MOTORE_BREAKOUT_*`).
- **Ingresso:** a ogni nuovo giorno (D1): si opera solo se il range di ieri e < 0,8 x ATR(14) giornaliero (`InpCompressMax`). Si cerca l'ultimo pivot alto e l'ultimo pivot basso confermati (forza 3 = 3 barre per lato, entro gli ultimi 60 giorni). Si piazzano Buy Stop sul pivot alto e Sell Stop sul pivot basso (OCO: quando uno scatta, l'altro viene cancellato). Se il prezzo e gia oltre il livello (gap) entra a mercato.
- **Stop loss:** 1 x ATR dal prezzo di ingresso reale (SL e TP vengono riallineati al prezzo di fill effettivo).
- **Take profit:** 3R = 3 x la distanza dello stop.
- **Uscita a tempo:** chiude tutto e cancella gli ordini alle 23:50 server (o 10 minuti prima della fine della sessione del simbolo, il piu presto); il venerdi chiude alle 20:30 e non entra piu dopo le 19:30 (v1.03: caso 11/07/2025 risolto). Mai posizioni la notte o nel weekend.
- **Lotto:** `InpLotMode` 0 = fisso `InpLots` (0,10), 1 = % dell'equity sullo stop (OrderCalcProfit).
- **Magic / commento:** 974311; `GoldenArtu Buy` / `GoldenArtu Sell`. Preset `mql5/Presets/GoldenArtu_XAUUSD_ref.set`.
- **Misure:** simulatore FTMO (oro M1 2004-26, 346 op, ~15/anno): PF IS 2,04 / OOS 1,70 / HO 2,39, t 4,6, 20 anni su 23 positivi, long e short positivi; tester BCM v1.03 a tick reali (XAUUSD 10/07/2024-01/11/2026, 0,10 lotti): 30 operazioni PF 2,38 +3.259 DD 1.854, 1 minuto 2,41, rapporto 0,99, 0 operazioni oltre il venerdi; senza i 3 migliori PF 1,25. Regimi (`ALLINEA_PF_RIPESATI_*`): ostili PF 1,90 su 154 op, ribasso 2,18, 21/23 anni +. Slippage: SENSIBILE (PF 2,03 -> 1,51 col medio misurato -> 1,06 stress).
- **Limiti:** tick solo 30 operazioni; 2025 pesa il 73% del netto; slippage reale degli ingressi stop; stop/target dipendono dall'ATR.

**Come rifare il backtest.** `report/RIGA_GOLDENARTU.txt` (script `backtest_pipeline/righe/TESTER_GOLDENARTU.ps1`): XAUUSD H1, 10/07/2024-01/11/2026, deposito 100.000 EUR, A = tick reali (Model 4), B = 1 minuto (Model 1). Cancelli: >= 25 operazioni, PF tick >= 1,20, rapporto tick/1 minuto >= 0,75, 0 operazioni oltre il venerdi. Criteri: `report/BREAKOUT_COMP_EA_CRITERI_2026-11-30.md`. Python: `backtest_runner/simulatore/motore_breakout_d1_v2*.py`.

### ClauBigben - RSI pullback sul GBPUSD (`mql5/Experts/ClauBigben.mq5`, generato dalla EA Factory)

- **Filosofia:** mean reversion nel verso del trend: compra i ritracciamenti profondi (RSI molto basso) quando il trend D1 e rialzista e vende i rimbalzi eccessivi quando e ribassista. Candidato B per decisione di Claudio (rango casuale 98 contro 98,6 richiesto: il tribunale dice SCARTA per 0,6 punti).
- **Ingresso:** su H4, a candela chiusa: RSI(14) < 30 -> BUY, RSI(14) > 70 -> SELL (`Eaf_SigRsi`), solo se la chiusura D1 e dalla parte giusta della EMA 200 D1 (sopra per i long, sotto per gli short). Filtro orario: nessun ingresso sulla candela H4 delle 12:00 server (maschera 16773119). Long e short, nessun rientro, nessuna attesa dopo l'uscita.
- **Stop loss:** 2 x ATR(14) H4, fisico.
- **Take profit:** 1R (uguale alla distanza dello stop).
- **Uscita a tempo:** dopo 18 barre H4 (3 giorni) la posizione viene chiusa a mercato (`InpTimeBars`).
- **Lotto e protezioni:** PropFirm Shield (`ea_factory/mql5/Include/EAF/PropFirmShield.mqh`): rischio `InpShRiskPct` del saldo per operazione (0,5-0,9%), DD giornaliero interno 4%, totale 8%, tetto richieste/giorno 1.500, chiusura del venerdi dall'ora `InpShFridayCloseHr` (20 su FTMO, 19 su BCM). Magic 976302, commento `ClauBigben`.
- **Misure:** simulatore corretto (dopo il bug del lookahead D1, `M5_EA_GBPUSD_RISULTATI`): IS 1,26 / OOS 1,40 / HO 1,33, costi x2 1,26, plateau 94%; tester MT5 (`M6_EA_TESTER_RISULTATI`): IS 171 op PF 1,26, OOS 136 / 1,46, HO 56 / 1,40, tick 07/2024-11/2026 38 op PF 1,19; 15 operazioni/anno; per regime: rialzo 1,31 (39 op), ribasso 1,46 (66), laterale 1,32 (244), 16/21 anni +. Correlazione con Zoe/Artu/Goldichi ~0. Con la chiusura del venerdi PF 1,26/1,28/1,50 (R -28%).
- **Limiti:** cella scelta a posteriori fra molte (contatore 88 prove), i 3 anni peggiori sono in IS, swap forex non modellato, tick appena sopra 1,15.

**Come rifare il backtest.** Specifica `ea_factory/specs/EAF_RSIPB_GBPUSD_H.json` (generatore `ea_factory/mql5_generator.py`); simulatore veloce `ea_factory/fastsim.py` + `ea_factory/tribunale.py`; riga di prova nel tester `report/RIGA_EAF_RUN_m6_gbpusd_h.txt` (GBPUSD H4, 1 minuto IS/OOS/HO + tick 2024-26). ATTENZIONE: nel tester BCM il filtro EMA su TF diverso (D1) dal TF dell'EA (H4) deve usare la chiusura D1 del giorno PRECEDENTE (bug del simulatore corretto 01/12).

### GoldichiClau - Ichimoku Tenkan/Kijun sull'oro (`mql5/Experts/GoldichiClau.mq5`, v3.12)

- **Filosofia:** trend following a media frequenza sull'oro H1 con l'incrocio delle linee Ichimoku basate su Donchian: entra nel verso del trend e lascia correre fino al segnale opposto. Solo long. Replica fedele di una strategia Pine ("Gold Ichimoku TK + ATR Exits v3"). Candidato B.
- **Ingresso:** su barra H1 CHIUSA (nessun repaint): Tenkan = Donchian(7), Kijun = Donchian(22) (medie tra massimo e minimo), Senkou A = (Tenkan+Kijun)/2, Senkou B = Donchian(44). Segnale = incrocio Tenkan sopra Kijun, valido solo se il prezzo e SOPRA la nuvola (filtro Kumo acceso). Altri filtri (ADX, espansione Bollinger, Kijun) spenti. Direzione `DIR_LONG_ONLY`.
- **Stop loss:** 1,5 x ATR(14) dall'ingresso, sempre attivo.
- **Take profit:** nessun TP fisso: `EXIT_CROSS` = esce al segnale opposto (incrocio contrario). Altre modalita (TP 2R, Kijun, chandelier) non usate (peggiori nel test).
- **Venerdi:** v3.10+: chiude alle 20:30 server del venerdi e non entra dopo le 19:30. Dalla v3.11 i default sono il profilo PROP (rischio 0,15%, magic 979101, venerdi 20:30/19:30) e fuori dal tester l'EA NON parte con la chiusura del venerdi spenta (`InpAllowNoFridayClose`).
- **Lotto:** `InpRiskPercent` del balance sulla distanza dello stop (PROP 0,15 / MEDIO 0,30 / ALTO 0,50). Guardian: `InpUsaGuardian` (fail-open nel tester). Set: `forward_demo/Ichimoku_set/Ichimoku_set_*_Venerdi.set`; magic 979101-979103, commento `GoldichiClau Buy/Sell`.
- **Misure:** replica Python IS 1,32 / OOS 1,20 / HO 1,33 (2.008 op, plateau 14/14, ingressi casuali rango 100, costi x2 1,07); tester BCM v3.00 tick 10/07/2024-01/11/2026: 197 op PF 1,53 (+37.873 su 100.000 a 0,5%), DD equity 10,65%; v3.10 con venerdi: 196 op PF 1,41, netto +25.383, 0 operazioni nel weekend; 2004-2014 ripesato PF 1,42 (854 op, 9 anni su 11 +). Regimi: ostili 1,09 su 769 op, ribasso 1,00, rialzo 1,35.
- **Limiti:** a 0,5% per operazione il DD (10,65% in 27 mesi, 23,6% in 22 anni) e fuori dal limite prop: per questo il profilo PROP e 0,15%; correlazione 0,44-0,49 con GoldenZoe (stesso oro); grosso del PF 2025 (oro in rialzo); break-even e trailing testati (0/38 celle migliorano).

**Come rifare il backtest.** `report/RIGA_ICHIMOKU_VENERDI.txt` (`backtest_pipeline/righe/TESTER_ICHIMOKU_VENERDI.ps1`, preset `mql5/Presets/Gold_Ichimoku_TK_Venerdi.set`): XAUUSD H1, tick 2024-07..2026-11, 1 minuto stessa finestra, 2015-01..2024-07, 2004-01..2015-01; criteri `report/ICHIMOKU_V310_TEST_CRITERI_2026-12-02.md`. Ripesare lo swap per i blocchi lunghi su BCM.

### 5.2 Set nostri sul motore UBS

Per questi set valgono la sezione 3 (come funziona il motore) e la sezione 2 (come si lanciano). Ogni scheda riporta la strategia, i parametri veri, le misure e il round da rilanciare. Round di riferimento comuni: **R20** (14 set oro su 7 anni 2013-2025, 1 minuto), **R23/R24** (18 set Golden PROP/MEDIO/ALTO, finestre 2013-15 e 2020-26), **R25** (Golden con hard SL e venerdi), **R37** (8 set oro D1/H1).

### GoldenCla (K035, ex MT5_A)

- **Filosofia:** breakout dei massimi e minimi significativi dell'oro: piazza ordini stop oltre i pivot e prende la rottura, con trailing dello stop e (dove attivo) break-even/trailing TP. Set di terzi (origine in parentesi) riottimizzato e provato da noi; edge dell'oro in tendenza, tutti i Golden sono lo stesso mercato (correlazione 0,4-0,6).
- **Ingresso:** modello S/R sul timeframe indicato nella tabella (TF dei pivot H1): Buy Stop sopra il pivot alto, Sell Stop sotto il pivot basso, entrambi i lati; vedi la tabella per forza dei pivot, countback, distanza minima, UpDiff/DownDiff e scadenza dei pendenti.
- **Stop loss:** stop iniziale `Exit_stop` (vedi tabella; sull'oro 1 pip = 0,01 USD, scalato dal fattore Variable Values se attivo).
- **Take profit e uscite:** `Exit_limit` come target; trailing dello stop (TrailSL), eventuale trailing TP e break-even come da tabella; il venerdi alle 20:30 BCM chiude tutto e cancella i pendenti.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / H1 / 30-14 / 20 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 25 / 5.0 / -135 / 15 |
| Scadenza pendenti (ore) / MaxTrades | 40 / 99 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 2500 / 700 pip |
| TrailSL size / start | 85 / 95 |
| TrailTP size / start | 0.0 / 0.0 |
| Break-even start / extra | 0 / 0 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0.0 / 0.0 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 1250.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.31, magic 982011, commento "GoldenCla PROP"; MEDIO: StartLots 0.61, magic 982012, commento "GoldenCla MEDIO"; ALTO: StartLots 1.04, magic 982013, commento "GoldenCla ALTO" |

File set: `forward_demo/R20_SET_NOSTRI_V3/GoldenCla_PROP.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenCla_MEDIO.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenCla_ALTO.set`.

- **Misure:** PF 3,03 su 7 anni (R20), 7/7 anni positivi; DD 0,88-0,89x l'obiettivo (R24); peggior giorno ALTO -5,52% oltre il 5%
- **Limiti:** lotto fisso, DD per lotto stabile; ALTO supera il 5% giornaliero FTMO (solo con Guardian)

**Come rifare il backtest.** XAUUSD nativo BCM, 1 minuto (Model 1), deposito 80.000 EUR, finestre A 2013.01.01-2015.12.31 e B 2020.01.01-2026.11.01, tick reali 2025.01.01-2026.11.13; motore 9.5; override della riga `Risk=0` e simbolo. Prima verificare le sessioni di XAUUSD (venerdi non vuoto). Round: R20 (set originali `UBS_R1B_SET.zip`, JOBS_R20), R23/R24 (set nostri v1/v2, `UBS_R23_SET.zip`/`UBS_R24_SET.zip`), R25 (hard SL + venerdi, `UBS_R25_SET.zip`, controlli: hard SL neutro al centesimo; KillOpen+FridayEnd 20:30 non chiude ogni sera). Parser `ubs_r24_parse.py`, `ubs_r25_parse.py`.

### GoldenMax (K033, ex MT4A)

- **Filosofia:** breakout dei massimi e minimi significativi dell'oro: piazza ordini stop oltre i pivot e prende la rottura, con trailing dello stop e (dove attivo) break-even/trailing TP. Set di terzi (origine in parentesi) riottimizzato e provato da noi; edge dell'oro in tendenza, tutti i Golden sono lo stesso mercato (correlazione 0,4-0,6).
- **Ingresso:** modello S/R sul timeframe indicato nella tabella (TF dei pivot H1): Buy Stop sopra il pivot alto, Sell Stop sotto il pivot basso, entrambi i lati; vedi la tabella per forza dei pivot, countback, distanza minima, UpDiff/DownDiff e scadenza dei pendenti.
- **Stop loss:** stop iniziale `Exit_stop` (vedi tabella; sull'oro 1 pip = 0,01 USD, scalato dal fattore Variable Values se attivo).
- **Take profit e uscite:** `Exit_limit` come target; trailing dello stop (TrailSL), eventuale trailing TP e break-even come da tabella; il venerdi alle 20:30 BCM chiude tutto e cancella i pendenti.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / H1 / 28-19 / 110 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 35.00000000 / -35.00000000 / -130.00000000 / 5.00000000 |
| Scadenza pendenti (ore) / MaxTrades | 40 / 99 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 2800.00000000 / 2900.00000000 pip |
| TrailSL size / start | 55.00000000 / 110.00000000 |
| TrailTP size / start | 0.0 / 0.0 |
| Break-even start / extra | 200.00000000 / 140.00000000 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0.0 / 0.0 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 1400.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99.00000000 |
| Profili | PROP: StartLots 0.21, magic 982021, commento "GoldenMax PROP"; MEDIO: StartLots 0.44, magic 982022, commento "GoldenMax MEDIO"; ALTO: StartLots 0.74, magic 982023, commento "GoldenMax ALTO" |

File set: `forward_demo/R20_SET_NOSTRI_V3/GoldenMax_PROP.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenMax_MEDIO.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenMax_ALTO.set`.

- **Misure:** PF 3,00 (R20), 7/7 anni; DD 0,94-1,01x (R24); ALTO peggior giorno -4,55/-6,96%
- **Limiti:** lotto fisso; ALTO oltre il 5% giornaliero; ha break-even attivo (start 200 / extra 140)

**Come rifare il backtest.** XAUUSD nativo BCM, 1 minuto (Model 1), deposito 80.000 EUR, finestre A 2013.01.01-2015.12.31 e B 2020.01.01-2026.11.01, tick reali 2025.01.01-2026.11.13; motore 9.5; override della riga `Risk=0` e simbolo. Prima verificare le sessioni di XAUUSD (venerdi non vuoto). Round: R20 (set originali `UBS_R1B_SET.zip`, JOBS_R20), R23/R24 (set nostri v1/v2, `UBS_R23_SET.zip`/`UBS_R24_SET.zip`), R25 (hard SL + venerdi, `UBS_R25_SET.zip`, controlli: hard SL neutro al centesimo; KillOpen+FridayEnd 20:30 non chiude ogni sera). Parser `ubs_r24_parse.py`, `ubs_r25_parse.py`.

### GoldenTommy (K064, ex strategy4 H4)

- **Filosofia:** breakout dei massimi e minimi significativi dell'oro: piazza ordini stop oltre i pivot e prende la rottura, con trailing dello stop e (dove attivo) break-even/trailing TP. Set di terzi (origine in parentesi) riottimizzato e provato da noi; edge dell'oro in tendenza, tutti i Golden sono lo stesso mercato (correlazione 0,4-0,6).
- **Ingresso:** modello S/R sul timeframe indicato nella tabella (TF dei pivot H4): Buy Stop sopra il pivot alto, Sell Stop sotto il pivot basso, entrambi i lati; vedi la tabella per forza dei pivot, countback, distanza minima, UpDiff/DownDiff e scadenza dei pendenti.
- **Stop loss:** stop iniziale `Exit_stop` (vedi tabella; sull'oro 1 pip = 0,01 USD, scalato dal fattore Variable Values se attivo).
- **Take profit e uscite:** `Exit_limit` come target; trailing dello stop (TrailSL), eventuale trailing TP e break-even come da tabella; il venerdi alle 20:30 BCM chiude tutto e cancella i pendenti.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H4 / H1 / 12-8 / 90 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 1050 / -40 / -100 / 130 |
| Scadenza pendenti (ore) / MaxTrades | 192 / 99 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 800 / 4900 pip |
| TrailSL size / start | 1300 / 1450 |
| TrailTP size / start | 200 / 1400 |
| Break-even start / extra | 500 / 200 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0.0 / 1600 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 500.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.37, magic 982031, commento "GoldenTommy PROP"; MEDIO: StartLots 0.74, magic 982032, commento "GoldenTommy MEDIO"; ALTO: StartLots 1.23, magic 982033, commento "GoldenTommy ALTO" |

File set: `forward_demo/R20_SET_NOSTRI_V3/GoldenTommy_PROP.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenTommy_MEDIO.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenTommy_ALTO.set`.

- **Misure:** PF 2,09 (R20), 7/7; weekend residui nelle festivita (5)
- **Limiti:** lotto scala col prezzo (0,88x); fonte di fallimenti nelle coppie (giorno peggiore 6,2%)

**Come rifare il backtest.** XAUUSD nativo BCM, 1 minuto (Model 1), deposito 80.000 EUR, finestre A 2013.01.01-2015.12.31 e B 2020.01.01-2026.11.01, tick reali 2025.01.01-2026.11.13; motore 9.5; override della riga `Risk=0` e simbolo. Prima verificare le sessioni di XAUUSD (venerdi non vuoto). Round: R20 (set originali `UBS_R1B_SET.zip`, JOBS_R20), R23/R24 (set nostri v1/v2, `UBS_R23_SET.zip`/`UBS_R24_SET.zip`), R25 (hard SL + venerdi, `UBS_R25_SET.zip`, controlli: hard SL neutro al centesimo; KillOpen+FridayEnd 20:30 non chiude ogni sera). Parser `ubs_r24_parse.py`, `ubs_r25_parse.py`.

### GoldenLory (K030, ex basa)

- **Filosofia:** breakout dei massimi e minimi significativi dell'oro: piazza ordini stop oltre i pivot e prende la rottura, con trailing dello stop e (dove attivo) break-even/trailing TP. Set di terzi (origine in parentesi) riottimizzato e provato da noi; edge dell'oro in tendenza, tutti i Golden sono lo stesso mercato (correlazione 0,4-0,6).
- **Ingresso:** modello S/R sul timeframe indicato nella tabella (TF dei pivot H1): Buy Stop sopra il pivot alto, Sell Stop sotto il pivot basso, entrambi i lati; vedi la tabella per forza dei pivot, countback, distanza minima, UpDiff/DownDiff e scadenza dei pendenti.
- **Stop loss:** stop iniziale `Exit_stop` (vedi tabella; sull'oro 1 pip = 0,01 USD, scalato dal fattore Variable Values se attivo).
- **Take profit e uscite:** `Exit_limit` come target; trailing dello stop (TrailSL), eventuale trailing TP e break-even come da tabella; il venerdi alle 20:30 BCM chiude tutto e cancella i pendenti.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / M5 / 33-27 / 245 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 480 / 125 / -200 / 10 |
| Scadenza pendenti (ore) / MaxTrades | 90 / 3 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 3100 / 3050 pip |
| TrailSL size / start | 1000 / 1050 |
| TrailTP size / start | 1950 / 750 |
| Break-even start / extra | 320 / 140 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 4300 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 1550.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.13, magic 982041, commento "GoldenLory PROP"; MEDIO: StartLots 0.27, magic 982042, commento "GoldenLory MEDIO"; ALTO: StartLots 0.45, magic 982043, commento "GoldenLory ALTO" |

File set: `forward_demo/R20_SET_NOSTRI_V3/GoldenLory_PROP.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenLory_MEDIO.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenLory_ALTO.set`.

- **Misure:** PF 1,75 (R20), 7/7; 0 weekend (R25)
- **Limiti:** lotto scala col prezzo (fattore 0,53); DD per lotto instabile fra periodi

**Come rifare il backtest.** XAUUSD nativo BCM, 1 minuto (Model 1), deposito 80.000 EUR, finestre A 2013.01.01-2015.12.31 e B 2020.01.01-2026.11.01, tick reali 2025.01.01-2026.11.13; motore 9.5; override della riga `Risk=0` e simbolo. Prima verificare le sessioni di XAUUSD (venerdi non vuoto). Round: R20 (set originali `UBS_R1B_SET.zip`, JOBS_R20), R23/R24 (set nostri v1/v2, `UBS_R23_SET.zip`/`UBS_R24_SET.zip`), R25 (hard SL + venerdi, `UBS_R25_SET.zip`, controlli: hard SL neutro al centesimo; KillOpen+FridayEnd 20:30 non chiude ogni sera). Parser `ubs_r24_parse.py`, `ubs_r25_parse.py`.

### GoldenNiky (K015, ex Till H4)

- **Filosofia:** breakout dei massimi e minimi significativi dell'oro: piazza ordini stop oltre i pivot e prende la rottura, con trailing dello stop e (dove attivo) break-even/trailing TP. Set di terzi (origine in parentesi) riottimizzato e provato da noi; edge dell'oro in tendenza, tutti i Golden sono lo stesso mercato (correlazione 0,4-0,6).
- **Ingresso:** modello S/R sul timeframe indicato nella tabella (TF dei pivot H4): Buy Stop sopra il pivot alto, Sell Stop sotto il pivot basso, entrambi i lati; vedi la tabella per forza dei pivot, countback, distanza minima, UpDiff/DownDiff e scadenza dei pendenti.
- **Stop loss:** stop iniziale `Exit_stop` (vedi tabella; sull'oro 1 pip = 0,01 USD, scalato dal fattore Variable Values se attivo).
- **Take profit e uscite:** `Exit_limit` come target; trailing dello stop (TrailSL), eventuale trailing TP e break-even come da tabella; il venerdi alle 20:30 BCM chiude tutto e cancella i pendenti.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H4 / H1 / 15-6 / 252 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 400 / -160 / -90 / 500 |
| Scadenza pendenti (ore) / MaxTrades | 351 / 10 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 5000 / 2500 pip |
| TrailSL size / start | 2000 / 1200 |
| TrailTP size / start | 500 / 400 |
| Break-even start / extra | 450 / 475 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 57 / 0 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 2500.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.14, magic 982051, commento "GoldenNiky PROP"; MEDIO: StartLots 0.28, magic 982052, commento "GoldenNiky MEDIO"; ALTO: StartLots 0.48, magic 982053, commento "GoldenNiky ALTO" |

File set: `forward_demo/R20_SET_NOSTRI_V3/GoldenNiky_PROP.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenNiky_MEDIO.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenNiky_ALTO.set`.

- **Misure:** PF 1,62 (R20), 7/7; 0 weekend (R25)
- **Limiti:** con weekend ammesso 7,3% fallite nel test challenge

**Come rifare il backtest.** XAUUSD nativo BCM, 1 minuto (Model 1), deposito 80.000 EUR, finestre A 2013.01.01-2015.12.31 e B 2020.01.01-2026.11.01, tick reali 2025.01.01-2026.11.13; motore 9.5; override della riga `Risk=0` e simbolo. Prima verificare le sessioni di XAUUSD (venerdi non vuoto). Round: R20 (set originali `UBS_R1B_SET.zip`, JOBS_R20), R23/R24 (set nostri v1/v2, `UBS_R23_SET.zip`/`UBS_R24_SET.zip`), R25 (hard SL + venerdi, `UBS_R25_SET.zip`, controlli: hard SL neutro al centesimo; KillOpen+FridayEnd 20:30 non chiude ogni sera). Parser `ubs_r24_parse.py`, `ubs_r25_parse.py`.

### GoldenEmily (K014, ex Till H1)

- **Filosofia:** breakout dei massimi e minimi significativi dell'oro: piazza ordini stop oltre i pivot e prende la rottura, con trailing dello stop e (dove attivo) break-even/trailing TP. Set di terzi (origine in parentesi) riottimizzato e provato da noi; edge dell'oro in tendenza, tutti i Golden sono lo stesso mercato (correlazione 0,4-0,6).
- **Ingresso:** modello S/R sul timeframe indicato nella tabella (TF dei pivot H1): Buy Stop sopra il pivot alto, Sell Stop sotto il pivot basso, entrambi i lati; vedi la tabella per forza dei pivot, countback, distanza minima, UpDiff/DownDiff e scadenza dei pendenti.
- **Stop loss:** stop iniziale `Exit_stop` (vedi tabella; sull'oro 1 pip = 0,01 USD, scalato dal fattore Variable Values se attivo).
- **Take profit e uscite:** `Exit_limit` come target; trailing dello stop (TrailSL), eventuale trailing TP e break-even come da tabella; il venerdi alle 20:30 BCM chiude tutto e cancella i pendenti.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / H1 / 38-21 / 229 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 550 / -120 / -120 / 225 |
| Scadenza pendenti (ore) / MaxTrades | 55 / 99 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 4500 / 1600 pip |
| TrailSL size / start | 500 / 900 |
| TrailTP size / start | 225 / 800 |
| Break-even start / extra | 300 / 90 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0.0 / 3135 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 2250.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.2, magic 982061, commento "GoldenEmily PROP"; MEDIO: StartLots 0.41, magic 982062, commento "GoldenEmily MEDIO"; ALTO: StartLots 0.68, magic 982063, commento "GoldenEmily ALTO" |

File set: `forward_demo/R20_SET_NOSTRI_V3/GoldenEmily_PROP.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenEmily_MEDIO.set`, `forward_demo/R20_SET_NOSTRI_V3/GoldenEmily_ALTO.set`.

- **Misure:** PF 1,60 (R20); R25 MEDIO 2020-26 704 op PF 2,00 +49.396; tick PF 2,65 con trailing TP attivo, DD equity 4,85% contro 11,17% senza (R70)
- **Limiti:** SLIPPAGE: nel reale ingressi stop +7,94 USD/oncia il 09/12; degrada col medio misurato (PF 2,65 -> 1,27 a tick); il trailing TP chiude ~20% delle operazioni in piccola perdita (e voluto)

**Come rifare il backtest.** XAUUSD nativo BCM, 1 minuto (Model 1), deposito 80.000 EUR, finestre A 2013.01.01-2015.12.31 e B 2020.01.01-2026.11.01, tick reali 2025.01.01-2026.11.13; motore 9.5; override della riga `Risk=0` e simbolo. Prima verificare le sessioni di XAUUSD (venerdi non vuoto). Round: R20 (set originali `UBS_R1B_SET.zip`, JOBS_R20), R23/R24 (set nostri v1/v2, `UBS_R23_SET.zip`/`UBS_R24_SET.zip`), R25 (hard SL + venerdi, `UBS_R25_SET.zip`, controlli: hard SL neutro al centesimo; KillOpen+FridayEnd 20:30 non chiude ogni sera). Parser `ubs_r24_parse.py`, `ubs_r25_parse.py`.

### ArtuGolden (ex GoldNewA, kp_goldnew_a)

- **Filosofia:** set di terzi riconosciuto e provato da noi (XAUUSD D1): breakout dei pivot dell'oro con trailing; varianti +-20% di robustezza passate (non unicita). Stesso mercato di tutte le gambe oro.
- **Ingresso:** modello S/R: ordini stop oltre i pivot sul timeframe della tabella; vedi parametri per forza, countback, distanze, UpDiff/DownDiff.
- **Stop loss:** `Exit_stop` dalla tabella (pip del set, oro 0,01 USD, scalato dal fattore Variable Values).
- **Take profit e uscite:** `Exit_limit` come target, trailing SL / trailing TP / break-even come in tabella; venerdi 20:30 BCM chiude tutto.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | D1 / H1 / 2-2 / 20 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 80 / 20 / 0 / 1 |
| Scadenza pendenti (ore) / MaxTrades | 10 / 1 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 4250 / 4800 pip |
| TrailSL size / start | 700 / 200 |
| TrailTP size / start | 200 / 300 |
| Break-even start / extra | 800 / 400 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 1000 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 6400.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.23, magic 992011, commento "ArtùGolden PROP"; MEDIO: StartLots 0.46, magic 992012, commento "ArtùGolden MEDIO"; ALTO: StartLots 0.77, magic 992013, commento "ArtùGolden ALTO" |

File set: `forward_demo/R37_SET_NOSTRI/ArtuGolden_PROP.set`, `forward_demo/R37_SET_NOSTRI/ArtuGolden_MEDIO.set`, `forward_demo/R37_SET_NOSTRI/ArtuGolden_ALTO.set`.

- **Misure:** R35A 6/6 varianti utilizzabili; R37 passa i cancelli; tick PF 2,18 (73 op); ritardo 1000 ms PF 2,09 (R90: robusto); degrada con slippage medio (scenario B)
- **Limiti:** il COMMENTO porta l'accento (`ArtuGolden` con u accentata) ma i nomi file sono ASCII; magic 992011-13

**Come rifare il backtest.** R37 (`report/UBS_R37_CRITERI_2026-12-07.md`, jobs `JOBS_R37.csv`, `UBS_R37_SET.zip`, parser `ubs_r37_parse.py`): per ogni set PROP/MEDIO/ALTO x A 2013-15 e B 2020-26 a 1 minuto (set con venerdi), MEDIO solo hard SL (_H) x A,B, MEDIO a tick 2025-26 (deposito 80.000, XAUUSD nativo). Cancelli: DD 0,8-1,2x gli obiettivi, PF MEDIO >= 1,15 in A e B, 0 weekend salvo festivi, tick >= 1,15. Nei file dello zip i nomi sono quelli di prova (GoldNewA, ZairexC...). Risultato `report/UBS_R37_RISULTATI_2026-12-09.md`.

### ZoeGoldie (ex GoldNewC, kp_goldnew_c)

- **Filosofia:** set di terzi riconosciuto e provato da noi (XAUUSD D1): breakout dei pivot dell'oro con trailing; varianti +-20% di robustezza passate (non unicita). Stesso mercato di tutte le gambe oro.
- **Ingresso:** modello S/R: ordini stop oltre i pivot sul timeframe della tabella; vedi parametri per forza, countback, distanze, UpDiff/DownDiff.
- **Stop loss:** `Exit_stop` dalla tabella (pip del set, oro 0,01 USD, scalato dal fattore Variable Values).
- **Take profit e uscite:** `Exit_limit` come target, trailing SL / trailing TP / break-even come in tabella; venerdi 20:30 BCM chiude tutto.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | D1 / H1 / 2-2 / 250 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 90 / 20 / 40 / 1 |
| Scadenza pendenti (ore) / MaxTrades | 205 / 1 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 1150 / 1300 pip |
| TrailSL size / start | 750 / 250 |
| TrailTP size / start | 150 / 1000 |
| Break-even start / extra | 0 / 300 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 1000 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 1700.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.19, magic 992021, commento "ZoeGoldie PROP"; MEDIO: StartLots 0.38, magic 992022, commento "ZoeGoldie MEDIO"; ALTO: StartLots 0.64, magic 992023, commento "ZoeGoldie ALTO" |

File set: `forward_demo/R37_SET_NOSTRI/ZoeGoldie_PROP.set`, `forward_demo/R37_SET_NOSTRI/ZoeGoldie_MEDIO.set`, `forward_demo/R37_SET_NOSTRI/ZoeGoldie_ALTO.set`.

- **Misure:** R35C 6/6 (R37 passa)
- **Limiti:** magic 992021-23

**Come rifare il backtest.** R37 (`report/UBS_R37_CRITERI_2026-12-07.md`, jobs `JOBS_R37.csv`, `UBS_R37_SET.zip`, parser `ubs_r37_parse.py`): per ogni set PROP/MEDIO/ALTO x A 2013-15 e B 2020-26 a 1 minuto (set con venerdi), MEDIO solo hard SL (_H) x A,B, MEDIO a tick 2025-26 (deposito 80.000, XAUUSD nativo). Cancelli: DD 0,8-1,2x gli obiettivi, PF MEDIO >= 1,15 in A e B, 0 weekend salvo festivi, tick >= 1,15. Nei file dello zip i nomi sono quelli di prova (GoldNewA, ZairexC...). Risultato `report/UBS_R37_RISULTATI_2026-12-09.md`.

### StefyGold (ex NdreH, set TMGM)

- **Filosofia:** set di terzi riconosciuto e provato da noi (XAUUSD H1): breakout dei pivot dell'oro con trailing; varianti +-20% di robustezza passate (non unicita). Stesso mercato di tutte le gambe oro.
- **Ingresso:** modello S/R: ordini stop oltre i pivot sul timeframe della tabella; vedi parametri per forza, countback, distanze, UpDiff/DownDiff.
- **Stop loss:** `Exit_stop` dalla tabella (pip del set, oro 0,01 USD, scalato dal fattore Variable Values).
- **Take profit e uscite:** `Exit_limit` come target, trailing SL / trailing TP / break-even come in tabella; venerdi 20:30 BCM chiude tutto.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / M5 / 22-24 / 145 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 70 / -130 / -200 / 60 |
| Scadenza pendenti (ore) / MaxTrades | 30 / 2 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 7300 / 950 pip |
| TrailSL size / start | 400 / 250 |
| TrailTP size / start | 350 / 1650 |
| Break-even start / extra | 390 / 710 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 4000 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 10950.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.23, magic 992031, commento "StefyGold PROP"; MEDIO: StartLots 0.45, magic 992032, commento "StefyGold MEDIO"; ALTO: StartLots 0.75, magic 992033, commento "StefyGold ALTO" |

File set: `forward_demo/R37_SET_NOSTRI/StefyGold_PROP.set`, `forward_demo/R37_SET_NOSTRI/StefyGold_MEDIO.set`, `forward_demo/R37_SET_NOSTRI/StefyGold_ALTO.set`.

- **Misure:** R35A 6/6; R37 passa; tick 2,53 (202 op) -> 1,25 con lo slippage reale sottratto; nel reale PROP apriva 0,05 lotti per un errore del set (Risk=999: corretto a Risk=0, lotto fisso 0,23)
- **Limiti:** degrada molto con lo slippage medio (1 minuto PF 0,37); magic 992031-33

**Come rifare il backtest.** R37 (`report/UBS_R37_CRITERI_2026-12-07.md`, jobs `JOBS_R37.csv`, `UBS_R37_SET.zip`, parser `ubs_r37_parse.py`): per ogni set PROP/MEDIO/ALTO x A 2013-15 e B 2020-26 a 1 minuto (set con venerdi), MEDIO solo hard SL (_H) x A,B, MEDIO a tick 2025-26 (deposito 80.000, XAUUSD nativo). Cancelli: DD 0,8-1,2x gli obiettivi, PF MEDIO >= 1,15 in A e B, 0 weekend salvo festivi, tick >= 1,15. Nei file dello zip i nomi sono quelli di prova (GoldNewA, ZairexC...). Risultato `report/UBS_R37_RISULTATI_2026-12-09.md`.

### GoldHarbor (ex LiveportD)

- **Filosofia:** set di terzi riconosciuto e provato da noi (XAUUSD D1): breakout dei pivot dell'oro con trailing; varianti +-20% di robustezza passate (non unicita). Stesso mercato di tutte le gambe oro.
- **Ingresso:** modello S/R: ordini stop oltre i pivot sul timeframe della tabella; vedi parametri per forza, countback, distanze, UpDiff/DownDiff.
- **Stop loss:** `Exit_stop` dalla tabella (pip del set, oro 0,01 USD, scalato dal fattore Variable Values).
- **Take profit e uscite:** `Exit_limit` come target, trailing SL / trailing TP / break-even come in tabella; venerdi 20:30 BCM chiude tutto.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | D1 / H1 / 4-2 / 240 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 900 / -250 / -130 / 680 |
| Scadenza pendenti (ore) / MaxTrades | 48 / 3 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 1300 / 1700 pip |
| TrailSL size / start | 800 / 500 |
| TrailTP size / start | 0.0 / 0.0 |
| Break-even start / extra | 0 / 0 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 34.5 / 0.0 / 47 / D1 |
| Hard SL oltre lo stop virtuale | 1950.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.23, magic 992041, commento "GoldHarbor PROP"; MEDIO: StartLots 0.45, magic 992042, commento "GoldHarbor MEDIO"; ALTO: StartLots 0.76, magic 992043, commento "GoldHarbor ALTO" |

File set: `forward_demo/R37_SET_NOSTRI/GoldHarbor_PROP.set`, `forward_demo/R37_SET_NOSTRI/GoldHarbor_MEDIO.set`, `forward_demo/R37_SET_NOSTRI/GoldHarbor_ALTO.set`.

- **Misure:** R37 passa (R35A non lo promuoveva: 2/6)
- **Limiti:** magic 992041-43

**Come rifare il backtest.** R37 (`report/UBS_R37_CRITERI_2026-12-07.md`, jobs `JOBS_R37.csv`, `UBS_R37_SET.zip`, parser `ubs_r37_parse.py`): per ogni set PROP/MEDIO/ALTO x A 2013-15 e B 2020-26 a 1 minuto (set con venerdi), MEDIO solo hard SL (_H) x A,B, MEDIO a tick 2025-26 (deposito 80.000, XAUUSD nativo). Cancelli: DD 0,8-1,2x gli obiettivi, PF MEDIO >= 1,15 in A e B, 0 weekend salvo festivi, tick >= 1,15. Nei file dello zip i nomi sono quelli di prova (GoldNewA, ZairexC...). Risultato `report/UBS_R37_RISULTATI_2026-12-09.md`.

### MaxGold (ex GoldReap06, kp_goldreaper_8006)

- **Filosofia:** set di terzi riconosciuto e provato da noi (XAUUSD H1): breakout dei pivot dell'oro con trailing; varianti +-20% di robustezza passate (non unicita). Stesso mercato di tutte le gambe oro.
- **Ingresso:** modello S/R: ordini stop oltre i pivot sul timeframe della tabella; vedi parametri per forza, countback, distanze, UpDiff/DownDiff.
- **Stop loss:** `Exit_stop` dalla tabella (pip del set, oro 0,01 USD, scalato dal fattore Variable Values).
- **Take profit e uscite:** `Exit_limit` come target, trailing SL / trailing TP / break-even come in tabella; venerdi 20:30 BCM chiude tutto.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / M5 / 26-24 / 140 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 120 / -115 / -145 / 55 |
| Scadenza pendenti (ore) / MaxTrades | 20 / 3 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 10100 / 800 pip |
| TrailSL size / start | 500 / 1200 |
| TrailTP size / start | 350 / 1950 |
| Break-even start / extra | 330 / 80 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 2400 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 15150.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.10, magic 992051, commento "MaxGold PROP"; MEDIO: StartLots 0.20, magic 992052, commento "MaxGold MEDIO"; ALTO: StartLots 0.33, magic 992053, commento "MaxGold ALTO" |

File set: `forward_demo/R37_SET_NOSTRI/MaxGold_PROP.set`, `forward_demo/R37_SET_NOSTRI/MaxGold_MEDIO.set`, `forward_demo/R37_SET_NOSTRI/MaxGold_ALTO.set`.

- **Misure:** R35A 5/6; R37 passa
- **Limiti:** degrada con lo slippage; corr. 0,60 mensile con LoryXau; magic 992051-53

**Come rifare il backtest.** R37 (`report/UBS_R37_CRITERI_2026-12-07.md`, jobs `JOBS_R37.csv`, `UBS_R37_SET.zip`, parser `ubs_r37_parse.py`): per ogni set PROP/MEDIO/ALTO x A 2013-15 e B 2020-26 a 1 minuto (set con venerdi), MEDIO solo hard SL (_H) x A,B, MEDIO a tick 2025-26 (deposito 80.000, XAUUSD nativo). Cancelli: DD 0,8-1,2x gli obiettivi, PF MEDIO >= 1,15 in A e B, 0 weekend salvo festivi, tick >= 1,15. Nei file dello zip i nomi sono quelli di prova (GoldNewA, ZairexC...). Risultato `report/UBS_R37_RISULTATI_2026-12-09.md`.

### ClauOro (ex ZairexC, longterm_O)

- **Filosofia:** set di terzi riconosciuto e provato da noi (XAUUSD D1): breakout dei pivot dell'oro con trailing; varianti +-20% di robustezza passate (non unicita). Stesso mercato di tutte le gambe oro.
- **Ingresso:** modello S/R: ordini stop oltre i pivot sul timeframe della tabella; vedi parametri per forza, countback, distanze, UpDiff/DownDiff.
- **Stop loss:** `Exit_stop` dalla tabella (pip del set, oro 0,01 USD, scalato dal fattore Variable Values).
- **Take profit e uscite:** `Exit_limit` come target, trailing SL / trailing TP / break-even come in tabella; venerdi 20:30 BCM chiude tutto.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | D1 / H1 / 3-2 / 180 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 250 / -300 / -210 / 30 |
| Scadenza pendenti (ore) / MaxTrades | 24 / 3 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 1776.98 / 1697.28 pip |
| TrailSL size / start | 486.57 / 723.73 |
| TrailTP size / start | 311.15 / 1240.69 |
| Break-even start / extra | 651.35 / 57.88 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 39.5 / 0.0 / 50 / D1 |
| Hard SL oltre lo stop virtuale | 2650.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.13, magic 992061, commento "ClauOro PROP"; MEDIO: StartLots 0.27, magic 992062, commento "ClauOro MEDIO"; ALTO: StartLots 0.45, magic 992063, commento "ClauOro ALTO" |

File set: `forward_demo/R37_SET_NOSTRI/ClauOro_PROP.set`, `forward_demo/R37_SET_NOSTRI/ClauOro_MEDIO.set`, `forward_demo/R37_SET_NOSTRI/ClauOro_ALTO.set`.

- **Misure:** R35B 6/6; tick 1,91; ritardo 1000 ms PF 1,91 (R90)
- **Limiti:** degrada con lo slippage; magic 992061-63

**Come rifare il backtest.** R37 (`report/UBS_R37_CRITERI_2026-12-07.md`, jobs `JOBS_R37.csv`, `UBS_R37_SET.zip`, parser `ubs_r37_parse.py`): per ogni set PROP/MEDIO/ALTO x A 2013-15 e B 2020-26 a 1 minuto (set con venerdi), MEDIO solo hard SL (_H) x A,B, MEDIO a tick 2025-26 (deposito 80.000, XAUUSD nativo). Cancelli: DD 0,8-1,2x gli obiettivi, PF MEDIO >= 1,15 in A e B, 0 weekend salvo festivi, tick >= 1,15. Nei file dello zip i nomi sono quelli di prova (GoldNewA, ZairexC...). Risultato `report/UBS_R37_RISULTATI_2026-12-09.md`.

### EmilyXau (ex longterm_O, set del pacchetto community)

- **Filosofia:** breakout dei pivot dell'oro H1 con trailing; set del pacchetto community riottimizzato in robustezza (R57 varianti +-20% promosse 4/6).
- **Ingresso:** modello S/R, ordini stop oltre i pivot H1 (tabella).
- **Stop loss:** `Exit_stop` dalla tabella, oro 0,01 USD per pip.
- **Take profit e uscite:** target `Exit_limit`, trailing SL / TP, break-even come in tabella; venerdi 20:30 BCM.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / M15 / 25-23 / 150 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 20 / -60 / -145 / 90 |
| Scadenza pendenti (ore) / MaxTrades | 80 / 3 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 4156.58 / 1720.59 pip |
| TrailSL size / start | 236.66 / 732.95 |
| TrailTP size / start | 1297.51 / 354.79 |
| Break-even start / extra | 64.13 / 5.30 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0.0 / 0.0 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 6250.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.10, magic 993021, commento "EmilyXau PROP"; MEDIO: StartLots 0.20, magic 993022, commento "EmilyXau MEDIO"; ALTO: StartLots 0.34, magic 993023, commento "EmilyXau ALTO" |

File set: `forward_demo/R57_SET_NOSTRI/EmilyXau_PROP.set`, `forward_demo/R57_SET_NOSTRI/EmilyXau_MEDIO.set`, `forward_demo/R57_SET_NOSTRI/EmilyXau_ALTO.set`.

- **Misure:** R58 passa tutti i cancelli: DD 0,73x l'obiettivo in B / 0,40x in A, PF MEDIO A 1,66 / B 2,67, tick 4,29 su 199 op (al netto dei soli costi del tester), ALTO peggior giorno -3,99%; il venerdi costa PF -22% in B. Con lo slippage misurato DEGRADA (PF 2,71 -> 0,58 -> 0,16 a 1 minuto; a tick PF 1,12 MEDIO).
- **Limiti:** non e in flotta: il verdetto dipende dallo slippage vero a prezzi di oro piu bassi, mai misurato; magic 993021-23

**Come rifare il backtest.** R58 (`report/UBS_R58_CRITERI_2026-12-14.md`, jobs `JOBS_R58.csv`, `UBS_R58_SET.zip`, parser `ubs_r58_parse.py`): 18 passate, PROP/MEDIO/ALTO_F x A 2013-15 e B 2020-26 (1 minuto), MEDIO_H x A,B, MEDIO a tick 2025-01..2026-11-13, deposito 80.000. Per LoryXau le leve: R59 (`JOBS_R59.csv`).

### LoryXau (ex G50561, set del pacchetto community; categoria B)

- **Filosofia:** breakout dei pivot dell'oro H1 con trailing; set del pacchetto community riottimizzato in robustezza (R57 varianti +-20% promosse 4/6).
- **Ingresso:** modello S/R, ordini stop oltre i pivot H1 (tabella).
- **Stop loss:** `Exit_stop` dalla tabella, oro 0,01 USD per pip.
- **Take profit e uscite:** target `Exit_limit`, trailing SL / TP, break-even come in tabella; venerdi 20:30 BCM.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / M15 / 36-19 / 137 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 134.9 / -60 / -100 / 42.9 |
| Scadenza pendenti (ore) / MaxTrades | 26 / 3 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 3446 / 761.3 pip |
| TrailSL size / start | 386.3 / 338.2 |
| TrailTP size / start | 195.1 / 1482.7 |
| Break-even start / extra | 253.9 / 42.4 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0.0 / 2029 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 5150.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.15, magic 993011, commento "LoryXau PROP"; MEDIO: StartLots 0.29, magic 993012, commento "LoryXau MEDIO"; ALTO: StartLots 0.49, magic 993013, commento "LoryXau ALTO" |

File set: `forward_demo/R57_SET_NOSTRI/LoryXau_PROP.set`, `forward_demo/R57_SET_NOSTRI/LoryXau_MEDIO.set`, `forward_demo/R57_SET_NOSTRI/LoryXau_ALTO.set`.

- **Misure:** R58: DD 0,81x in A / 0,52x in B, tick 1,82 su 177 op, B 2020-26 PF 1,95 ma A 2013-15 1,13 (sotto 1,15 per 0,02: NON passa i cancelli; decisione di Claudio 14/12 = candidato in osservazione, nessuna soglia modificata); R59: 0/20 leve (non migliorabile).
- **Limiti:** corr. mensile 0,60 con MaxGold; nel 2013-15 (oro in calo) guadagna poco (+2.579 su 80.000 in 3 anni); magic 993011-13

**Come rifare il backtest.** R58 (`report/UBS_R58_CRITERI_2026-12-14.md`, jobs `JOBS_R58.csv`, `UBS_R58_SET.zip`, parser `ubs_r58_parse.py`): 18 passate, PROP/MEDIO/ALTO_F x A 2013-15 e B 2020-26 (1 minuto), MEDIO_H x A,B, MEDIO a tick 2025-01..2026-11-13, deposito 80.000. Per LoryXau le leve: R59 (`JOBS_R59.csv`).

### GinoLeoPro (ex goldtradepro_a_9001, set di Wim)

- **Filosofia:** breakout dei pivot dell'oro D1 (set tipo "Gold Trade Pro" di Wim): pochi trade (durata non misurata separatamente per questo set).
- **Ingresso:** S/R su D1, ordini stop oltre i pivot (tabella); `KillPending` determina se i pendenti restano nel weekend.
- **Stop loss:** `Exit_stop` 1300 pip dell'oro (con fattore Variable Values).
- **Take profit e uscite:** target `Exit_limit`, trailing SL; venerdi 20:30 BCM.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | D1 / H1 / 4-2 / 160 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 150 / -140 / -290 / 680 |
| Scadenza pendenti (ore) / MaxTrades | 408 / 1 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 1300 / 1700 pip |
| TrailSL size / start | 800 / 500 |
| TrailTP size / start | 0 / 0 |
| Break-even start / extra | 0 / 0 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 1800 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 1950 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.31, magic 989011, commento "GinoLeoPro PROP"; MEDIO: StartLots 0.62, magic 989012, commento "GinoLeoPro MEDIO"; ALTO: StartLots 1.03, magic 989013, commento "GinoLeoPro ALTO" |

File set: `forward_demo/GTP_SET_NOSTRI/GinoLeoPro_PROP.set`, `forward_demo/GTP_SET_NOSTRI/GinoLeoPro_MEDIO.set`, `forward_demo/GTP_SET_NOSTRI/GinoLeoPro_ALTO.set`.

- **Misure:** R38: PASSA (lotto fisso, DD 0,9-1,06x l'obiettivo, PF 2,0-2,4, solo festivo 31/12). Ritardo 1000 ms PF 2,44 (R90: robusto). R79: con `KillPending=true` PF 2,09 -> 1,89 nel 2020-26 e DD x1,44, 0 pendenti nel weekend; nel repo e `true`.
- **Limiti:** stessa famiglia oro D1 di Wim (set di terzi, in campione); i set originali con `KillPending=false` lasciano pendenti nel weekend; magic 989011-13 (Pro) e 989021-23 (Rush).

**Come rifare il backtest.** R38 (`report/UBS_R38_CRITERI_2026-12-07.md`, `UBS_R38_SET.zip`, jobs `JOBS_R38.csv`; 3 profili x 2013/2018/2020/2025 a 1 minuto e tick 2025-26), R79 per `KillPending` (`JOBS_R79.csv`).

### GinoLeoRush (ex goldtradepro_a v7)

- **Filosofia:** breakout dei pivot dell'oro D1 (set tipo "Gold Trade Pro" di Wim): pochi trade (durata non misurata separatamente per questo set).
- **Ingresso:** S/R su D1, ordini stop oltre i pivot (tabella); `KillPending` determina se i pendenti restano nel weekend.
- **Stop loss:** `Exit_stop` 1300 pip dell'oro (con fattore Variable Values).
- **Take profit e uscite:** target `Exit_limit`, trailing SL; venerdi 20:30 BCM.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | XAUUSD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | D1 / H1 / 4-2 / 160 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 150 / -140 / -290 / 680 |
| Scadenza pendenti (ore) / MaxTrades | 408 / 3 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 1300 / 1700 pip |
| TrailSL size / start | 800 / 500 |
| TrailTP size / start | 0.0 / 0.0 |
| Break-even start / extra | 0 / 0 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 26 / 0.0 / 53 / D1 |
| Hard SL oltre lo stop virtuale | 1950 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.14, magic 989021, commento "GinoLeoRush PROP"; MEDIO: StartLots 0.27, magic 989022, commento "GinoLeoRush MEDIO"; ALTO: StartLots 0.45, magic 989023, commento "GinoLeoRush ALTO" |

File set: `forward_demo/GTP_SET_NOSTRI/GinoLeoRush_PROP.set`, `forward_demo/GTP_SET_NOSTRI/GinoLeoRush_MEDIO.set`, `forward_demo/GTP_SET_NOSTRI/GinoLeoRush_ALTO.set`.

- **Misure:** R38: PASSA come Pro; ritardo 1000 ms PF 2,14 (R90).
- **Limiti:** stessa famiglia oro D1 di Wim (set di terzi, in campione); i set originali con `KillPending=false` lasciano pendenti nel weekend; magic 989011-13 (Pro) e 989021-23 (Rush).

**Come rifare il backtest.** R38 (`report/UBS_R38_CRITERI_2026-12-07.md`, `UBS_R38_SET.zip`, jobs `JOBS_R38.csv`; 3 profili x 2013/2018/2020/2025 a 1 minuto e tick 2025-26), R79 per `KillPending` (`JOBS_R79.csv`).

### YenZoe (ex hangsan_JPYc, set community) - USDJPY D1

- **Filosofia:** unica gamba non oro e non indice sempre in flotta: breakout giornaliero sul cambio dollaro-yen, scorrelato dalle gambe oro (rho -0,20..+0,07 con le gambe oro; fino a -0,59 nel 2025-26 per regime). Solo ~4% delle operazioni attraversa il weekend (misurato in R27).
- **Ingresso:** modello S/R su D1: pendenti stop oltre i pivot giornalieri (forza 18-3, countback 180); vedi tabella.
- **Stop loss:** `Exit_stop` 1200 con fattore ATR (ATRDefault 37,5, ATR period 58 su D1): la distanza si allarga/stringe con la volatilita.
- **Take profit e uscite:** `Exit_limit` 1800, trailing SL (size 750 start 600); venerdi 20:30 BCM (21:30 nei file FTMO). Nessun break-even, nessun trailing TP.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | USDJPY |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | D1 / H1 / 18-3 / 180 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 900 / -130 / -30 / 980 |
| Scadenza pendenti (ore) / MaxTrades | 408 / 99 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 1200 / 1800 pip |
| TrailSL size / start | 750 / 600 |
| TrailTP size / start | 0.0 / 0.0 |
| Break-even start / extra | 0 / 0 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 37.5 / 0.0 / 58 / D1 |
| Hard SL oltre lo stop virtuale | 600.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 0.04, magic 983011, commento "YenZoe PROP"; MEDIO: StartLots 0.09, magic 983012, commento "YenZoe MEDIO"; ALTO: StartLots 0.15, magic 983013, commento "YenZoe ALTO" |

File set: `forward_demo/HANGSAN_SET_NOSTRI/YenZoe_PROP.set`, `forward_demo/HANGSAN_SET_NOSTRI/YenZoe_MEDIO.set`, `forward_demo/HANGSAN_SET_NOSTRI/YenZoe_ALTO.set`.

- **Misure:** R27: set nostri con hard SL e venerdi 20:30: A 2013-19 PF 1,83 (124 op), B 2020-26 PF 2,10 (131 op), DD su 80.000 PROP 3,61/2,10%, MEDIO 8,15/4,74%, ALTO 13,58/7,89%, peggior giorno ALTO -2,35%, 0 posizioni nel weekend; tick 2025-26 PF 2,14-2,21 su 35 op; R28 orari FTMO (19:30/21:30 BCM) identici; hold-out 2005-12 PF 1,37 (R22d); ribasso 2008+2010 PF 1,16 su 49 op (R86). Il PF cala verso il presente (mediane 2,05 / 1,74 / 1,58 tick). Ritardo di esecuzione: insensibile (R82); slippage: sensibile nella riesecuzione, ma lo slippage dell'USDJPY e ASSUNTO, non misurato.
- **Limiti:** set di terzi non fuori campione; le varianti +-20% sono UN edge (corr. 0,79-0,88); simbolo e tick size USDJPY su FTMO da verificare; DD per anno e per periodo cambia con il prezzo; decisione di Claudio: EA nostro della flotta.

**Come rifare il backtest.** R27 (`report/UBS_R27_CRITERI_2026-12-06.md`, `UBS_R27_SET.zip`, jobs `JOBS_R27.csv`, parser `ubs_r27_parse.py`): USDJPY nativo BCM D1, 1 minuto A 2013-2019 e B 2020-2026, tick 2025-26 e 2022-24 (non misurabile su BCM: tick USDJPY solo dal 05/07/2024), deposito 80.000. R28 per l'orario del venerdi, R86 per i regimi (USDJPY 2008, 2010). I file nello zip si chiamano `HangsanJPY_*` (storico).

### DowCla (ex US30_VOL_M15_g, variante V5) - Dow Jones M15, volatility breakout

- **Filosofia:** cavalca i movimenti anomali del Dow: quando una candela M15 e molto piu grande dell'ATR (x1,9) entra nella stessa direzione. Operazioni brevissime (durata mediana ~0,3 ore, chiuse in 5-20 minuti dal trailing). Scorrelato dall'oro (correlazione ~0,0-0,15); ha il rischio maggiore della flotta (giorno peggiore storico 28/06/2022).
- **Ingresso:** modello VOLATILITY (`Run_Strategy=2`): timeframe M15 (`VolTimeframe` 15), candele 1 (VolCandles), ATR period 32 calcolato su H1, deviation factor 1,9, candela minima 12.000 pip. Quando scatta entra nella direzione del movimento (tipo di ordine non verificato; i campi ST1_* presenti nel set sono ereditati e non e accertato che valgano per questo modello).
- **Stop loss:** `Exit_stop` 60.000 pip (scalato col prezzo: DefaultValue 30.000) = circa 576 punti sul Dow a ~50.000: nei report del tester gli ordini hanno gia SL e TP (~576 punti); hard SL 60.000 = 90.000 = nessuno (identico al centesimo). Stop piu stretti a 300-500 punti peggiorano molto il PF (in punti da 4,4 a 1,9).
- **Take profit e uscite:** `Exit_limit` 44.000, trailing SL (size 3.500 start 2.000), trailing TP (size 60.000 start 64.000); venerdi 20:30 BCM (21:30 FTMO).

- **Lotto reale:** StartLots 4 (MEDIO) ma il lotto vero e ~0,75-0,8 x StartLots e scala col prezzo del Dow. Su FTMO (`US30.cash`, contratto 1 come nei test) si usa lo stesso StartLots; il 25/12/2026 e stato portato a 3 (R101: stesse operazioni, netto 0,75x, DD 0,73-0,74x, peggior giorno 2,83 -> 2,09%).

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | U30USD |
| Run_Strategy | 2 = Volatility breakout |
| Volatilita: timeframe / candele / ATR / fattore / minSize | M15 / 1 / ATR 32 su H1 / x1.9 / 12000 pip |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 60000 / 44000 pip |
| TrailSL size / start | 3500 / 2000 |
| TrailTP size / start | 60000 / 64000 |
| Break-even start / extra | 0 / 0 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 30000 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 60000.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 2.5, magic 984011, commento "DowCla PROP"; MEDIO: StartLots 4, magic 984012, commento "DowCla MEDIO"; ALTO: StartLots 5, magic 984013, commento "DowCla ALTO" |

File set: `forward_demo/DOWCLA_SET/DowCla_PROP.set`, `forward_demo/DOWCLA_SET/DowCla_MEDIO.set`, `forward_demo/DOWCLA_SET/DowCla_ALTO.set`.

- **Misure:** R29 (set nostri, US30F_T 1 minuto 2020-01..2026-11 e tick U30USD_T 2025-26): MEDIO venerdi + hard SL 60.000: PF 2,76 (senza venerdi 3,41), DD su 80.000 PROP 4,17% / MEDIO 6,79% / ALTO 8,43%, peggior giorno 1,71 / 2,83 / 3,50%, tick MEDIO PF 2,00-2,33 su 103 op; R14: il set originale `g` regge anche sul feed FTMO 2020-26 (PF 3,18, 329 op, 7/7 anni +); ribasso: 2022 PF 0,82 (30 op), episodi >= 10% PF 2,75 (97 op). Ritardo di esecuzione: UN trade (21/01/2025 02:00) cambia da -54 a -2.262 se il ritardo supera 100-250 ms: DowCla e il piu sensibile alla latenza (R82/R83).
- **Limiti:** set di terzi in campione (IS di Wim 2020-23); correlazione con NasLory/ScalpTommy/DowMax: stesso mercato, giorno peggiore insieme misurato (-2,23% i tre Dow MEDIO, -2,86% con i due Nasdaq e il resto); le varianti +-20% sono una sola famiglia.

**Come rifare il backtest.** R29 (`report/UBS_R29_CRITERI_2026-12-06.md`, `UBS_R29_SET.zip`, jobs `JOBS_R29.csv`, parser `ubs_r29_parse.py`/`ubs_r29_analisi.py`): simbolo `US30F_T` (Dow FTMO 2020-26 importato in ora BCM) per il 1 minuto e `U30USD_T` per i tick (clone con tick size 0,01), deposito 80.000, override `Risk=0` e ForceSymbol. R101 per StartLots 3.

### ScalpTommy (ex US30_1H_Scalp_D, variante V5) - Dow Jones H1

- **Filosofia:** scalping sui livelli del Dow su H1: entra sulle rotture dei pivot ma con stop corto (2.263 pip) e target lungo (16.935), cosi poche vincite grosse e tante piccole perdite; 11-29% delle operazioni dura meno di 2 minuti. Edge piccolo ma robusto nei ribassi (PF 1,31-2,65 in ogni episodio).
- **Ingresso:** modello S/R sul timeframe H1: pendenti stop oltre i pivot H1 (forza 26/11, countback 155, UpDiff 1.454 / DownDiff -329).
- **Stop loss:** `Exit_stop` 2.263 (scalato col prezzo del Dow); hard SL 3.395 (1,5x).
- **Take profit e uscite:** `Exit_limit` 16.935; trailing SL (size 6.067 start 10.000); break-even SPENTO (R78/R80: il break-even taglia i vincenti, 0 valori migliorativi, il 2000 e un picco stretto: nessuna adozione); venerdi 20:30 BCM.

- **Lotto reale:** lotto che scala col prezzo (0,63-0,90 x StartLots a seconda del periodo); v2 dei lotti x1,45 (3,9 / 7,8 / 13,0).

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | U30USD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / M15 / 26-11 / 155 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 263 / 1454 / -329 / 460 |
| Scadenza pendenti (ore) / MaxTrades | 10 / 1 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 2263 / 16935 pip |
| TrailSL size / start | 6067 / 10000 |
| TrailTP size / start | 0 / 0 |
| Break-even start / extra | 0 / 0 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 30000 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 3395.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 3.9, magic 994011, commento "ScalpTommy PROP"; MEDIO: StartLots 7.8, magic 994012, commento "ScalpTommy MEDIO"; ALTO: StartLots 13, magic 994013, commento "ScalpTommy ALTO" |

File set: `forward_demo/SCALPTOMMY_SET_V2/ScalpTommy_PROP.set`, `forward_demo/SCALPTOMMY_SET_V2/ScalpTommy_MEDIO.set`, `forward_demo/SCALPTOMMY_SET_V2/ScalpTommy_ALTO.set`.

- **Misure:** R61 (varianti nostre, V5 scelta con regola scritta dopo i risultati), R62/R63 (set nostri nel tester): W1 `US30F_T` 2020-23 PF 1,34, W2 2024-26.11 PF 1,46, tick `U30USD_T` 2025-26 PF 1,47-1,48 su 273 op; DD su 80.000 v2 0,98x gli obiettivi nel 2020-23 e 0,78-0,83x dopo; peggior giorno chiuso ALTO -1,34%; weekend solo festivi; insensibile a ritardo e slippage (R82, scenario B PF 1,19-1,37). Correlazione con DowCla/NasLory <= 0,23.
- **Limiti:** PF 1,2-1,4 = edge piccolo; 9-22% operazioni < 2 minuti (vietate dalle prop con regola dei 2 minuti, ad es. Upcomers); set di terzi; DowCla, ScalpTommy e DowMax sono tutti su US30.

**Come rifare il backtest.** R62 (`report/UBS_R62_CRITERI_2026-12-14.md`, jobs `JOBS_R62.csv`) e R63 (v2, `UBS_R63_SET.zip`, jobs `JOBS_R63.csv`, parser `ubs_r63_parse.py`): `US30F_T` 1 minuto W1 2020-01..2023-12 e W2 2024-01..2026-11, tick `U30USD_T` 2025-01..2026-11, deposito 80.000; controllo hard SL neutro e venerdi 20:30 (F) / 21:30 (F21).

### DowMax (ex UBS-US30-D1-IU03_Short-1, variante V1) - Dow Jones D1, SOLO SHORT

- **Filosofia:** vende le rotture al ribasso del Dow su D1: solo short, poche operazioni (~30 in 23 mesi), tiene in giornata (nessuna posizione a cavallo del sabato nei test). Scorrelato dal DowCla (mensile 0,04) ma perde nei ribassi lunghi (2022 PF 0,65, Q4 2018 0,52): meno robusto dei Dow vicini.
- **Ingresso:** modello S/R su D1 (`ST1_Timeframe` D1): solo Sell Stop sotto il pivot basso (`AllowBuyTrades=false`); forza 1-5, countback 19, distanza minima 4.370, DownDiff -1.186.
- **Stop loss:** `Exit_stop` 38.658 (scalato col prezzo); hard SL 57.987 (1,5x).
- **Take profit e uscite:** `Exit_limit` 14.844; trailing SL (size 8.042 start 4.874), trailing TP (8.000 / 22.000), break-even (start 4.000 extra 2.000); venerdi 20:30 BCM.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | U30USD |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | D1 / H1 / 1-5 / 19 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 4370 / -673 / -1186 / 200 |
| Scadenza pendenti (ore) / MaxTrades | 181 / 99 |
| Lati | Buy false / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 38658 / 14844 pip |
| TrailSL size / start | 8042 / 4874 |
| TrailTP size / start | 8000 / 22000 |
| Break-even start / extra | 4000 / 2000 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 30000 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 57987.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 3.09, magic 996011, commento "DowMax PROP"; MEDIO: StartLots 6.18, magic 996012, commento "DowMax MEDIO"; ALTO: StartLots 10.3, magic 996013, commento "DowMax ALTO" |

File set: `forward_demo/DOWMAX_SET_V2/DowMax_PROP.set`, `forward_demo/DOWMAX_SET_V2/DowMax_MEDIO.set`, `forward_demo/DOWMAX_SET_V2/DowMax_ALTO.set`.

- **Misure:** R92 (screening), R93 (varianti: promossa 4/6), R94 e R95 (v2 lotti x1,10: 3,09 / 6,18 / 10,30): PF W1 1,67-1,68, W2 1,74, tick 2,25-2,27 su 29 op, DD su 80.000 0,92-0,94x (W1) e 0,74-0,76x (W2), peggior giorno ALTO W1 -4,68% (a 0,02 dal Guardian 4,7%); 0 posizioni nel weekend; F21 neutro.
- **Limiti:** campione piccolo (29 operazioni a tick), quasi tutto 2026, 21-28% operazioni < 2 minuti, ALTO senza margine rispetto al Guardian, ribasso lungo debole; set di terzi.

**Come rifare il backtest.** R95 (`report/UBS_R95_CRITERI_2026-12-23.md`, `UBS_R95_SET.zip`, jobs `JOBS_R95.csv`, parser `ubs_r95_parse.py`): `US30F_T` 1 minuto 2020-23 / 2024-26.11, tick `U30USD_T` 2025-26, deposito 80.000; v1 provata in R94.

### NasLory (ex nas100_H1_L) - Nasdaq H1

- **Filosofia:** breakout dei pivot del Nasdaq su H1: segue le rotture dei massimi/minimi significativi, con stop medio-largo (23.000 pip) e target 18.000. Una sola famiglia (varianti +-20% = 5/6 promosse): la scorrelazione con la flotta viene dal mercato, non dalle varianti. Regge ostili solo in parte: PF 1,56 in 2024-26, ma 2013-15 0,78 (con set in punti non scalato al prezzo).
- **Ingresso:** modello S/R H1: pendenti stop oltre i pivot H1 (forza 27/25, countback 190, distanza minima 60, UpDiff 1.640 / DownDiff -760, distanza fra ordini 1.010, scadenza 210 ore, fino a 10 operazioni).
- **Stop loss:** `Exit_stop` 23.000 (scalato col prezzo del Nasdaq: DefaultValue 30.000); hard SL 34.500 (1,5x).
- **Take profit e uscite:** `Exit_limit` 18.000; trailing SL (size 9.000 start 6.600), trailing TP (11.600 / 11.500), break-even (start 9.500 extra 2.500); NFP filter acceso; venerdi 20:30 BCM.

- **Lotto reale:** lotto che scala col PREZZO (8,6 a ottobre 2024 -> 5,7 a novembre 2026 con StartLots 4,2 nel set v1): v2 dei lotti 2,1 / 4,2 / 7,0 (-25%). Su FTMO `US100.cash` contratto 1: lotti come nel tester.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | USTEC |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / M15 / 27-25 / 190 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 60 / 1640 / -760 / 1010 |
| Scadenza pendenti (ore) / MaxTrades | 210 / 10 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 23000 / 18000 pip |
| TrailSL size / start | 9000 / 6600 |
| TrailTP size / start | 11600 / 11500 |
| Break-even start / extra | 9500 / 2500 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 30000 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 34500.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 2.1, magic 985011, commento "NasLory PROP"; MEDIO: StartLots 4.2, magic 985012, commento "NasLory MEDIO"; ALTO: StartLots 7, magic 985013, commento "NasLory ALTO" |

File set: `forward_demo/NASLORY_SET_NOSTRI/NasLory_PROP.set`, `forward_demo/NASLORY_SET_NOSTRI/NasLory_MEDIO.set`, `forward_demo/NASLORY_SET_NOSTRI/NasLory_ALTO.set`.

- **Misure:** R32/R33 (set nostri): `NASUSD_T` 1 minuto 2024.01.01-2026.11.13: 184 op PF 1,56; tick 158 op PF 1,25-1,26; DD su 80.000 2,91 / 5,91 / 9,90% (0,97-0,99x gli obiettivi, T 2,93 / 5,94 / 9,95%); peggior giorno ALTO -3,50%; 1 weekend = Black Friday. R44 regimi (`NASUSD_F_T`, storico NY importato): 2013-15 PF 0,78 (323 op), 2018 1,27, 2020-21 1,77, 2022 1,64, 2016 1,06; slippage: robusto (PF 1,56 -> 1,47). Giorno peggiore insieme a DowCla+LoryDaq MEDIO -2,65%.
- **Limiti:** nei regimi 2013-16 perde (set in punti, spread fisso 1,80 nello storico importato: conta solo il PF); correlazione mensile con LoryDaq 0,57 e con DowCla fino a 0,64; 22 mesi di indici in rialzo; set di terzi.

**Come rifare il backtest.** R33 (`report/UBS_R33_CRITERI_2026-12-07.md`, `UBS_R33_SET.zip`, jobs `JOBS_R33.csv`): `NASUSD_T` 1 minuto W 2024-01..2026-11.13 e tick T 2025-01..2026-11.13, deposito 80.000. Regimi: R44 (`NASUSD_F_T`, `UBS_R33_SET.zip`).

### LoryDaq (ex B27 = ustec basa-2-7702) - Nasdaq H1, categoria B

- **Filosofia:** stessa idea di NasLory ma con altri pivot (forza 26/12, countback 40): breakout del Nasdaq con trailing; piu semplice, un solo edge. Decisione di Claudio 25/12: resta nella flotta come candidato B (nei test di regime perde nel 2013-16).
- **Ingresso:** modello S/R sul timeframe del grafico (H1): pendenti oltre i pivot (distanza minima 670, UpDiff -1.200, DownDiff 540, scadenza 10 ore, 2 operazioni).
- **Stop loss:** `Exit_stop` 29.000 (DefaultValue 30.000); hard SL 43.500.
- **Take profit e uscite:** `Exit_limit` 19.500; trailing SL (3.900 / 6.300), trailing TP (7.900 / 15.000), break-even (5.500 / 1.000); venerdi 20:30 BCM.

- **Lotto:** lotto che scala col prezzo (1,19x StartLots nel 2024-26, 2,25x nel 2020-23).

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | USTEC |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | TF del grafico / M15 / 26-12 / 40 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 670 / -1200 / 540 / 660 |
| Scadenza pendenti (ore) / MaxTrades | 10 / 2 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 29000 / 19500 pip |
| TrailSL size / start | 3900 / 6300 |
| TrailTP size / start | 7900 / 15000 |
| Break-even start / extra | 5500 / 1000 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0 / 30000 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 43500.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 99 |
| Profili | PROP: StartLots 1.6, magic 997011, commento "LoryDaq PROP"; MEDIO: StartLots 3.2, magic 997012, commento "LoryDaq MEDIO"; ALTO: StartLots 5.3, magic 997013, commento "LoryDaq ALTO" |

File set: `forward_demo/B27_SET_NOSTRI/LoryDaq_PROP.set`, `forward_demo/B27_SET_NOSTRI/LoryDaq_MEDIO.set`, `forward_demo/B27_SET_NOSTRI/LoryDaq_ALTO.set`.

- **Misure:** R102 (varianti 6/6 promosse), R103 (set nostri): W 2024-26 DD su 80.000 3,14 / 6,36 / 10,60%, T 3,38 / 6,87 / 11,45% (1,05-1,14x gli obiettivi), tick PF 1,55-1,57 su 231 op, peggior giorno ALTO -3,37%; R106/R107 regimi (barre sintetiche scalate): 2013-16 PF 0,56-0,99, laterale 1,06, ostili 1,18: cancello ostili NON passa (regge solo il 2022 e il 2018); in flotta e utile nella finestra 2024-26 (DD 6,86% contro 7,40% senza).
- **Limiti:** stesso mercato di NasLory (correlazione mensile 0,57); nei regimi 2013-16 perde; set di terzi, indici in rialzo; FestiviGuard con magic 997011-13 dalla v1.08.

**Come rifare il backtest.** R103 (`report/UBS_R103_CRITERI_2026-12-24.md`, `UBS_R103_SET.zip`, jobs `JOBS_R103.csv`, parser `ubs_r103_parse.py`): `NASUSD_T` W 1 minuto 2024-2026.11.13, tick T, `NASUSD_F_T` X 2020-23; regimi R106 (`NASUSD_F_T`), prova di scala R107 (`NASUSD_K55_T` ecc.).

### ZoeNikkey (ex JP225_H1_SupRes_C15, set di Ba Sa) - Nikkei 225 H1

- **Filosofia:** breakout dei pivot del Nikkei su H1: stesso motore degli altri indici; scorrelato dalla flotta (max 0,46 con GoldenMax). Stato S: set pronti, non caricati.
- **Ingresso:** modello S/R H1 (forza 18/7, countback 250, distanza minima 40.000 pip, UpDiff 2.000 / DownDiff -8.000).
- **Stop loss:** `Exit_stop` 40.000 pip = 1,21% del PREZZO (DefaultValue 33.000: 472 punti-indice a 39.000, 805 a 66.000); hard SL 1.200 su BCM (`225JPY`, point 1,0) / 120.000 su FTMO (`JP225.cash`, point 0,01): l'unita cambia con il simbolo.
- **Take profit e uscite:** `Exit_limit` 60.000; trailing SL (20.000 / 15.000); nessun break-even; venerdi 20:30 BCM / 21:30 FTMO.

- **Specifiche JP225.cash FTMO (lette a mercato aperto 11/12):** contratto 10 JPY, tick 0,01, volume 0,01-200, stops level 0, swap long -927 punti (-0,53 EUR/lotto/notte), margine 2%: stesso valore per punto del BCM `225JPY`.

| Parametro | Valore (set MEDIO) |
|---|---|
| ForceSymbol (simbolo) | 225JPY |
| Run_Strategy | 1 = S/R breakout |
| S/R: timeframe dei pivot / timing / forza L-R / countback | H1 / M5 / 18-7 / 250 |
| S/R: distanza min dal livello / UpDiff / DownDiff / distanza min fra ordini | 40000 / 2000 / -8000 / 1.0 |
| Scadenza pendenti (ore) / MaxTrades | 72 / 1 |
| Lati | Buy true / Sell true |
| Stop (Exit_stop) / Target (Exit_limit) | 40000 / 60000 pip |
| TrailSL size / start | 20000 / 15000 |
| TrailTP size / start | 0.0 / 0.0 |
| Break-even start / extra | 0.0 / 0.0 |
| Variable Values: ATRDefault / DefaultValue / ATR period / ATR TF | 0.0 / 33000.0 / 30 / D1 |
| Hard SL oltre lo stop virtuale | 1200.00000000 |
| Venerdi: FridayEnd / KillOpen / KillPending | 20:30 / true / true |
| Risk / MaxLots | 0 / 250.0 |
| Profili | PROP: StartLots 7.3, magic 986011, commento "ZoeNikkey PROP"; MEDIO: StartLots 14.6, magic 986012, commento "ZoeNikkey MEDIO"; ALTO: StartLots 24.4, magic 986013, commento "ZoeNikkey ALTO" |

File set: `forward_demo/C15_SET_NOSTRI/ZoeNikkey_PROP.set`, `forward_demo/C15_SET_NOSTRI/ZoeNikkey_MEDIO.set`, `forward_demo/C15_SET_NOSTRI/ZoeNikkey_ALTO.set`.

- **Misure:** R47 (C15: A 1 minuto 1,25 / tick 1,32), R48 (varianti 5/6), R49 (set nostri): PF A 1,25 (235 op) / T 1,38 (207 op), DD su 80.000 PROP/MEDIO/ALTO 2,65 / 5,33 / 8,94% (0,88-0,89x), peggior giorno ALTO -1,24%, 1 solo weekend = Venerdi Santo; hard SL 1.200 e 60.000 identici al centesimo. Regimi: 2025 PF 0,83 (Nikkei EXT 2021/2022 solo relativo, spread 0).
- **Limiti:** IS di Ba Sa 2021-25 (in campione), Nikkei 39.000 -> 66.000, 2025 PF 0,83; la quantita di operazioni fuori campione e piccola; costo del venerdi -12% di netto.

**Come rifare il backtest.** R49 (`report/UBS_R49_CRITERI_2026-12-11.md`, `UBS_R49_SET.zip`, jobs `JOBS_R49.csv`, parser `ubs_r49_parse.py`): `225JPY` (BCM) H1, 1 minuto 2024-01..2026-11 e tick 2025-01..2026-11, deposito 80.000; `225JPY_EXT` per 2019-22 solo relativo.

### Tesla - KiraTsla (H1), ArtuTsla (H1, commento con accento), JackTsla (H4)

- **Filosofia:** azioni Tesla sul grafico a candele: tre set UBS di terzi a scalare, scorrelati dall'oro e poco fra loro (rho mensile -0,02..0,52). KiraTsla = BK_TSLA D (volatility), ArtuTsla = TSV07 (volatility), JackTsla = SR_H4 (support/resistance H4). Chiusura giornaliera obbligatoria: senza di essa il PF e piu alto (R65) ma il 7-44% delle operazioni e notturno e non e ammesso sul funded Standard.
- **Ingresso:** Kira e Artu: `Run_Strategy=2` (volatility breakout, candele M15 monitorate: Kira 2 candele contro ATR(6) x2,3 e minimo 5.500 pip; Artu 4 candele contro ATR(2) x2,5 e minimo 11.000 pip); Jack: `Run_Strategy=1` (S/R su H4: forza 7/3, countback 30, distanza minima 18.000).
- **Stop loss e target:** Kira stop 25.000 / target 91.000 (pip scalati dal prezzo, DefaultValue 30.000); Artu 31.000 / 115.000; Jack 60.000 / 105.000. Trailing SL: Kira 38.000 start 30.500; Artu 54.000 start 8.000; Jack 27.600 start 12.600. Nessun break-even.
- **Chiusura giornaliera:** set `_S` = fine sessione 20:50 BCM (15:50 NY con ora legale USA); `_I` = 21:50 (ora solare USA); in analisi si usa la versione giusta per la data d'ingresso (US DST: 2a domenica di marzo - 1a domenica di novembre). Su FTMO il set unico chiude alle 22:50 server (= 15:50 NY tutto l'anno).
- **Lotto:** `StartLots` 10 e `MaxLots` = AZIONI fisse del profilo (Kira PROP/MEDIO/ALTO 68/136/227, Artu 54/107/179, Jack 77/154/257); nel tester serve `SYMBOL_VOLUME_MAX` alzato a 10.000 sul clone (`RIGA_SYMBOL_VOLMAX`) o il volume e troncato a 100 azioni. 1 lotto = 1 azione; margine FTMO 30% (102,05 EUR per azione).
- **Misure:** R65-R68 (`TSLAD_T`, Dukascopy, 13 punti di spread): PF Kira 1,25 / 1,46, Artu 1,45 / 1,28, Jack 1,88 / 1,55; R72 con lo spread reale FTMO mediano (0,0825%): JACK PASSA (1,76 / 1,33), Kira e Artu cadono di 0,014 e 0,002; regimi: Artu regge i tre (1,49 / 1,23 / 1,72), Kira ribasso 2022 0,82, Jack laterale 2018 0,81; slippage stimato -3/-12% (robusti); giorno peggiore insieme Jack+Artu MEDIO -1,84%.
- **Limiti:** 1 minuto non tick; set di terzi in campione; sessione FTMO 16:35-23:00 server (chiuso il resto: sul funded Standard la pausa notturna obbliga a non tenere nulla); spread reale misurato in un solo giorno; ALTO margine fino all'85% di 80.000 con i tre insieme.

File set: `forward_demo/TSLA_SET_NOSTRI/BCM_PROVA/` (S e I per PROP/MEDIO/ALTO, usati nel tester) e `forward_demo/TSLA_SET_NOSTRI/FTMO/` (versione FTMO).

**Come rifare il backtest.** R67/R68 (`UBS_R67_SET.zip`, jobs `JOBS_R67.csv` / `JOBS_R68.csv`): `TSLAD_T` (clone con volume max 10.000 e stops level 0), 1 minuto A 2021-2023 e B 2024-2026.12.14, versioni S/I, deposito 80.000; R72 con `TSLAS83_T` (spread 0,0825% proporzionale) e `TSLAS122_T` (0,1216%); regimi R86/R87 (`TSLAS83_T` 2018, laterale). Cancelli: volume = MaxLots in 100% delle operazioni, DD 0,8-1,2x gli obiettivi, PF >= 1,20 in 2021-23 e 2024-26, chiusura nello stesso giorno >= 99%.

### 5.3 EA standalone di Wim con set nostri (logica chiusa)

Reaper, Goldbot One e Phantom sono EA di Wim con piu strategie interne: il codice non e leggibile. Quello che sappiamo viene dai set (parametri di dimensionamento e filtri) e dai test. Nei set nostri cambiano solo magic, commento, il dimensionamento (`MaxAllowedDD` / `MaxRiskPerStrategy`), l'orario del venerdi e `Randomization=0`.

### ReapKiraGold (Gold Reaper, set `ReapKiraGold_MEDIO`, magic 987011-13)

- **Cosa e e cosa fa:** EA di Wim su oro H1: `TradeFrequency=2`, logica interna non nota; dimensionato da `MaxAllowedDD` (PROP 3, MEDIO 9, ALTO 15) con `Risk=1234`. Parametri noti: `FridayStopHour=19` (BCM), `PropFirmMaxDailyDD=4`, `Randomization=0`, `Virtual_expiration=1`.
- **Misure:** R38: PROP e MEDIO passano (peggior anno entro l'obiettivo), ALTO NO (peggior giorno -9,31% nel 2013, DD 14%). Il lotto NON e fisso: scala col saldo e col prezzo (lotto 0,01-0,03 a 1.409 EUR, mediana 0,02 nel 2020, un ordine 0,03 rifiutato per margine il 30/04/2020); nel conto reale e tenuto a lotto dinamico per decisione di Claudio.
- **Limiti:** DD 2,6-3x fra 2013 e 2025 (scala col prezzo); sul reale pesa piu di tutti sul DD (246/291 EUR da solo); set di terzi.

**Come rifare il backtest.** R38 (`report/UBS_R38_CRITERI_2026-12-07.md`, jobs `JOBS_R38.csv`, `UBS_R38_SET.zip`): EA `The Gold Reaper MT5` in `MQL5\Experts`, XAUUSD, deposito 80.000, 4 anni interi 2013/2018/2020/2025 a 1 minuto x PROP/MEDIO/ALTO; reale: R77 (deposito 1.409).

### MaxBotOro (Goldbot One, magic 988011-13, v3)

- **Cosa e e cosa fa:** EA di Wim a 8 strategie interne (RunStrategyA-H tutte accese) sull'oro D1; dimensionato con `Risk=3` (MaxRiskPerStrategy) e `MaxRiskPerStrategy` PROP 0,75 / MEDIO 1,40 / ALTO 2,33 (v3); NFP filter acceso (180 minuti prima, 50 dopo); `PropFirmMaxDailyDD=2`; `FridayStopHour=19` (BCM).
- **Misure:** R45/R46: MEDIO v3 passa tutti i cancelli: DD peggior anno 5,59% (0,93x il 6%), PF per anno = v2 (2,55 / 1,15 / 2,15 / 2,10 in 2013/2018/2020/2025), tick PF 1,37 su 495 op (rapporto tick/1 minuto a finestra uguale 0,90); 1 weekend nel 2018 (Black Friday). DD continuo sui 23 mesi 2025-26 7,4-8,6% (sopra il 6% obiettivo: i cancelli sono per anno solare).
- **Limiti:** set di Wim in campione; lotto che scala col prezzo (DD 2,6-3x fra 2013 e 2025); PROP/ALTO v3 non provati; il valore di rischio per strategia non si "ripara" cambiando il numero.

**Come rifare il backtest.** R45 (`UBS_R45_SET.zip`, jobs `JOBS_R45.csv`) e R46 (`UBS_R46_SET.zip`, jobs `JOBS_R46.csv`): EA `Goldbot One MT5`, XAUUSD, 80.000, 2013/2018/2020/2025 a 1 minuto + tick 2025-01..2026-11.

### TommyPhantom (Gold Phantom, magic 990011-13, v2)

- **Cosa e e cosa fa:** EA di Wim a 9 strategie manuali (RunStrat1-9 accese), `TradeFrequency=5`, dimensionato con `MaxAllowedDD` PROP 9 / MEDIO 16 / ALTO 23 (v2); NFP/IR/CPI filter accesi (100 minuti prima, 60 dopo); `PropFirmMaxDailyDD=4`.
- **Misure:** R45: DD peggior anno 1,12 / 1,18 / 1,21x gli obiettivi 3/6/10%; tick PF 2,06 su 1.236 op; R46: tick/1 minuto a finestra uguale 0,94. Peggior giorno ALTO -6,22% (non per FTMO senza Guardian).
- **Limiti:** set di Wim in campione; lotto che scala col prezzo; non in flotta ("S").

**Come rifare il backtest.** R45/R46 come per MaxBotOro: EA `The Gold Phantom`, XAUUSD, 80.000.

## 6. Percorsi e strumenti (mappa)

- Sorgenti EA nostri: `mql5/Experts/GoldenZoe_H4.mq5`, `GoldenArtu.mq5`, `ClauBigben.mq5` (usa `ea_factory/mql5/Include/EAF/*`), `GoldichiClau.mq5`; protezioni: `ABTG_FestiviGuard.mq5` (festivi), Guardian v1.18 (`mql5_patch/copia_v1_18/`), `ABTG_PausaGuardian.mqh`; specchietto di stato `ABTG/ABTG_StatusPanel.mqh`.
- Set: `forward_demo/<cartella>/` (PROP/MEDIO/ALTO + sottocartella `FTMO/` con venerdi 21:30 e simboli FTMO). Per il conto reale: `forward_demo/CONTO_REALE_P3/` (17 set `_REALE`, lotto fisso, `Risk=0`).
- Criteri e risultati di ogni round: `report/UBS_R<nnn>_CRITERI_*.md` (scritti prima) e `report/UBS_R<nnn>_RISULTATI_*.md`; indice di tutto in `CLAUDE.md` (storico lungo).
- Righe PowerShell: `report/RIGA_*.txt` (corte) e `backtest_pipeline/righe/*.ps1` (script). Regole: `.ps1` solo ASCII; nessun apostrofo non raddoppiato nelle stringhe a apici singoli; nomi di variabile PowerShell NON distinguono maiuscole (`$r` e `$R` sono la stessa variabile); mai pin di zeri; SHA256 verificato sul raw del commit.
- Python di riferimento: `ea_triage_routine/` (triage "si puo migliorare?"), `ea_factory/` (fastsim, tribunale), `backtest_runner/simulatore/` (challenge, correlazioni, regimi), `backtest_pipeline/` (parser di round).
- Challenge e simulatori di flotta: `report/CHALLENGE_*`, `report/FUNDED_*`, `report/MONTECARLO_*`, `report/CONFRONTO_*`.

## 7. Regole operative per il Claude del VPS (cosa fare e cosa NON fare)

- Sola lettura per default: non toccare ordini, EA attaccati, profili o terminali in uso. Il terminale della challenge (`C:\FTMO_P4`) e il reale (`C:\BCM_Reale`) non si chiudono ne si riavviano.
- Mai cambiare magic o commento di un set attivo; per cambiare un set vivo serve conto piatto (nessuna posizione e nessun pendente di quel magic) e conferma di Claudio.
- Mai credenziali in chat o nel repo; mai ricostruire o decompilare un `.ex5` di terzi; mai modificare una soglia dopo aver visto il risultato.
- Un tester alla volta sul PC dei backtest; terminale principale BCM chiuso; controllare prima orologio delle finestre, sessioni del simbolo e simboli clone.
- Prima di lanciare scrivere criteri e previsioni; poi leggere i report e dire quali previsioni erano giuste.
- Nessun consiglio su taglie, lotti o acquisti: decide Claudio.

## Appendice: file mancanti rilevati dal generatore

(Se questa lista non e vuota, un percorso citato nel documento non esiste nel repo: segnalarlo.)

- nessuno
