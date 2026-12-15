# R66: i 10 set Tesla di R65 con CHIUSURA GIORNALIERA, criteri e previsioni scritti PRIMA (15/12/2026)

**Perche:** in R65 il 7-44% delle operazioni dei set Tesla attraversa la notte. Sul funded Standard FTMO la pausa notturna di TSLA (16:35-23:00 server, 17,5 ore) e piu lunga di 2 ore: una posizione aperta di notte non e ammessa (lettura mia della regola, da confermare). R66 misura cosa resta dei 10 set promossi se tutto si chiude ogni giorno prima della chiusura del mercato.

**Set (10, gli stessi di R65 che passano):** BKA, BKB, BKC, BKD (BK_TSLA A-D H1), TSV02, TSV07, TSV09, TSV12 (Till H1), SH4 (SR H4), SD1 (SR D1). Esclusi TSV01, TSV08, VOL_M15 (falliti in R65). Identici a R65 salvo: `UseTradingTimeZones/KillPending/KillOpen = true` e fine sessione lun-ven = ora X (le fasce Sab/Dom invariate). Resto invariato: Risk=0, StartLots=10 (lotto reale 99 per il tetto), deposito 100.000, TSLAD_T, 1 minuto, spread fisso 13 punti.

**Due versioni (orologio BCM = GMT+1 fisso):** S = chiude alle 20:50 BCM (= 15:50 NY con ora legale USA, = 14:50 NY con ora solare); I = chiude alle 21:50 BCM (= 15:50 NY con ora solare USA; con ora legale la sessione finisce alle 20:59 e il set non chiude mai). **In analisi si tengono le operazioni della versione giusta per la stagione: S con ingresso in ora legale USA (seconda domenica di marzo - prima domenica di novembre, data NY), I altrimenti.** Su FTMO l'orario sara 22:50 server (= 15:50 NY tutto l'anno). Chiude 10 minuti prima della chiusura del cash TSLA (16:00 NY) per evitare l'ultimo minuto.

**Finestre (a 1 minuto):** A 2021.01.01-2024.01.01, B 2024.01.01-2026.12.14 (come R65; PRE 2017-2020 non si ripete: informativa e a prezzi 12-230). 10 set x 2 finestre x 2 versioni = **40 passate**.

**Cancelli (tutti insieme, sulle operazioni della versione giusta per stagione):**
- G0: tutte le passate partono; >= 40 operazioni in A e in B (altrimenti NON GIUDICABILE).
- G1 (notte): >= 99% delle operazioni apre e chiude nella stessa data di calendario del server; ordini pendenti e posizioni rimasti dopo le 15:50 NY = 0 salvo festivita a mezza giornata (chiude presto: 13:00 NY).
- G2: PF A >= 1,20. G3: PF B >= 1,20. G4: >= 5 anni solari positivi su 6 (2021-2026).
Passa = "passa a 1 minuto con chiusura giornaliera": NON confermato (nessun tick, un solo feed).

**Informativi (non cancelli):** operazioni e PF contro R65 (ritenzione), costi x2, correlazione mensile fra i set, quota long/short, peggior giorno, e se la cancellazione serale degli ordini pendenti riduce le entrate del mattino dopo.

**Previsioni (scritte prima):**
- P1 tutte le 40 passate partono e aprono almeno 1 operazione: 80%.
- P2 la chiusura funziona: G1 passa per tutti i 10 set (nessuna posizione notturna): 70%.
- P3 il PF mediano dei 10 set (A e B) scende rispetto a R65 (le operazioni notturne erano le piu redditizie): 85%.
- P4 almeno 5 dei 10 set passano G2-G4 (PF >= 1,20 in A e B): 25%.
- P5 SH4 (SR H4) passa tutti i cancelli: 45%.
- P6 SD1 (SR D1) fallisce (< 40 operazioni o PF < 1,20): 75%.
- P7 TSV12 (il set con 44% notturno in B) passa: 20%.
- P8 BKD passa: 35%.
- P9 almeno 8 set tengono >= 50% delle operazioni di R65: 55%.

**Limiti dichiarati:** gli stessi di R65 (set di terzi probabilmente in campione, un solo titolo e un solo feed Dukascopy, 1 minuto non tick, spread fisso, lotto fisso 99, swap BCM); in piu: la selezione della versione per stagione e una ricostruzione (due passate parziali ricucite per data d'ingresso: il risultato non e una passata unica del tester); la cancellazione serale degli ordini pendenti cambia il comportamento dei set a stop lunghi (scadenza dell'ordine 110 ore in origine). Nessun consiglio su taglie.
