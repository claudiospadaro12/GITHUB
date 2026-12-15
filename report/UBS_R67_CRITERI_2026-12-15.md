# R67: set nostri Tesla PROP/MEDIO/ALTO nel tester, criteri e previsioni scritti PRIMA (15/12/2026)

**Perche:** KiraTsla (= BK_TSLA D), ArtùTsla (= TSV07) e JackTsla (= SR_H4) hanno set v1 PROVVISORI (`forward_demo/TSLA_SET_NOSTRI/`) con azioni fisse tarate sul DD di R66 a 99 azioni. R67 li prova cosi come consegnati, per misurare lotto reale, DD per profilo, giorno peggiore e se il PF resta quello di R66.

**Passate (36):** 3 EA x 3 profili (PROP / MEDIO / ALTO) x 2 finestre (A 2021.01.01-2024.01.01, B 2024.01.01-2026.12.14, 1 minuto, TSLAD_T) x 2 versioni (S chiude 20:50 BCM = 15:50 NY con ora legale USA; I chiude 21:50 = 15:50 NY con ora solare). **Deposito 80.000.** Set = file consegnati (`BCM_PROVA`): gli UNICI override sono `Risk=0` (gia nel set) e `ForceSymbol=TSLAD_T` (simbolo del tester); StartLots 10 e MaxLots (azioni) sono nei file, NON sovrascritti. In analisi si tengono le operazioni della versione giusta per stagione (S con ingresso in ora legale USA, I altrimenti), come R66. Azioni (MaxLots): KiraTsla 68/136/227, ArtùTsla 54/107/179, JackTsla 77/154/257.

**Cancelli (tutti, per ciascuno dei 9 set PROP/MEDIO/ALTO):**
- G0: tutte le passate partono; qualita dello storico >= 95%; >= 40 operazioni in A e in B per MEDIO.
- G1 (lotto): volume delle operazioni = MaxLots del profilo in >= 95% delle operazioni (il lotto e fisso, non scala col prezzo/saldo).
- G2 (riproduzione): per MEDIO operazioni entro +-3% e PF entro +-0,08 da R66 (stessa selezione per stagione, stessa famiglia).
- G3 (DD): drawdown dell'equity massimo del report (max fra le 4 passate S/I x A/B del profilo) = 0,8-1,2x l'obiettivo (3% PROP, 6% MEDIO, 10% ALTO di 80.000), e ordine PROP < MEDIO < ALTO.
- G4 (linearita): DD ALTO / DD PROP entro +-25% del rapporto di azioni (es. KiraTsla 227/68 = 3,34).
- G5 (giorno peggiore, perdita chiusa giornaliera sulle operazioni selezionate): PROP <= 1,5%, MEDIO <= 3%, ALTO <= 5% di 80.000.
- G6 (notte): >= 99% delle operazioni apre e chiude nella stessa data (come R66), 0 posizioni a fine passata.
- G7 (PF): MEDIO PF >= 1,20 in A e in B (soglia di R66).
Passa = "i set consegnati si comportano come previsto a 1 minuto": NON conferma tick, margine FTMO ne sessione.

**Informativi (non cancelli):** nozionale massimo (azioni x prezzo massimo) e margine al 30% su 80.000 (ALTO), costi x2, correlazioni mensili fra i 3 EA, anni positivi.

**Previsioni (scritte prima):**
- P1 tutte le 36 passate partono e aprono operazioni: 85%.
- P2 G1 (lotto = MaxLots) per tutti e 9: 85%.
- P3 G2 (MEDIO riproduce R66 entro +-3% operazioni e +-0,08 PF) per tutti e 3: 75%.
- P4 G3 (DD 0,8-1,2x obiettivo) per tutti e 9: 55% (il DD di taratura era il massimo di 4 passate: gli altri profili per costruzione sotto).
- P5 G4 (linearita +-25%) per tutti e 3 gli EA: 80%.
- P6 G5 (giorno peggiore: PROP <= 1,5%, MEDIO <= 3%, ALTO <= 5%) per tutti e 9: 55%.
- P7 G6 (>= 99% stesso giorno) per tutti e 9: 90%.
- P8 G7 (MEDIO PF >= 1,20 in A e B) per tutti e 3: 70% (JackTsla 1,55 B, ArtùTsla 1,28 B, KiraTsla 1,28 B in R66: margine sottile per i primi due in B).
- P9 tutti i 9 set passano G1-G7: 25%.
- P10 il peggior giorno di ALTO supera il 5% per almeno un EA: 35%.

**Limiti dichiarati:** gli stessi di R65/R66 (1 minuto non tick, set di terzi probabilmente in campione, un solo titolo e un solo feed Dukascopy, spread fisso, swap BCM) + versione per stagione ricostruita da due passate parziali; il DD delle passate S e I e parziale per stagione; il margine TSLA di FTMO (30%) e la sessione 16:35-23:00 non sono provati nel tester; nessun flottante fra i set. Nessun consiglio su taglie. Nome e magic congelati da 15/12 (KiraTsla 995011-13, ArtùTsla 995021-23, JackTsla 995031-33).
