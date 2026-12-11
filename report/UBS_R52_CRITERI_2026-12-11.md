# R52: 4 set Bitcoin del pacchetto TMGM sul BTCUSD di FTMO importato (solo 1 minuto), criteri e previsioni scritti PRIMA (11/12/2026)

Richiesta di Claudio (11/12): importare lo storico del Bitcoin da FTMO e misurare qui i set Bitcoin del pacchetto di malek, che in R34B non erano misurabili (BCM non ha il Bitcoin). Scansione del VPS: nessuno storico FTMO in cache, ma i CSV M1 del `BTCUSD` FTMO 2017-2026 sono gia stati esportati (22/11, zip `EXPORT_M1_FTMO_*` in `Desktop\ABTG_RISULTATI`).

## Passo 1: import (`report/RIGA_IMPORTA_BTCF.txt`, script `mql5/Scripts/ABTG_ImportBTC.mq5` v1.00, NON compilato ne collaudato da agenti)
Crea nel terminale PRINCIPALE BCM (chiuso) due simboli personalizzati clonati da `U30USD_T`: **`BTCUSD_F_T`** (swap FTMO: -30% annuo del prezzo long e short, triplo il venerdi) e **`BTCUSD_F0_T`** (stesse barre, swap 0, per la sensibilita). Proprieta forzate: digits 2, tick 0,01, contratto 1, volume 0,01-100, profitto in USD, sessioni 24 ore su 24 e 7 giorni su 7 (senza sessioni il tester rifiuterebbe gli ordini nel weekend). Orario FTMO (= New York + 7 h, verificato sul Bitcoin: le ore di maggior range sono le stesse in inverno e in estate) convertito al server BCM (GMT+1 fisso): -1 h con ora solare USA, -2 h con ora legale USA (ai cambi d'ora circa 1 ora di barre si duplica o manca per anno). Le righe `00:00` con `tickvol > 2000` (aggregato giornaliero finto dei CSV 2017-2021, come nell'oro) sono scartate. Spread 0 nel CSV = 300 punti (3 USD). Il file di esito (`IMPORT_BTCF_<data>.txt`) stampa le proprieta effettive: **lo controllo io prima di leggere R52**.

## Passo 2: R52 (20 passate a 1 minuto, deposito 100.000, 0,1 lotti, `Risk=0`)
Set cosi come consegnati (`UBS_R34_SET.zip`): B1 `BTC_Reaper_Aggr_5` (H1, KillOpen, FridayEnd 18:00), B2 `H1_H` (H1, magic 46008, FridayEnd 18:00), B3 `ScalpCLike_1H_A` (H1), B4 `ScalpCLike_4H_A` (H4). Finestre per set (data fine esclusa; il tester script parte sempre dal 1 gennaio): **X1** 2022.01.01-2024.01.01, **X2** 2024.01.01-2026.11.21, **X3** 2022.01.01-2026.11.21 con swap FTMO, **Z** 2022.01.01-2026.11.21 con swap 0 (`BTCUSD_F0_T`), **X4** 2018.01.01-2022.01.01 (INFORMATIVA: nei CSV il weekend manca quasi del tutto fino a settembre 2021, cioe le barre del sabato e della domenica non esistono: i breakout del lunedi sono falsati).

## Limiti dichiarati (non si possono cancellare)
- **Solo 1 minuto OHLC**: nessun tick FTMO. Su oro il modello a 1 minuto GONFIA i set veloci H1/H4 di 1,8-2,7x rispetto ai tick reali (R1b) e sul Dow dell'8% (R14): sul Bitcoin non e misurato. Un set che passa qui NON e confermato a tick: al massimo "passa il 1 minuto".
- **Stop in punti fissi**: gli stop dei set (600-940 USD, Exit_stop 60.000-94.000 punti da 0,01) sono tarati per il Bitcoin a 80-110k (2026): nel 2022-23 (BTC 16-45k) valgono il 2-5% del prezzo (stop 3-6 volte piu larghi in percentuale, come NasLory 2013-15). **X2 (2024-26) e il blocco confrontabile, X1 e un test di regime con scala diversa.**
- **Fusi orari**: i set hanno finestre in ora del broker TMGM (`Time_Source=2`, FridayEnd 18:00) e BCM e GMT+1 fisso: sfasamento 1-2 ore, non corretto.
- **Set di terzi**, scelti da malek su 2026 (in campione sulla finestra 2026), dichiarato PF 2,18 sul 2026; il Bitcoin su FTMO e escluso per lo swap (-30%/anno, anche gli short pagano) salvo set a tenuta breve: R52 misura proprio quanto lo swap pesa.
- Spread = quello storico del CSV FTMO (mediana 100-2.200 punti da 0,01 a seconda dell'anno: 1-22 USD), commissioni FTMO non incluse.
- 0,1 lotti con `LotPerBalance_step` nel set: il lotto reale si legge dai report (se non e 0,1 il DD non e confrontabile: si giudica sul PF).

## Cancelli (come R30/R34B per lo storico corto, soglie NON abbassate; nessun cancello tick: non esiste)
- **G0 validita:** ogni passata apre operazioni; il profitto per operazione e coerente con contratto 1 (profitto in EUR ~ lotti x variazione di prezzo / EURUSD, tolleranza +-25% su almeno 10 operazioni); nessun 'Invalid stops/price'/'Market closed' sistematico.
- **G1:** X2 PF >= 1,20 con >= 50 operazioni (1 minuto, swap FTMO).
- **G2:** X1 PF >= 1,15 con >= 30 operazioni.
- **G3:** X3 (intero 2022-2026.11 con swap) PF >= 1,15.
- **G4:** DD equity di X3 <= 10% del deposito.
- Informativi, senza cancello: Z (swap 0) contro X3; quota di operazioni a cavallo del sabato; X4.
- **Set UTILIZZABILE (solo 1 minuto)** se G0-G4. Nessuna promozione a flotta: Friday-safe (Reaper e H1_H hanno KillOpen/FridayEnd, i ScalpCLike no), hard SL 0, set di terzi, solo 1 minuto: serve un secondo passo (varianti nostre, set PROP/MEDIO/ALTO, nome tuo PRIMA dell'uso) e comunque lo swap FTMO a -30% decide.

## Previsioni (percentuali scritte prima)
- P1 import riuscito e tutte le 20 passate aprono operazioni: 75%.
- P2 almeno 1 dei 4 set utilizzabile (G0-G4): 30%.
- P3 B1 (Reaper Aggr 5, con KillOpen e venerdi 18:00) utilizzabile: 20%.
- P4 B3 e B4 (ScalpCLike 1H e 4H) entrambi utilizzabili: 12%.
- P5 almeno un set con PF(X3 swap) <= PF(Z swap 0) - 0,10: 55%.
- P6 X1 con PF inferiore a X2 in almeno 3 set su 4: 70%.
- P7 X4 (informativa) con PF < 1,15 in almeno 3 set su 4: 60%.
- P8 almeno un set con piu del 10% delle operazioni a cavallo del sabato: 50%.
- P9 il lotto reale e 0,1 in tutte le passate: 60%.

## Dopo il risultato
Se G0 fallisce: l'import/le proprieta del simbolo sono sbagliati, si corregge lo script e non si giudica nulla. Se nessun set passa: Bitcoin chiuso su FTMO a 1 minuto (nessuna riga tick possibile). Se qualche set passa: varianti nostre +-20% (stile R35), poi set PROP/MEDIO/ALTO con swap e venerdi, in ogni caso solo come candidato B per la decisione di Claudio. Nessun consiglio su taglie.
