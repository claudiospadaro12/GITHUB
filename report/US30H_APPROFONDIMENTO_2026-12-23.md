# US30_M15_h (ORB Master di Wim): approfondimento sui report di R97 (23/12/2026)

Analisi descrittiva sui report di R97 gia estratti (`backtest_runner/simulatore/us30h_approfondisci.py`, liste operazioni `report/UBS_NOTTE/US30H_TRADES_M_/T_2026-12-23.csv`). **Nessuna previsione scritta prima** (non e un nuovo test) e nessun cancello cambiato: il verdetto di R97 resta "non candidato" (DD tick 2,0x contro 1,5x). Set: Run_Strategy 1 (S/R), M15, Exit_stop 6000 / Exit_limit 23000 punti, MaxTrades 1, finestra originale 14:30-16:00 (versioni A/B -1/-2 h come R97), KillOpen false, 0,1 lotti su 80.000.

## 1 minuto contro tick sulle STESSE operazioni
- 136 operazioni a 1 minuto e 137 a tick nel 2025-26: **100% degli ingressi in comune** (entro 5 minuti, stessa direzione), una sola operazione in piu a tick; correlazione degli esiti 0,97. Il segnale e identico: cambiano solo le uscite.
- Vincenti 60% contro 55%, media vincente 8,91 / 8,90 e media perdente -8,30 / -8,34: **a tick 7 operazioni in piu finiscono sullo stop prima del bersaglio** (ordine dei tick dentro la barra). Netto sulle comuni 282,5 a 1 minuto contro 168,8 a tick.
- Il DD tick (82,1) contro quello a 1 minuto (40,7) nasce qui: a tick e una **perdita lenta di 245 giorni e 53 operazioni** (dal 08/01 al 11/09/2026), a 1 minuto un episodio di 9 operazioni in 22 giorni (21/01-13/02/2026). Non e un artefatto del cancello: il tick dice che il tratto 2026 e molto piu debole.

## 2 Dove sta il guadagno (tick, 137 operazioni, +158,7)
- 2025 (65 op): PF 1,36, +79,3. **2026 gennaio-settembre (62 op): PF 0,94.** **Ottobre-novembre 2026 (10 operazioni): +95,4 = 60% del netto totale (PF 6,1).**
- **Fino al 30/09/2026 il PF a tick e 1,13 (127 op, +63,3): sotto il cancello 1,15.** Trimestri a tick: +38,9 / +6,8 / +46,9 / -13,3 / +25,5 / -21,6 / -20,0 / +95,4 (3 negativi su 8; a 1 minuto 2 su 8).
- Senza i 3 migliori trade PF 1,12 a tick (1,40 a 1 minuto); senza il migliore 1,24.
- Long 76 PF 1,27, short 61 PF 1,37 (entrambi i lati); versioni A (47 op PF 1,33) e B (90 op PF 1,30) simili.

## 3 Profilo operativo
Durata mediana 24 minuti (p90 138-149), 99% delle operazioni nello stesso giorno, **0 che attraversano il sabato**, 4-5% sotto i 2 minuti; ingressi quasi tutti alle 09 ora di New York (124 su 136). Quindi di fatto **chiude in giornata (Friday-safe per costruzione**, salvo festivi) e non rientra nel problema degli scalper < 2 minuti.

## 4 Lettura
- Il vantaggio di US30_M15_h a tick e ~1,3 ma sta nel 2025 (PF 1,36) e negli ultimi due mesi (10 operazioni); nel 2026 fino a settembre e a 0,94. E meglio dei sei fratelli (tutti sotto 1,15 a tick) ma non e un vantaggio dimostrato e stabile: stesso schema degli altri ORB Master (peggioramento dal 2025-10 nei fratelli, qui compensato dalla coda ott-nov).
- Pratica: sull'orologio di FTMO (New York +7 tutto l'anno) la finestra ORIGINALE del set e gia quella giusta e non servirebbe il cambio stagionale A/B richiesto sul BCM; da verificare negli Input (Time_Source 2, offset GMT) prima di qualsiasi uso.
- Il DD a 0,1 lotti (82 su 80.000) scalerebbe ai profili da 3/6/10%, ma i lotti reali non sono stati misurati: nessun set PROP/MEDIO/ALTO senza R-successivo.
- Stesso mercato di DowCla, ScalpTommy e DowMax (US30.cash): correlazione e giorno peggiore insieme NON misurati (i loro report non sono nel container).

## 5 Strada se Claudio vuole proseguire (nessuna riga preparata)
R99: controllo + 6 varianti +-20% sui 10 parametri S/R (stile R93/R61), W1/W2 `US30F_T` a 1 minuto e tick `U30USD_T` (24 passate circa, 2-4 ore), cancelli scritti prima (gli stessi, DD tick compreso). Mia stima di riuscita bassa (20%): la debolezza e nel 2026 e nell'ordine dei tick, non nei parametri. Per la correlazione servono i report R29, R63 e R95 (DowCla, ScalpTommy, DowMax) da `Desktop\ABTG_RISULTATI\`.
