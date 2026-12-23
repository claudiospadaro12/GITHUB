# UBS R98 - ULTIMO MESE SULL'ORO (16/11-18/12/2026) A TICK REALI: criteri e previsioni scritti PRIMA (23/12/2026)

**Domanda:** cosa avrebbero fatto nel tester, a tick reali e senza slippage ne ritardo, i set oro della flotta nel mese di novembre (ribasso direzionale, 3856 -> 3626) e dicembre (laterale/inversione, 3570-3854), e quanto e' anomalo quel mese rispetto alla loro storia? Serve a separare "mese sfavorevole" da "esecuzione/costi reali". **Solo tester, nessun set vivo viene toccato.**

## Esecuzione
12 set oro MEDIO della flotta, **byte identici a quelli gia provati** (6 Golden da R25 `_MEDIO_F`: Cla, Max, Tommy, Lory, Niky, Emily; 6 da R37 `_MEDIO`: ArtuGolden, GoldNewC = ZoeGoldie, StefyGold, LiveportD = GoldHarbor, MaxGold, ClauOro). Motore UBS 9.5 (come i riferimenti), `Risk=0` e simbolo XAUUSD forzati dalla riga come nei round originali, deposito 80.000, modello 4 (tick reali), dal **2026.11.16 al 2026.12.19** (fine alle 00:00 del 19/12 = tutto il 18/12). Variante WEEK del tester (data d'inizio per passata). 12 passate, stima 1-2 ore.

## Riferimenti (storia 2020-26, tester a 1 minuto, gia in mano) e analisi
Dalle liste dei trade di R25/R37 (`oro_lat_common.py`) calcolo per ogni set e per il pool le **finestre mobili di 33 giorni** 2020-2026: distribuzione del netto (percentili 10/50/90) e del PF. Dal R98: per set e pool, netto, PF, win rate, DD chiuso, serie massima di perdite, per le due meta' (16-30/11 e 01-18/12) e sull'intero periodo. Confronto con la realta': ingressi e uscite reali del conto 510359516 (ABTG_DEALS, 03-21/12) per i set live (Emily MEDIO 982062, StefyGold PROP 992031, ecc.) con lotti diversi (K115, PROP): confronto per **direzione e orario d'ingresso**, non per importo.

## Cancelli (descrittivi, nessuna promozione)
- **G0 validita':** qualita dei tick >= 90% e la passata produce un report; altrimenti NON GIUDICABILE per quel set. **G1 coerenza col 1 minuto:** nessun test diretto (finestra nuova), quindi niente cancello su cio'.
- **G2 anomalia del mese:** il pool e' "mese anomalo" se il suo netto sull'intero periodo e' <= 10 percentile delle finestre mobili di 33 giorni 2020-26 (pool delle 12 gambe); ciascun set e' "in difficolta'" se il suo PF e' < 1,00 sull'intero periodo.
- **G3 confronto con la realta':** un ingresso reale e' "ritrovato" se esiste nel tester un ingresso dello stesso set, stessa direzione, entro 5 minuti; riportata la quota.
- Nessuna soglia modificata, nessun set aggiunto o tolto: se il pool e' anomalo non e' una prova contro i set (un mese), se non lo e' il dicembre reale va letto come costo di esecuzione/slippage (misurato 1,95 USD/oz sugli ingressi).

## Previsioni (prima dei numeri)
P1 Il pool dei 12 set ha netto POSITIVO sull'intero periodo (16/11-18/12) nel tester: 60%.
P2 Il netto del pool nel periodo e' <= 10 percentile delle finestre mobili 2020-26 (mese anomalo): 25%.
P3 Nella meta' 16-30/11 (ribasso direzionale) il pool e' positivo e piu' della meta' dei 12 set e' positiva: 70%.
P4 Nella meta' 01-18/12 (laterale) il pool ha PF < 1,00: 40%.
P5 Almeno 4 set su 12 hanno PF < 1,00 sull'intero periodo: 40%.
P6 Almeno uno dei set ha una serie di >= 6 perdite consecutive: 35%.
P7 Per GoldenEmily MEDIO il tester ritrova >= 70% degli ingressi reali (stessa direzione, entro 5 minuti) del 03-18/12: 60%.
P8 Il netto di GoldenEmily nel tester per il 03-18/12 e' meno negativo di quello reale riscalato per lotto (reale -816 a 0,33 lotti): 80%.
P9 La qualita dei tick e' >= 90% in tutte e 12 le passate: 85%.

## Limiti dichiarati
Un mese: nessuna conclusione statistica sui set. Il tester non simula slippage reale (misurato 1,95 USD/oz sugli ingressi) ne il ritardo del broker; lotti diversi fra tester (MEDIO) e flotta (K115/PROP); i set R37 provati qui con Risk=0 come negli originali (i file consegnati hanno Risk=999 corretto a Risk=0 l'11/12). Tick di dicembre 2026 forniti dal server BCM, possibili buchi (G0).
