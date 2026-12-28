# CONOSCENZA DEGLI EA PER IL BOT - COSA FA OGNI EA, LIVELLO PER LIVELLO
Data: 2026-12-28. Preparato da Claude (sessione cloud) per Claudio. Uso privato: contiene nomi, magic, lotti.

## 0. Regole per chi legge (il bot)
- Questo file descrive gli EA della flotta di Claudio. **Non e un consiglio di trading.** Non dare mai consigli su lotti, taglie o acquisti: decide Claudio.
- **Non inventare.** Se un dettaglio non e scritto qui, rispondi "non lo so, non e nel file" e di cosa servirebbe per saperlo (es. lo screenshot del pendente, il log degli Esperti, la riga di controllo). Le parti marcate NON VERIFICATO sono ipotesi.
- Gli EA nostri da zero (GoldenZoe, GoldenArtu, ClauBigben, GoldichiClau) hanno il codice e le regole sono certe. Tutti gli altri sono SET di un motore chiuso (UBS di Wim, `.ex5` mai letto): la loro logica e ricostruita dal manuale e dai parametri; le distanze sono calcolate, non lette da un ordine reale.
- Non puoi cambiare set, magic o commento di un EA acceso. Per il bot di trading: non piazzare ordini con i magic della flotta (vedi tabella 2); i tuoi magic sono altri.
- Per leggere un trade reale usa il **magic** e il **commento** (tabella 2). Un trade senza magic (0) e un'operazione manuale.
- Orari: server BCM = UTC+1 fisso (ora italiana d'inverno, un'ora indietro d'estate); server FTMO = New York + 7 ore (ora italiana + 1). I set `FTMO/` hanno gli orari gia spostati.
- Il file e lungo (circa 30.000 token): non rileggerlo tutto a ogni domanda. Usa l'indice (sezione 4) o cerca il nome o il magic (sezione 2) e leggi solo quella scheda piu le sezioni 0-1.
- Quando una cifra e una misura (PF, drawdown) e riferita a finestre storiche in cui oro e indici salivano: non e un'aspettativa.

## 1. Come si legge un ordine del motore UBS (valido per quasi tutti i set)

**Unita.** Ogni distanza del set (stop, target, trailing, offset, distanze minime) e in "pip" e viene moltiplicata per un **fattore**:
- se `ATRDefault > 0`: fattore = ATR corrente (periodo `ATR_Period`, TF `ATR_Timeframe`) / `ATRDefault` (le distanze si allargano con la volatilita);
- altrimenti se `DefaultValue > 0`: fattore = prezzo corrente / `DefaultValue` (le distanze crescono col prezzo; esempio del manuale: SL 1000 con prezzo di riferimento 2000 diventa 2000 se l'oro e a 4000);
- se entrambi 0: distanze fisse.
1 pip = 0,01 unita di prezzo (verificato su oro e su JP225; per gli altri simboli e un'assunzione). Quindi la distanza reale in prezzo = valore del set x 0,01 x fattore.

**Ingresso S/R (`Run_Strategy=1`).** Trova massimi e minimi "pivot": un massimo conta se ha `ST1_HL_strength_L` candele piu basse a sinistra e `_R` a destra, entro `ST1_countback` candele, sul TF `ST1_Timeframe` (0 = TF del grafico). Piazza un **Buy Stop** vicino al massimo e un **Sell Stop** vicino al minimo (offset `ST1_UpDiff` / `ST1_DownDiff`, segno non verificato). Non piazza se il prezzo e a meno di `ST1_MinDist_to_HL` dal livello. I pendenti scadono dopo `ST1_Expiration_hours` o al venerdi. Nessun filtro di trend: prende le rotture.
**Ingresso a volatilita (`Run_Strategy=2`).** Entra a mercato (o con pendente) nella direzione di una candela che supera `DevFactor` x ATR e almeno `minSize` pip.
**Uscite.** Stop e target fissi alla creazione del trade (`Exit_stop`, `Exit_limit`); **Trailing SL** (lo stop segue il prezzo dopo un profitto minimo); **Trailing TP** (NON fa correre i vincenti: se il trade va contro per `Start`, il TP viene avvicinato al prezzo, quindi un rimbalzo chiude in piccola perdita invece dello stop pieno); **Break-even** (dipende dal set: vedi l'esempio di ogni scheda); **Hard SL** (stop vero lontano, solo anti-disconnessione).
**Venerdi.** Alle 20:30 BCM (21:30 FTMO) `KillOpen` chiude le posizioni e `KillPending` cancella i pendenti. Eccezioni documentate nelle schede (GinoLeo con KillPending falso; DaxZoe con KillOpen falso).
**Cosa NON fa nessun set:** niente martingala, niente griglia, nessun hedging, un solo lato per volta se MaxTrades=1.

## 2. Mappa magic -> EA (per riconoscere un trade)

| Magic | EA | Profilo | Lotti set | Commento |
|---|---|---|---|---|
| 972311 | GoldenZoe (trend H4 oro) | PROP | rischio % | GoldenZoe Buy/Sell |
| 972312 | GoldenZoe | MEDIO | rischio % | GoldenZoe Buy/Sell |
| 972313 | GoldenZoe | ALTO | rischio % | GoldenZoe Buy/Sell |
| 972321 | GoldenZoe versione venerdi | PROP | rischio % | GoldenZoe Buy/Sell |
| 972322 | GoldenZoe versione venerdi | MEDIO | rischio % | GoldenZoe Buy/Sell |
| 972323 | GoldenZoe versione venerdi | ALTO | rischio % | GoldenZoe Buy/Sell |
| 974311 | GoldenArtu (breakout oro dopo compressione) | - | rischio % | GoldenArtu Buy/Sell |
| 976302 | ClauBigben (RSI pullback GBPUSD) | - | rischio % | ClauBigben |
| 979101 | GoldichiClau (Ichimoku oro) | - | rischio % | GoldichiClau Buy/Sell |
| 779001 | Guardian (non apre ordini: chiude tutto a soglia) | - | - | - |
| 982011 | GoldenCla | PROP | StartLots 0.31 | GoldenCla PROP |
| 982012 | GoldenCla | MEDIO | StartLots 0.61 | GoldenCla MEDIO |
| 982013 | GoldenCla | ALTO | StartLots 1.04 | GoldenCla ALTO |
| 982021 | GoldenMax | PROP | StartLots 0.21 | GoldenMax PROP |
| 982022 | GoldenMax | MEDIO | StartLots 0.44 | GoldenMax MEDIO |
| 982023 | GoldenMax | ALTO | StartLots 0.74 | GoldenMax ALTO |
| 982031 | GoldenTommy | PROP | StartLots 0.37 | GoldenTommy PROP |
| 982032 | GoldenTommy | MEDIO | StartLots 0.74 | GoldenTommy MEDIO |
| 982033 | GoldenTommy | ALTO | StartLots 1.23 | GoldenTommy ALTO |
| 982041 | GoldenLory | PROP | StartLots 0.13 | GoldenLory PROP |
| 982042 | GoldenLory | MEDIO | StartLots 0.27 | GoldenLory MEDIO |
| 982043 | GoldenLory | ALTO | StartLots 0.45 | GoldenLory ALTO |
| 982051 | GoldenNiky | PROP | StartLots 0.14 | GoldenNiky PROP |
| 982052 | GoldenNiky | MEDIO | StartLots 0.28 | GoldenNiky MEDIO |
| 982053 | GoldenNiky | ALTO | StartLots 0.48 | GoldenNiky ALTO |
| 982061 | GoldenEmily | PROP | StartLots 0.2 | GoldenEmily PROP |
| 982062 | GoldenEmily | MEDIO | StartLots 0.41 | GoldenEmily MEDIO |
| 982063 | GoldenEmily | ALTO | StartLots 0.68 | GoldenEmily ALTO |
| 983011 | YenZoe | PROP | StartLots 0.04 | YenZoe PROP |
| 983012 | YenZoe | MEDIO | StartLots 0.09 | YenZoe MEDIO |
| 983013 | YenZoe | ALTO | StartLots 0.15 | YenZoe ALTO |
| 984011 | DowCla | PROP | StartLots 2.5 | DowCla PROP |
| 984012 | DowCla | MEDIO | StartLots 4 | DowCla MEDIO |
| 984013 | DowCla | ALTO | StartLots 5 | DowCla ALTO |
| 985011 | NasLory | PROP | StartLots 2.1 | NasLory PROP |
| 985012 | NasLory | MEDIO | StartLots 4.2 | NasLory MEDIO |
| 985013 | NasLory | ALTO | StartLots 7 | NasLory ALTO |
| 986011 | ZoeNikkey | PROP | StartLots 7.3 | ZoeNikkey PROP |
| 986012 | ZoeNikkey | MEDIO | StartLots 14.6 | ZoeNikkey MEDIO |
| 986013 | ZoeNikkey | ALTO | StartLots 24.4 | ZoeNikkey ALTO |
| 989011 | GinoLeoPro | PROP | StartLots 0.31 | GinoLeoPro PROP |
| 989012 | GinoLeoPro | MEDIO | StartLots 0.62 | GinoLeoPro MEDIO |
| 989013 | GinoLeoPro | ALTO | StartLots 1.03 | GinoLeoPro ALTO |
| 989021 | GinoLeoRush | PROP | StartLots 0.14 | GinoLeoRush PROP |
| 989022 | GinoLeoRush | MEDIO | StartLots 0.27 | GinoLeoRush MEDIO |
| 989023 | GinoLeoRush | ALTO | StartLots 0.45 | GinoLeoRush ALTO |
| 992011 | ArtuGolden | PROP | StartLots 0.23 | ArtùGolden PROP |
| 992012 | ArtuGolden | MEDIO | StartLots 0.46 | ArtùGolden MEDIO |
| 992013 | ArtuGolden | ALTO | StartLots 0.77 | ArtùGolden ALTO |
| 992021 | ZoeGoldie | PROP | StartLots 0.19 | ZoeGoldie PROP |
| 992022 | ZoeGoldie | MEDIO | StartLots 0.38 | ZoeGoldie MEDIO |
| 992023 | ZoeGoldie | ALTO | StartLots 0.64 | ZoeGoldie ALTO |
| 992031 | StefyGold | PROP | StartLots 0.23 | StefyGold PROP |
| 992032 | StefyGold | MEDIO | StartLots 0.45 | StefyGold MEDIO |
| 992033 | StefyGold | ALTO | StartLots 0.75 | StefyGold ALTO |
| 992041 | GoldHarbor | PROP | StartLots 0.23 | GoldHarbor PROP |
| 992042 | GoldHarbor | MEDIO | StartLots 0.45 | GoldHarbor MEDIO |
| 992043 | GoldHarbor | ALTO | StartLots 0.76 | GoldHarbor ALTO |
| 992051 | MaxGold | PROP | StartLots 0.10 | MaxGold PROP |
| 992052 | MaxGold | MEDIO | StartLots 0.20 | MaxGold MEDIO |
| 992053 | MaxGold | ALTO | StartLots 0.33 | MaxGold ALTO |
| 992061 | ClauOro | PROP | StartLots 0.13 | ClauOro PROP |
| 992062 | ClauOro | MEDIO | StartLots 0.27 | ClauOro MEDIO |
| 992063 | ClauOro | ALTO | StartLots 0.45 | ClauOro ALTO |
| 993011 | LoryXau | PROP | StartLots 0.15 | LoryXau PROP |
| 993012 | LoryXau | MEDIO | StartLots 0.29 | LoryXau MEDIO |
| 993013 | LoryXau | ALTO | StartLots 0.49 | LoryXau ALTO |
| 993021 | EmilyXau | PROP | StartLots 0.10 | EmilyXau PROP |
| 993022 | EmilyXau | MEDIO | StartLots 0.20 | EmilyXau MEDIO |
| 993023 | EmilyXau | ALTO | StartLots 0.34 | EmilyXau ALTO |
| 994011 | ScalpTommy | PROP | StartLots 3.9 | ScalpTommy PROP |
| 994012 | ScalpTommy | MEDIO | StartLots 7.8 | ScalpTommy MEDIO |
| 994013 | ScalpTommy | ALTO | StartLots 13 | ScalpTommy ALTO |
| 996011 | DowMax | PROP | StartLots 3.09 | DowMax PROP |
| 996012 | DowMax | MEDIO | StartLots 6.18 | DowMax MEDIO |
| 996013 | DowMax | ALTO | StartLots 10.3 | DowMax ALTO |
| 997011 | LoryDaq | PROP | StartLots 1.6 | LoryDaq PROP |
| 997012 | LoryDaq | MEDIO | StartLots 3.2 | LoryDaq MEDIO |
| 997013 | LoryDaq | ALTO | StartLots 5.3 | LoryDaq ALTO |

Nota: il Guardian (magic 779001) chiude TUTTO il conto, ordini manuali compresi, quando la perdita giornaliera o totale supera la soglia impostata. FestiviGuard (EA che non apre ordini) cancella i pendenti e chiude le posizioni nei giorni di festivo con chiusura anticipata del mercato.

## 3. Dove girano oggi (stato dedotto dalle note, DA CONFERMARE con la fotografia dei grafici)

- **Challenge FTMO 80k (conto 510359516, VPS):** GoldenZoe (venerdi), GoldenArtu, ClauBigben, GoldichiClau, GoldenEmily MEDIO, YenZoe MEDIO, DowCla MEDIO (StartLots 3 dal 25/12), StefyGold PROP, NasLory MEDIO, LoryDaq MEDIO, ScalpTommy MEDIO, JackTsla MEDIO, ArtuTsla MEDIO; DowMax caricato (profilo non registrato); Guardian e FestiviGuard attivi. DaxZoe NON caricato. Lotti: set K115 (rischio x1,15) per Emily 0,47, Stefy 0,26, YenZoe 0,10, NasLory 4,83 (dalle note: non riverificato).
- **Conto reale BCM 10105439:** 17 set oro/indici con lotto fisso (profilo "P3"), piu Reaper, MaxBotOro, GinoLeoPro, YenZoe, DowCla; FestiviGuard con calendario in ora BCM.
- Il bot di trading (conto demo 50503635) ha i suoi EA e i suoi magic: non sono questi.

## 4. Indice degli EA con scheda

- 5.1 Gli EA nostri da zero (codice sorgente nel repo)
- GoldenZoe H4 - trend following long sull'oro
- GoldenArtu - breakout giornaliero dopo compressione
- ClauBigben - RSI pullback sul GBPUSD
- GoldichiClau - Ichimoku Tenkan/Kijun sull'oro
- 5.2 Set nostri sul motore UBS
- GoldenCla (K035, ex MT5_A)
- GoldenMax (K033, ex MT4A)
- GoldenTommy (K064, ex strategy4 H4)
- GoldenLory (K030, ex basa)
- GoldenNiky (K015, ex Till H4)
- GoldenEmily (K014, ex Till H1)
- ArtuGolden (ex GoldNewA, kp_goldnew_a)
- ZoeGoldie (ex GoldNewC, kp_goldnew_c)
- StefyGold (ex NdreH, set TMGM)
- GoldHarbor (ex LiveportD)
- MaxGold (ex GoldReap06, kp_goldreaper_8006)
- ClauOro (ex ZairexC, longterm_O)
- EmilyXau (ex longterm_O, set del pacchetto community)
- LoryXau (ex G50561, set del pacchetto community; categoria B)
- GinoLeoPro (ex goldtradepro_a_9001, set di Wim)
- GinoLeoRush (ex goldtradepro_a v7)
- YenZoe (ex hangsan_JPYc, set community) - USDJPY D1
- DowCla (ex US30_VOL_M15_g, variante V5) - Dow Jones M15, volatility breakout
- ScalpTommy (ex US30_1H_Scalp_D, variante V5) - Dow Jones H1
- DowMax (ex UBS-US30-D1-IU03_Short-1, variante V1) - Dow Jones D1, SOLO SHORT
- NasLory (ex nas100_H1_L) - Nasdaq H1
- LoryDaq (ex B27 = ustec basa-2-7702) - Nasdaq H1, categoria B
- ZoeNikkey (ex JP225_H1_SupRes_C15, set di Ba Sa) - Nikkei 225 H1
- Tesla - KiraTsla (H1), ArtuTsla (H1, commento con accento), JackTsla (H4)
- 5.3 EA standalone di Wim con set nostri (logica chiusa)
- ReapKiraGold (Gold Reaper, set `ReapKiraGold_MEDIO`, magic 987011-13)
- MaxBotOro (Goldbot One, magic 988011-13, v3)
- TommyPhantom (Gold Phantom, magic 990011-13, v2)
- DaxZoe (DAX ORB Master, set di Wim, categoria B, non ancora in flotta)

## 5. Schede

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

### ClauBigben - RSI pullback sul GBPUSD (`mql5/Experts/ClauBigben.mq5`, generato dalla EA Factory)

- **Filosofia:** mean reversion nel verso del trend: compra i ritracciamenti profondi (RSI molto basso) quando il trend D1 e rialzista e vende i rimbalzi eccessivi quando e ribassista. Candidato B per decisione di Claudio (rango casuale 98 contro 98,6 richiesto: il tribunale dice SCARTA per 0,6 punti).
- **Ingresso:** su H4, a candela chiusa: RSI(14) < 30 -> BUY, RSI(14) > 70 -> SELL (`Eaf_SigRsi`), solo se la chiusura D1 e dalla parte giusta della EMA 200 D1 (sopra per i long, sotto per gli short). Filtro orario: nessun ingresso sulla candela H4 delle 12:00 server (maschera 16773119). Long e short, nessun rientro, nessuna attesa dopo l'uscita.
- **Stop loss:** 2 x ATR(14) H4, fisico.
- **Take profit:** 1R (uguale alla distanza dello stop).
- **Uscita a tempo:** dopo 18 barre H4 (3 giorni) la posizione viene chiusa a mercato (`InpTimeBars`).
- **Lotto e protezioni:** PropFirm Shield (`ea_factory/mql5/Include/EAF/PropFirmShield.mqh`): rischio `InpShRiskPct` del saldo per operazione (0,5-0,9%), DD giornaliero interno 4%, totale 8%, tetto richieste/giorno 1.500, chiusura del venerdi dall'ora `InpShFridayCloseHr` (20 su FTMO, 19 su BCM). Magic 976302, commento `ClauBigben`.
- **Misure:** simulatore corretto (dopo il bug del lookahead D1, `M5_EA_GBPUSD_RISULTATI`): IS 1,26 / OOS 1,40 / HO 1,33, costi x2 1,26, plateau 94%; tester MT5 (`M6_EA_TESTER_RISULTATI`): IS 171 op PF 1,26, OOS 136 / 1,46, HO 56 / 1,40, tick 07/2024-11/2026 38 op PF 1,19; 15 operazioni/anno; per regime: rialzo 1,31 (39 op), ribasso 1,46 (66), laterale 1,32 (244), 16/21 anni +. Correlazione con Zoe/Artu/Goldichi ~0. Con la chiusura del venerdi PF 1,26/1,28/1,50 (R -28%).
- **Limiti:** cella scelta a posteriori fra molte (contatore 88 prove), i 3 anni peggiori sono in IS, swap forex non modellato, tick appena sopra 1,15.

### GoldichiClau - Ichimoku Tenkan/Kijun sull'oro (`mql5/Experts/GoldichiClau.mq5`, v3.12)

- **Filosofia:** trend following a media frequenza sull'oro H1 con l'incrocio delle linee Ichimoku basate su Donchian: entra nel verso del trend e lascia correre fino al segnale opposto. Solo long. Replica fedele di una strategia Pine ("Gold Ichimoku TK + ATR Exits v3"). Candidato B.
- **Ingresso:** su barra H1 CHIUSA (nessun repaint): Tenkan = Donchian(7), Kijun = Donchian(22) (medie tra massimo e minimo), Senkou A = (Tenkan+Kijun)/2, Senkou B = Donchian(44). Segnale = incrocio Tenkan sopra Kijun, valido solo se il prezzo e SOPRA la nuvola (filtro Kumo acceso). Altri filtri (ADX, espansione Bollinger, Kijun) spenti. Direzione `DIR_LONG_ONLY`.
- **Stop loss:** 1,5 x ATR(14) dall'ingresso, sempre attivo.
- **Take profit:** nessun TP fisso: `EXIT_CROSS` = esce al segnale opposto (incrocio contrario). Altre modalita (TP 2R, Kijun, chandelier) non usate (peggiori nel test).
- **Venerdi:** v3.10+: chiude alle 20:30 server del venerdi e non entra dopo le 19:30. Dalla v3.11 i default sono il profilo PROP (rischio 0,15%, magic 979101, venerdi 20:30/19:30) e fuori dal tester l'EA NON parte con la chiusura del venerdi spenta (`InpAllowNoFridayClose`).
- **Lotto:** `InpRiskPercent` del balance sulla distanza dello stop (PROP 0,15 / MEDIO 0,30 / ALTO 0,50). Guardian: `InpUsaGuardian` (fail-open nel tester). Set: `forward_demo/Ichimoku_set/Ichimoku_set_*_Venerdi.set`; magic 979101-979103, commento `GoldichiClau Buy/Sell`.
- **Misure:** replica Python IS 1,32 / OOS 1,20 / HO 1,33 (2.008 op, plateau 14/14, ingressi casuali rango 100, costi x2 1,07); tester BCM v3.00 tick 10/07/2024-01/11/2026: 197 op PF 1,53 (+37.873 su 100.000 a 0,5%), DD equity 10,65%; v3.10 con venerdi: 196 op PF 1,41, netto +25.383, 0 operazioni nel weekend; 2004-2014 ripesato PF 1,42 (854 op, 9 anni su 11 +). Regimi: ostili 1,09 su 769 op, ribasso 1,00, rialzo 1,35.
- **Limiti:** a 0,5% per operazione il DD (10,65% in 27 mesi, 23,6% in 22 anni) e fuori dal limite prop: per questo il profilo PROP e 0,15%; correlazione 0,44-0,49 con GoldenZoe (stesso oro); grosso del PF 2025 (oro in rialzo); break-even e trailing testati (0/38 celle migliorano).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). distanze fisse (fattore 1,00).
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (5.0 pip -> +0.05); Sell Stop = minimo + DownDiff (-135 pip -> -1.35). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 0.25 dal livello (25 pip); due pendenti restano distanti almeno 0.15; scadenza 40 ore; MaxTrades 99.
- Stop iniziale = 2500 pip = **25.00** dal prezzo d'ingresso (0.68% del prezzo); take profit = 700 pip = **7.00** (0.19%). Rapporto TP/SL = 0.28.
- Trailing SL: parte quando il trade e in profitto di 0.95 (95 pip); poi lo stop segue a 0.85 dal prezzo (passo minimo 0.4).
- Trailing TP: spento.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 12.50 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.61 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). distanze fisse (fattore 1,00).
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-35.00000000 pip -> -0.35); Sell Stop = minimo + DownDiff (-130.00000000 pip -> -1.30). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 0.35 dal livello (35.00000000 pip); due pendenti restano distanti almeno 0.05; scadenza 40 ore; MaxTrades 99.
- Stop iniziale = 2800.00000000 pip = **28.00** dal prezzo d'ingresso (0.77% del prezzo); take profit = 2900.00000000 pip = **29.00** (0.79%). Rapporto TP/SL = 1.04.
- Trailing SL: parte quando il trade e in profitto di 1.10 (110.00000000 pip); poi lo stop segue a 0.55 dal prezzo (passo minimo 0.40000000).
- Trailing TP: spento.
- Break-even: a profitto 2.00 (200.00000000 pip) lo stop va in pari + 1.40.
- Hard SL di sicurezza: uno stop VERO sul broker 14.00 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.44 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 1600 = 3650/1600 = 2.281.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-40 pip -> -0.91); Sell Stop = minimo + DownDiff (-100 pip -> -2.28). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 23.95 dal livello (1050 pip); due pendenti restano distanti almeno 2.97; scadenza 192 ore; MaxTrades 99.
- Stop iniziale = 800 pip = **18.25** dal prezzo d'ingresso (0.50% del prezzo); take profit = 4900 pip = **111.78** (3.06%). Rapporto TP/SL = 6.12.
- Trailing SL: parte quando il trade e in profitto di 33.08 (1450 pip); poi lo stop segue a 29.66 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 31.94 (1400 pip), il take profit viene portato a 4.56 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 11.41 (500 pip) lo stop va in pari + 4.56.
- Hard SL di sicurezza: uno stop VERO sul broker 11.41 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.74 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 4300 = 3650/4300 = 0.849.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (125 pip -> +1.06); Sell Stop = minimo + DownDiff (-200 pip -> -1.70). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 4.07 dal livello (480 pip); due pendenti restano distanti almeno 0.08; scadenza 90 ore; MaxTrades 3.
- Stop iniziale = 3100 pip = **26.31** dal prezzo d'ingresso (0.72% del prezzo); take profit = 3050 pip = **25.89** (0.71%). Rapporto TP/SL = 0.98.
- Trailing SL: parte quando il trade e in profitto di 8.91 (1050 pip); poi lo stop segue a 8.49 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 6.37 (750 pip), il take profit viene portato a 16.55 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 2.72 (320 pip) lo stop va in pari + 1.19.
- Hard SL di sicurezza: uno stop VERO sul broker 13.16 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.27 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = ATR(30, D1 se 16408) / 57; qui assunto 1,00 (ATR uguale al valore di riferimento).
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-160 pip -> -1.60); Sell Stop = minimo + DownDiff (-90 pip -> -0.90). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 4.00 dal livello (400 pip); due pendenti restano distanti almeno 5.00; scadenza 351 ore; MaxTrades 10.
- Stop iniziale = 5000 pip = **50.00** dal prezzo d'ingresso (1.37% del prezzo); take profit = 2500 pip = **25.00** (0.68%). Rapporto TP/SL = 0.50.
- Trailing SL: parte quando il trade e in profitto di 12.00 (1200 pip); poi lo stop segue a 20.00 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 4.00 (400 pip), il take profit viene portato a 5.00 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 4.50 (450 pip) lo stop va in pari + 4.75.
- Hard SL di sicurezza: uno stop VERO sul broker 25.00 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.28 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 3135 = 3650/3135 = 1.164.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-120 pip -> -1.40); Sell Stop = minimo + DownDiff (-120 pip -> -1.40). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 6.40 dal livello (550 pip); due pendenti restano distanti almeno 2.62; scadenza 55 ore; MaxTrades 99.
- Stop iniziale = 4500 pip = **52.39** dal prezzo d'ingresso (1.44% del prezzo); take profit = 1600 pip = **18.63** (0.51%). Rapporto TP/SL = 0.36.
- Trailing SL: parte quando il trade e in profitto di 10.48 (900 pip); poi lo stop segue a 5.82 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 9.31 (800 pip), il take profit viene portato a 2.62 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 3.49 (300 pip) lo stop va in pari + 1.05.
- Hard SL di sicurezza: uno stop VERO sul broker 26.20 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.41 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 1000 = 3650/1000 = 3.650.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (20 pip -> +0.73); Sell Stop = minimo + DownDiff (0 pip -> +0.00). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 2.92 dal livello (80 pip); due pendenti restano distanti almeno 0.04; scadenza 10 ore; MaxTrades 1.
- Stop iniziale = 4250 pip = **155.12** dal prezzo d'ingresso (4.25% del prezzo); take profit = 4800 pip = **175.20** (4.80%). Rapporto TP/SL = 1.13.
- Trailing SL: parte quando il trade e in profitto di 7.30 (200 pip); poi lo stop segue a 25.55 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 10.95 (300 pip), il take profit viene portato a 7.30 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 29.20 (800 pip) lo stop va in pari + 14.60.
- Hard SL di sicurezza: uno stop VERO sul broker 233.60 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.46 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 1000 = 3650/1000 = 3.650.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (20 pip -> +0.73); Sell Stop = minimo + DownDiff (40 pip -> +1.46). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 3.29 dal livello (90 pip); due pendenti restano distanti almeno 0.04; scadenza 205 ore; MaxTrades 1.
- Stop iniziale = 1150 pip = **41.98** dal prezzo d'ingresso (1.15% del prezzo); take profit = 1300 pip = **47.45** (1.30%). Rapporto TP/SL = 1.13.
- Trailing SL: parte quando il trade e in profitto di 9.12 (250 pip); poi lo stop segue a 27.38 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 36.50 (1000 pip), il take profit viene portato a 5.47 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 62.05 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.38 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 4000 = 3650/4000 = 0.912.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-130 pip -> -1.19); Sell Stop = minimo + DownDiff (-200 pip -> -1.82). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 0.64 dal livello (70 pip); due pendenti restano distanti almeno 0.55; scadenza 30 ore; MaxTrades 2.
- Stop iniziale = 7300 pip = **66.61** dal prezzo d'ingresso (1.82% del prezzo); take profit = 950 pip = **8.67** (0.24%). Rapporto TP/SL = 0.13.
- Trailing SL: parte quando il trade e in profitto di 2.28 (250 pip); poi lo stop segue a 3.65 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 15.06 (1650 pip), il take profit viene portato a 3.19 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 3.56 (390 pip) lo stop va in pari + 6.48.
- Hard SL di sicurezza: uno stop VERO sul broker 99.92 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.45 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = ATR(47, D1 se 16408) / 34.5; qui assunto 1,00 (ATR uguale al valore di riferimento).
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-250 pip -> -2.50); Sell Stop = minimo + DownDiff (-130 pip -> -1.30). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 9.00 dal livello (900 pip); due pendenti restano distanti almeno 6.80; scadenza 48 ore; MaxTrades 3.
- Stop iniziale = 1300 pip = **13.00** dal prezzo d'ingresso (0.36% del prezzo); take profit = 1700 pip = **17.00** (0.47%). Rapporto TP/SL = 1.31.
- Trailing SL: parte quando il trade e in profitto di 5.00 (500 pip); poi lo stop segue a 8.00 dal prezzo (passo minimo 0.1).
- Trailing TP: spento.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 19.50 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.45 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 2400 = 3650/2400 = 1.521.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-115 pip -> -1.75); Sell Stop = minimo + DownDiff (-145 pip -> -2.21). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 1.82 dal livello (120 pip); due pendenti restano distanti almeno 0.84; scadenza 20 ore; MaxTrades 3.
- Stop iniziale = 10100 pip = **153.60** dal prezzo d'ingresso (4.21% del prezzo); take profit = 800 pip = **12.17** (0.33%). Rapporto TP/SL = 0.08.
- Trailing SL: parte quando il trade e in profitto di 18.25 (1200 pip); poi lo stop segue a 7.60 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 29.66 (1950 pip), il take profit viene portato a 5.32 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 5.02 (330 pip) lo stop va in pari + 1.22.
- Hard SL di sicurezza: uno stop VERO sul broker 230.41 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.20 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = ATR(50, D1 se 16408) / 39.5; qui assunto 1,00 (ATR uguale al valore di riferimento).
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-300 pip -> -3.00); Sell Stop = minimo + DownDiff (-210 pip -> -2.10). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 2.50 dal livello (250 pip); due pendenti restano distanti almeno 0.30; scadenza 24 ore; MaxTrades 3.
- Stop iniziale = 1776.98 pip = **17.77** dal prezzo d'ingresso (0.49% del prezzo); take profit = 1697.28 pip = **16.97** (0.47%). Rapporto TP/SL = 0.96.
- Trailing SL: parte quando il trade e in profitto di 7.24 (723.73 pip); poi lo stop segue a 4.87 dal prezzo (passo minimo 0.1).
- Trailing TP: se il trade va CONTRO di 12.41 (1240.69 pip), il take profit viene portato a 3.11 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 6.51 (651.35 pip) lo stop va in pari + 0.58.
- Hard SL di sicurezza: uno stop VERO sul broker 26.50 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.27 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). distanze fisse (fattore 1,00).
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-60 pip -> -0.60); Sell Stop = minimo + DownDiff (-145 pip -> -1.45). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 0.20 dal livello (20 pip); due pendenti restano distanti almeno 0.90; scadenza 80 ore; MaxTrades 3.
- Stop iniziale = 4156.58 pip = **41.57** dal prezzo d'ingresso (1.14% del prezzo); take profit = 1720.59 pip = **17.21** (0.47%). Rapporto TP/SL = 0.41.
- Trailing SL: parte quando il trade e in profitto di 7.33 (732.95 pip); poi lo stop segue a 2.37 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 3.55 (354.79 pip), il take profit viene portato a 12.98 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 0.64 (64.13 pip) lo stop va in pari + 0.05.
- Hard SL di sicurezza: uno stop VERO sul broker 62.50 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.20 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 2029 = 3650/2029 = 1.799.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-60 pip -> -1.08); Sell Stop = minimo + DownDiff (-100 pip -> -1.80). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 2.43 dal livello (134.9 pip); due pendenti restano distanti almeno 0.77; scadenza 26 ore; MaxTrades 3.
- Stop iniziale = 3446 pip = **61.99** dal prezzo d'ingresso (1.70% del prezzo); take profit = 761.3 pip = **13.70** (0.38%). Rapporto TP/SL = 0.22.
- Trailing SL: parte quando il trade e in profitto di 6.08 (338.2 pip); poi lo stop segue a 6.95 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 26.67 (1482.7 pip), il take profit viene portato a 3.51 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 4.57 (253.9 pip) lo stop va in pari + 0.76.
- Hard SL di sicurezza: uno stop VERO sul broker 92.64 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.29 (Risk 0).
- Finestra di trading (lun-ven): 01:05-23:59 (Time_Source 2). Fuori finestra non piazza pendenti.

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 1800 = 3650/1800 = 2.028.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-140 pip -> -2.84); Sell Stop = minimo + DownDiff (-290 pip -> -5.88). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 3.04 dal livello (150 pip); due pendenti restano distanti almeno 13.79; scadenza 408 ore; MaxTrades 1.
- Stop iniziale = 1300 pip = **26.36** dal prezzo d'ingresso (0.72% del prezzo); take profit = 1700 pip = **34.47** (0.94%). Rapporto TP/SL = 1.31.
- Trailing SL: parte quando il trade e in profitto di 10.14 (500 pip); poi lo stop segue a 16.22 dal prezzo (passo minimo 0.1).
- Trailing TP: spento.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 39.54 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.62 (Risk 0).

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

**Esempio numerico a prezzo 3650 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = ATR(53, D1 se 16408) / 26; qui assunto 1,00 (ATR uguale al valore di riferimento).
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-140 pip -> -1.40); Sell Stop = minimo + DownDiff (-290 pip -> -2.90). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 1.50 dal livello (150 pip); due pendenti restano distanti almeno 6.80; scadenza 408 ore; MaxTrades 3.
- Stop iniziale = 1300 pip = **13.00** dal prezzo d'ingresso (0.36% del prezzo); take profit = 1700 pip = **17.00** (0.47%). Rapporto TP/SL = 1.31.
- Trailing SL: parte quando il trade e in profitto di 5.00 (500 pip); poi lo stop segue a 8.00 dal prezzo (passo minimo 0.1).
- Trailing TP: spento.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 19.50 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.27 (Risk 0).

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

**Esempio numerico a prezzo 160 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = ATR(58, D1 se 16408) / 37.5; qui assunto 1,00 (ATR uguale al valore di riferimento).
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-130 pip -> -1.30); Sell Stop = minimo + DownDiff (-30 pip -> -0.30). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 9.00 dal livello (900 pip); due pendenti restano distanti almeno 9.80; scadenza 408 ore; MaxTrades 99.
- Stop iniziale = 1200 pip = **12.00** dal prezzo d'ingresso (7.50% del prezzo); take profit = 1800 pip = **18.00** (11.25%). Rapporto TP/SL = 1.50.
- Trailing SL: parte quando il trade e in profitto di 6.00 (600 pip); poi lo stop segue a 7.50 dal prezzo (passo minimo 0.1).
- Trailing TP: spento.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 6.00 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 0.09 (Risk 0).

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

**Esempio numerico a prezzo 50000 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 30000 = 50000/30000 = 1.667.
- Ingresso a volatilita: entra nella direzione di una candela 1x su TF del set quando il range supera 1.9 x ATR(32) e almeno 200.00 (12000 pip).
- Stop iniziale = 60000 pip = **1000.00** dal prezzo d'ingresso (2.00% del prezzo); take profit = 44000 pip = **733.33** (1.47%). Rapporto TP/SL = 0.73.
- Trailing SL: parte quando il trade e in profitto di 33.33 (2000 pip); poi lo stop segue a 58.33 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 1066.67 (64000 pip), il take profit viene portato a 1000.00 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 1000.00 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 4 (Risk 0).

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

**Esempio numerico a prezzo 50000 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 30000 = 50000/30000 = 1.667.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (1454 pip -> +24.23); Sell Stop = minimo + DownDiff (-329 pip -> -5.48). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 4.38 dal livello (263 pip); due pendenti restano distanti almeno 7.67; scadenza 10 ore; MaxTrades 1.
- Stop iniziale = 2263 pip = **37.72** dal prezzo d'ingresso (0.08% del prezzo); take profit = 16935 pip = **282.25** (0.56%). Rapporto TP/SL = 7.48.
- Trailing SL: parte quando il trade e in profitto di 166.67 (10000 pip); poi lo stop segue a 101.12 dal prezzo (passo minimo 0.4).
- Trailing TP: spento.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 56.58 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 7.8 (Risk 0).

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

**Esempio numerico a prezzo 50000 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 30000 = 50000/30000 = 1.667.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-673 pip -> -11.22); Sell Stop = minimo + DownDiff (-1186 pip -> -19.77). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 72.83 dal livello (4370 pip); due pendenti restano distanti almeno 3.33; scadenza 181 ore; MaxTrades 99.
- Stop iniziale = 38658 pip = **644.30** dal prezzo d'ingresso (1.29% del prezzo); take profit = 14844 pip = **247.40** (0.49%). Rapporto TP/SL = 0.38.
- Trailing SL: parte quando il trade e in profitto di 81.23 (4874 pip); poi lo stop segue a 134.03 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 366.67 (22000 pip), il take profit viene portato a 133.33 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 66.67 (4000 pip) lo stop va in pari + 33.33.
- Hard SL di sicurezza: uno stop VERO sul broker 966.45 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 6.18 (Risk 0).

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

**Esempio numerico a prezzo 25600 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 30000 = 25600/30000 = 0.853.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (1640 pip -> +13.99); Sell Stop = minimo + DownDiff (-760 pip -> -6.49). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 0.51 dal livello (60 pip); due pendenti restano distanti almeno 8.62; scadenza 210 ore; MaxTrades 10.
- Stop iniziale = 23000 pip = **196.27** dal prezzo d'ingresso (0.77% del prezzo); take profit = 18000 pip = **153.60** (0.60%). Rapporto TP/SL = 0.78.
- Trailing SL: parte quando il trade e in profitto di 56.32 (6600 pip); poi lo stop segue a 76.80 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 98.13 (11500 pip), il take profit viene portato a 98.99 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 81.07 (9500 pip) lo stop va in pari + 21.33.
- Hard SL di sicurezza: uno stop VERO sul broker 294.40 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 4.2 (Risk 0).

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

**Esempio numerico a prezzo 25600 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 30000 = 25600/30000 = 0.853.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (-1200 pip -> -10.24); Sell Stop = minimo + DownDiff (540 pip -> +4.61). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 5.72 dal livello (670 pip); due pendenti restano distanti almeno 5.63; scadenza 10 ore; MaxTrades 2.
- Stop iniziale = 29000 pip = **247.47** dal prezzo d'ingresso (0.97% del prezzo); take profit = 19500 pip = **166.40** (0.65%). Rapporto TP/SL = 0.67.
- Trailing SL: parte quando il trade e in profitto di 53.76 (6300 pip); poi lo stop segue a 33.28 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 128.00 (15000 pip), il take profit viene portato a 67.41 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: a profitto 46.93 (5500 pip) lo stop va in pari + 8.53.
- Hard SL di sicurezza: uno stop VERO sul broker 371.20 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 20:30: chiude le posizioni e cancella i pendenti; lotto = StartLots 3.2 (Risk 0).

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

### Tesla - KiraTsla (H1), ArtuTsla (H1, commento con accento), JackTsla (H4)

- **Filosofia:** azioni Tesla sul grafico a candele: tre set UBS di terzi a scalare, scorrelati dall'oro e poco fra loro (rho mensile -0,02..0,52). KiraTsla = BK_TSLA D (volatility), ArtuTsla = TSV07 (volatility), JackTsla = SR_H4 (support/resistance H4). Chiusura giornaliera obbligatoria: senza di essa il PF e piu alto (R65) ma il 7-44% delle operazioni e notturno e non e ammesso sul funded Standard.
- **Ingresso:** Kira e Artu: `Run_Strategy=2` (volatility breakout, candele M15 monitorate: Kira 2 candele contro ATR(6) x2,3 e minimo 5.500 pip; Artu 4 candele contro ATR(2) x2,5 e minimo 11.000 pip); Jack: `Run_Strategy=1` (S/R su H4: forza 7/3, countback 30, distanza minima 18.000).
- **Stop loss e target:** Kira stop 25.000 / target 91.000 (pip scalati dal prezzo, DefaultValue 30.000); Artu 31.000 / 115.000; Jack 60.000 / 105.000. Trailing SL: Kira 38.000 start 30.500; Artu 54.000 start 8.000; Jack 27.600 start 12.600. Nessun break-even.
- **Chiusura giornaliera:** set `_S` = fine sessione 20:50 BCM (15:50 NY con ora legale USA); `_I` = 21:50 (ora solare USA); in analisi si usa la versione giusta per la data d'ingresso (US DST: 2a domenica di marzo - 1a domenica di novembre). Su FTMO il set unico chiude alle 22:50 server (= 15:50 NY tutto l'anno).
- **Lotto:** `StartLots` 10 e `MaxLots` = AZIONI fisse del profilo (Kira PROP/MEDIO/ALTO 68/136/227, Artu 54/107/179, Jack 77/154/257); nel tester serve `SYMBOL_VOLUME_MAX` alzato a 10.000 sul clone (`RIGA_SYMBOL_VOLMAX`) o il volume e troncato a 100 azioni. 1 lotto = 1 azione; margine FTMO 30% (102,05 EUR per azione).
- **Misure:** R65-R68 (`TSLAD_T`, Dukascopy, 13 punti di spread): PF Kira 1,25 / 1,46, Artu 1,45 / 1,28, Jack 1,88 / 1,55; R72 con lo spread reale FTMO mediano (0,0825%): JACK PASSA (1,76 / 1,33), Kira e Artu cadono di 0,014 e 0,002; regimi: Artu regge i tre (1,49 / 1,23 / 1,72), Kira ribasso 2022 0,82, Jack laterale 2018 0,81; slippage stimato -3/-12% (robusti); giorno peggiore insieme Jack+Artu MEDIO -1,84%.
- **Limiti:** 1 minuto non tick; set di terzi in campione; sessione FTMO 16:35-23:00 server (chiuso il resto: sul funded Standard la pausa notturna obbliga a non tenere nulla); spread reale misurato in un solo giorno; ALTO margine fino all'85% di 80.000 con i tre insieme.

File set: `forward_demo/TSLA_SET_NOSTRI/BCM_PROVA/` (S e I per PROP/MEDIO/ALTO, usati nel tester) e `forward_demo/TSLA_SET_NOSTRI/FTMO/` (versione FTMO).

### 5.3 EA standalone di Wim con set nostri (logica chiusa)

Reaper, Goldbot One e Phantom sono EA di Wim con piu strategie interne: il codice non e leggibile. Quello che sappiamo viene dai set (parametri di dimensionamento e filtri) e dai test. Nei set nostri cambiano solo magic, commento, il dimensionamento (`MaxAllowedDD` / `MaxRiskPerStrategy`), l'orario del venerdi e `Randomization=0`.

### ReapKiraGold (Gold Reaper, set `ReapKiraGold_MEDIO`, magic 987011-13)

- **Cosa e e cosa fa:** EA di Wim su oro H1: `TradeFrequency=2`, logica interna non nota; dimensionato da `MaxAllowedDD` (PROP 3, MEDIO 9, ALTO 15) con `Risk=1234`. Parametri noti: `FridayStopHour=19` (BCM), `PropFirmMaxDailyDD=4`, `Randomization=0`, `Virtual_expiration=1`.
- **Misure:** R38: PROP e MEDIO passano (peggior anno entro l'obiettivo), ALTO NO (peggior giorno -9,31% nel 2013, DD 14%). Il lotto NON e fisso: scala col saldo e col prezzo (lotto 0,01-0,03 a 1.409 EUR, mediana 0,02 nel 2020, un ordine 0,03 rifiutato per margine il 30/04/2020); nel conto reale e tenuto a lotto dinamico per decisione di Claudio.
- **Limiti:** DD 2,6-3x fra 2013 e 2025 (scala col prezzo); sul reale pesa piu di tutti sul DD (246/291 EUR da solo); set di terzi.

### MaxBotOro (Goldbot One, magic 988011-13, v3)

- **Cosa e e cosa fa:** EA di Wim a 8 strategie interne (RunStrategyA-H tutte accese) sull'oro D1; dimensionato con `Risk=3` (MaxRiskPerStrategy) e `MaxRiskPerStrategy` PROP 0,75 / MEDIO 1,40 / ALTO 2,33 (v3); NFP filter acceso (180 minuti prima, 50 dopo); `PropFirmMaxDailyDD=2`; `FridayStopHour=19` (BCM).
- **Misure:** R45/R46: MEDIO v3 passa tutti i cancelli: DD peggior anno 5,59% (0,93x il 6%), PF per anno = v2 (2,55 / 1,15 / 2,15 / 2,10 in 2013/2018/2020/2025), tick PF 1,37 su 495 op (rapporto tick/1 minuto a finestra uguale 0,90); 1 weekend nel 2018 (Black Friday). DD continuo sui 23 mesi 2025-26 7,4-8,6% (sopra il 6% obiettivo: i cancelli sono per anno solare).
- **Limiti:** set di Wim in campione; lotto che scala col prezzo (DD 2,6-3x fra 2013 e 2025); PROP/ALTO v3 non provati; il valore di rischio per strategia non si "ripara" cambiando il numero.

### TommyPhantom (Gold Phantom, magic 990011-13, v2)

- **Cosa e e cosa fa:** EA di Wim a 9 strategie manuali (RunStrat1-9 accese), `TradeFrequency=5`, dimensionato con `MaxAllowedDD` PROP 9 / MEDIO 16 / ALTO 23 (v2); NFP/IR/CPI filter accesi (100 minuti prima, 60 dopo); `PropFirmMaxDailyDD=4`.
- **Misure:** R45: DD peggior anno 1,12 / 1,18 / 1,21x gli obiettivi 3/6/10%; tick PF 2,06 su 1.236 op; R46: tick/1 minuto a finestra uguale 0,94. Peggior giorno ALTO -6,22% (non per FTMO senza Guardian).
- **Limiti:** set di Wim in campione; lotto che scala col prezzo; non in flotta ("S").

### DaxZoe (DAX_M15_a, ORB Master DAX, set di Wim) - DAX 40 M15, categoria B, NON in flotta

- **Filosofia:** rottura dei massimi/minimi della mattina del DAX (stesso motore S/R: pivot su M15) SOLO nella finestra 09:00-10:30 ora server FTMO (= 08:00-09:30 italiane, apertura del DAX). Fuori finestra non piazza ordini.
- **Ingresso:** nella finestra, un Buy Stop sopra l'ultimo massimo pivot e un Sell Stop sotto il minimo (1 pendente alla volta, 1 trade alla volta). Forza pivot 20 candele a sinistra e 1 a destra su M15, countback 12.
- **Uscite:** stop, target e trailing sono nell esempio numerico qui sotto (scalati col prezzo, DefaultValue 30000). `KillOpen=false`: fuori finestra la posizione NON viene chiusa (il 60% delle operazioni esce dopo la fine della finestra e porta il 92% del netto); `KillOpen=true` distrugge il vantaggio (R122). Nessuna posizione attraversa il weekend nei test (0/707).
- **Simbolo FTMO:** `GER40.cash` (contratto 1,00, 1 EUR per punto per lotto, sessione lun-gio 01:05-23:50, ven 01:05-22:50, spread non misurato). Profili set FTMO: PROP 1,6 / MEDIO 3,2 / ALTO 5,3 lotti, magic 998011/12/13, commento `DaxZoe <profilo>`.
- **Misure:** 1 minuto 2019-25 PF 1,31 (6/7 anni positivi); a tick 2025-26 PF 1,07-1,12; **2026 gen-nov PF 0,62 su 78 operazioni (-4.022 su 80.000), dal 2025-10 PF 0,73**. Decadimento in corso: categoria B per decisione di Claudio, non promosso dai cancelli. Round R75, R121, R122, R123 (leve, in corso).
- **Limiti:** edge piccolo, set di terzi ottimizzato su un periodo che include parte dei test, 1 minuto non e tick.

**Esempio numerico a prezzo 24000 (prezzo di ESEMPIO, non reale).** 1 pip del set = 0.01 unita di prezzo (verificato per oro e indici; per gli altri simboli e un'assunzione). fattore = prezzo / 30000 = 24000/30000 = 0.800.
- Livello: massimo/minimo pivot sul TF del set. Buy Stop = massimo + UpDiff (700 pip -> +5.60); Sell Stop = minimo + DownDiff (1000 pip -> +8.00). **Il segno dell'offset non e verificato**: il manuale dice "extra pips above High"; se il valore e negativo l'ordine sta presumibilmente DENTRO il livello. Per saperlo con certezza si confronta il prezzo di un pendente reale col pivot sul grafico.
- Non piazza se il prezzo e a meno di 29.20 dal livello (3650 pip); due pendenti restano distanti almeno 0.08; scadenza 300 ore; MaxTrades 1.
- Stop iniziale = 25000 pip = **200.00** dal prezzo d'ingresso (0.83% del prezzo); take profit = 20000 pip = **160.00** (0.67%). Rapporto TP/SL = 0.80.
- Trailing SL: parte quando il trade e in profitto di 8.00 (1000 pip); poi lo stop segue a 64.00 dal prezzo (passo minimo 0.4).
- Trailing TP: se il trade va CONTRO di 24.00 (3000 pip), il take profit viene portato a 120.00 dal prezzo corrente (lato del recupero): un piccolo rimbalzo chiude in piccola perdita o in pari. Una chiusura con commento "tp" in perdita e quindi NORMALE.
- Break-even: spento.
- Hard SL di sicurezza: uno stop VERO sul broker 300.00 OLTRE lo stop dell'EA (serve solo se il terminale si disconnette).
- Fine giornata del venerdi alle 10:30: NON chiude le posizioni aperte e cancella i pendenti; lotto = StartLots 3.2 (Risk 0).
- Finestra di trading (lun-ven): 09:00-10:30 (Time_Source 2). Fuori finestra non piazza pendenti.

## 6. Cosa fare se un trade reale non coincide con questo file
- Prendi magic e commento (tabella 2), simbolo, prezzo del pendente/ingresso, SL e TP veri sul server. Confronta con l'esempio numerico: l'ordine di grandezza (non il centesimo) deve coincidere.
- Se non coincide, scrivi quale distanza non torna e proponi la riga di controllo `RIGA_CONTROLLA_STOP` o lo screenshot degli Input del grafico: non correggere il file da solo.
- Non spegnere mai un EA o il Guardian, non cancellare ordini della flotta, non cambiare magic o commento di un set attivo senza che Claudio lo chieda.
