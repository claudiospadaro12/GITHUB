# MAX-MIN della notte su ORO e GBPUSD (e DAX): criteri e previsioni scritti PRIMA dei numeri (07/12/2026)

**Richiesta di Claudio (07/12):** con la Sala del Consiglio, vedere se dal MAX-MIN della notte del corso si ricava un EA profittevole; Emiliano consiglia GBPUSD, Claudio pensa che vadano bene anche DAX e oro. Regole dai PDF `Piano_Trading_-_MAX-MIN_ABTG.pdf` e `ABTG-MAX-MIN_20250925.pdf` (stessi del 18/11: `MAXMIN_NOTTE_DAX_CRITERI_2026-11-18.md`).

## Cosa dicono i PDF (letto di nuovo)
- Il **questionario di autoverifica risolve la contraddizione del 18/11**: domanda 1 (fascia dei MAX-MIN della notte) = **B, 00:00-05:59 CET**; il box 02:00-07:59 resta nel testo del piano e delle slide. Si testano entrambi, il B e la lettura ufficiale.
- Ordini BUY STOP / SELL STOP a **±10 punti (10 pip)** dal box alle **08:59 CET**, validi nella finestra 09:00-11:00 (americana 15:30-17:00) e rimossi entro le 18:30; SL ±30 (slide: «±30 pip», altrove «sopra/sotto le ultime candele M15-H1», «ATR M15»); target 1° 30 (R/R 1:1), 2° 87 (50% volatilita), 3° 113 (EMA 200); parzializzazione con SL in pari; chiusura del trade 11:45 (durata ~3 h); TF M15-H1 (box su H1, ingresso su M15).
- **Non codificabile e non testato** (resta discrezionale): correlazioni con S&P/Nikkei/Dow (valgono solo per il DAX), livelli del giorno prima e supply/demand, «volumi significativi», «laterale», reversal con LIMIT, hedging.

## Cosa e gia stato misurato
- **DAX:** 2 round il 18/11 con questo stesso metodo (24 looks): box 00:00-05:59 PF 1,21-1,42 nel 2019-20H1 ma 0,87-0,98 nel 2024 con esecuzione realistica; 0/16; hold-out 2025-26 mai aperto (serve export M1 del DAX BCM dal PC). **Non lo rifaccio.** Notte di Emiliano su forex H1 (breakout + filtro weekly/daily, 10 coppie incl. GBPUSD): 0/16.
- **Oro:** forward demo MaxMinNotte +147 su 18 operazioni (PF 1,83), mai testato con questo metodo su storico.

## Test nuovo (oro M1 FTMO 2004-2026; GBPUSD H1 BCM 2005-2026)
Un solo simulatore (`backtest_runner/simulatore/maxmin_notte.py`), esecuzione REALISTA fissa gia usata sul DAX: l'ordine STOP si piazza alle 08:59 CET solo se la chiusura dell'ultimo minuto/ora prima e ancora dentro il livello; fill all'apertura se la barra salta il livello; OCO; entrambi i lati nello stesso minuto (nella stessa barra H1) = giorno saltato; una operazione al giorno, lun-ven. Orologio: oro FTMO = ora FTMO (NY+7, DST USA) -> UTC -> CET/CEST; GBPUSD BCM = GMT+1 fisso -> CET/CEST. Riga dell'oro: scarto del dato aggregato a 00:00 (tickvol > 2000).
- **Scala dei punti:** gold e DAX in «punti equivalenti a 12.000» (buffer 10, SL 30, target 30/87/113 x prezzo/12.000); GBPUSD in pip veri (10, 30, 30/87/113). **Costi:** oro 0,03% del prezzo a operazione (~1,0 USD a 3.300; x2 per la sensibilita); GBPUSD 1,2 pip; sensibilita costo x2.
- **GBPUSD ha solo H1:** per ogni set due serie, **PESSIMISTICA** (nella barra di ingresso lo stop vince se l'estremo avverso lo tocca; dopo, lo stop vince sul target nella stessa barra) e **OTTIMISTICA** (target prima dello stop nella stessa barra). Verdetto sulla pessimistica; se solo l'ottimistica passa -> «serve M1» (export dal PC); se anche l'ottimistica fallisce -> chiuso.
- Uscita temporale a ingresso + 3 ore (come l'esempio 11:45 delle slide) o alle 18:30.

## Griglia (8 set per mercato, contatore looks nuovi 16; totale famiglia 40)
box {B 00:00-05:59; A 02:00-07:59 CET} x stop {30 punti; estremo opposto del box} x gestione {scala 3 parti 30/87/113 con SL in pari dopo il 1°, a +30 dopo il 2°; tutto al 1° target (30)}. Nessun altro grado di liberta.

## Porte (nessuna ritoccata dopo i numeri)
- **Periodi:** oro IS 2004-2014, OOS 2015-2022, HO 2023-2026; GBPUSD IS 2005-2015, OOS 2016-2022, HO 2023-2026.
- **Selezione (IS e OOS separati, entrambi):** operazioni >= 100, netto > 0, PF netto >= 1,15; **t dei due periodi uniti >= 2,5**; anni positivi >= 60% fra gli anni con >= 10 operazioni; costo x2 PF >= 1,0 sul totale IS+OOS.
- **Hold-out (SOLO se un set passa la selezione, una volta):** PF >= 1,15 e operazioni >= 60. Poi, solo allora: controllo con ingressi casuali, confronto per anno, regole non codificate NON si aggiungono.
- Nessun set passa = MAX-MIN della notte chiuso con le regole del corso anche su oro e GBPUSD.

## Previsioni (prima dei numeri)
P1 almeno un set su 8 passa la selezione sull'**oro**: 12%; su **GBPUSD** (serie pessimistica): 8%. P2 il box B (00:00-05:59) ha PF netto IS piu alto del box A nell'oro in almeno 3 coppie su 4: 55%. P3 il win rate osservato supera il 70% (obiettivo del corso) in almeno un set: 5%. P4 con l'oro il costo (0,03%) cancella piu del 50% del profitto lordo medio: 55%. P5 per GBPUSD la serie ottimistica passa la selezione in almeno un set mentre la pessimistica no: 25%.
**Limiti attesi:** il filtro delle correlazioni e la lettura discrezionale (che per il corso fanno la differenza) non sono nelle regole testate; GBPUSD su H1 non puo decidere se l'ordine di fill dentro l'ora cambia il risultato; oro FTMO e feed diverso dal BCM; nessun consiglio su taglie.

## RISULTATO (07/12/2026; `MAXMIN_NOTTE_ORO_GBPUSD_RISULTATI_2026-12-07.txt`, `maxmin_notte.py`; contatore looks famiglia 40)
**Nessun set passa, ne sull'oro (0/8) ne su GBPUSD (0/8, serie pessimistica E ottimistica). Hold-out non aperto (regola scritta prima). MAX-MIN della notte CHIUSO con le regole oggettive del corso su DAX, oro e GBPUSD.**
- **Oro M1 FTMO 2004-2026** (IS 2004-14 n 774-852, OOS 2015-22 n 863-935): PF netto IS 0,76-0,95 e OOS 0,66-0,80, t unito da -2,0 a -5,7, anni positivi 12-31%; **PF lordo (senza costi) 1,00-1,16**: l'ingresso sul breakout del box non ha un vantaggio lordo e i costi (0,03% = ~1 USD) lo rendono negativo; costo x2 PF 0,54-0,66. Il box B (00:00-05:59, ufficiale per il questionario) non e meglio del box A (1 coppia su 4).
- **GBPUSD H1 2005-2022** (IS n 1.216-1.382, OOS n 948-1.040): serie pessimistica PF 0,41-0,97, **la migliore e box A / SL opposto / tutto al 1° target: PF IS 0,88, OOS 0,90, lordo 0,98**; serie ottimistica (target prima dello stop nella stessa barra, limite superiore irrealistico): PF 0,38-1,03 (il massimo e boxA/OPP/single IS 1,03 / OOS 0,98, lordo 1,11, costo x2 0,91). Con SL 30 pip fissi il win rate e 35-44%: lo stop e dentro il rumore dell'apertura londinese. **Non serve l'export M1: anche il limite ottimistico non passa.**
- **Previsioni (scritte prima):** P1 oro 12% -> NO; GBPUSD 8% -> NO; P2 box B migliore di A in >= 3 coppie su 4 (55%) -> NO (oro 1/4, GBPUSD 2/4); P3 win rate > 70% in almeno un set (5%) -> NO (massimo 52%); P4 il costo cancella piu del 50% del lordo (55%) -> SI (lordo 1,00-1,16 contro netto 0,76-0,95); P5 GBPUSD passa solo l'ottimistica (25%) -> NO. Giuste 2 su 6.
- **Cosa non e stato testato (resta discrezionale, come dichiarato sopra):** correlazione con SPX/Nikkei/Dow, livelli del giorno prima, S&D, volumi/laterale, reversal LIMIT, EMA 200 reale come target (qui 3° target fisso a 113 punti). Il forward demo MaxMinNotte oro (+147 su 18 operazioni, PF 1,83) resta un campione troppo piccolo e in un periodo di oro in rialzo: non contraddice questo test.
