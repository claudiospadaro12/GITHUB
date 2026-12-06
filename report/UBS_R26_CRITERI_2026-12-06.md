# UBS R26 - EURUSD M15 Volatility Breakout di Wim (6 set): replica per periodi + tick (criteri e previsioni scritti PRIMA dei numeri, 06/12/2026)

Contesto: pacchetto `Volatility Breakout/EURUSD/new EURUSD VolBreakout` (in `UPDATED SETS UBS_V9.8.zip`, mai misurato da noi): 6 set `C10 C20 C35 C37 C55 C63`, UBS Optimizer 15/10/2026, EURUSD M15, mercato forex scorrelato dall'oro. Backtest dichiarati da Wim (2004.01.01-2026.10.15, qualita 99%, 32,6 M tick, deposito 100.000, lotto 0,01, motore V8.4 nel report): PF 1,50 / 1,62 / 1,45 / 1,59 / 1,48 / 1,47; operazioni 454 / 450 / 1.168 / 361 / 1.168 / 393; **netto 330,67 / 379,42 / 904,45 / 296,15 / 873,16 / 156,17 USD (= 0,16-0,90% del deposito in 22 anni, ~0,3-0,8 USD a operazione a 0,01 lotti)**; DD equity 0,02-0,11%. SL 25-60 pip, TP 50-100 pip (`Exit_stop` / `Exit_limit`), stop virtuali, hard SL = 0, nessuna chiusura del venerdi (`FridayEnd` 23:59).

## Passate (30) - `UBS_NOTTE/JOBS_R26.csv`, `gen_jobs_r26.py`
Per ciascun set, cosi come consegnato (nessuna variante: prima si misura la replica), `Risk=0`, `StartLots=0,1`, `ForceSymbol=EURUSD`, deposito 100.000, EA `Ultimate_Breakout_EA_WSC_V9.5.ex5` (stessa convenzione di R1-R25; i set sono nel formato nuovo a 232 parametri: i parametri che il 9.5 non conosce prendono il predefinito):
- T tick reali 2025-01..2026-11; D 1 minuto stessa finestra (rapporto tick/1 minuto);
- C 1 minuto 2020-01..2026-10; B 1 minuto 2012-2019; A 1 minuto 2004-2011.
Set in `UBS_R26_SET.zip` (6 file, di Wim, NON nel repo).

## Cancelli (soglie non abbassate)
- **Replica:** operazioni A+B+C entro +-25% del dichiarato (a 0,1 lotti il netto atteso e' 10x il dichiarato: 3.307 / 3.794 / 9.045 / 2.962 / 8.732 / 1.562 USD, in campione).
- **Set UTILIZZABILE:** PF >= 1,15 in OGNI blocco A, B, C con >= 50 operazioni per blocco; tick T PF >= 1,15 con >= 15 operazioni e rapporto T/D >= 0,75; anni positivi >= 70% (2004-2026 compreso); nessun DD equity oltre il 10% del deposito a 0,1 lotti.
- **Famiglia PROMOSSA:** >= 4 set su 6 utilizzabili.
- Se TUTTE le passate di un set danno 0 operazioni: il formato dei set non e' letto dal 9.5 -> si rifa con il 9.93 (R26b), non e' un esito sul mercato.

## Previsioni (probabilita)
- P1: replica entro +-25% per >= 5/6 set - 60%.
- P2: >= 4/6 set utilizzabili - 35% (edge dichiarato minuscolo per operazione: i costi BCM e lo spread nei blocchi vecchi pesano).
- P3: rapporto tick/1 minuto mediano >= 0,85 - 55%.
- P4: PF mediano dei blocchi A+B+C sotto il dichiarato (rapporto < 0,90) - 70%.
- P5: PF tick 2025-26 mediano < 1,15 - 45% (il 2025-26 ha poche operazioni, 30-100 per set).

## Limiti dichiarati
Wim ha ottimizzato probabilmente su tutta la storia 2004-2026: **nessun blocco e' fuori campione**; passare = replica riproducibile, non prova di vantaggio. Netto dichiarato quasi nullo rispetto al deposito (profitto per operazione ~7 pip lordi di costi): lo spread/commissione reali decidono. Stop virtuali senza hard SL (da impostare prima di qualunque uso reale), nessuna chiusura del venerdi (durata e weekend da misurare dal parser, non Friday-safe per FTMO Standard), set di terzi (fuori flotta finche Claudio non decide). Nessun consiglio su taglie. Se passa: varianti nostre +-20% (stile R13/R19) e correlazione con la flotta; se non passa: triage "si puo migliorare?" (regola fissa).
