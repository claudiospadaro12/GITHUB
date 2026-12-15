# R68: MEDIO e ALTO dei 3 EA Tesla con TSLAD_T a volume massimo 10.000, criteri e previsioni scritti PRIMA (15/12/2026)

**Perche:** in R67 il tester ha troncato il volume a 100 azioni (massimo di `TSLAD_T`, clone di NASUSD_T): MEDIO e ALTO (107-257 azioni, `MaxLots` dei set) davano risultati identici. R68 alza il massimo del simbolo a 10.000 (come TSLA su FTMO) con lo script `ABTG_SymVolMax.mq5` (riga `SYMBOL_VOLMAX`, UNA volta) e rilancia i set GIA CONSEGNATI (stesso `UBS_R67_SET.zip`, nessun file nuovo, nessun override di StartLots/MaxLots).

**Passate (27):** 3 EA (KiraTsla = BK_TSLA D, ArtuTsla = TSV07, JackTsla = SR_H4) x MEDIO e ALTO x finestre A (2021.01.01-2024.01.01) e B (2024.01.01-2026.12.14) x versioni S e I = 24, piu 3 CONTROLLI PROP (finestra A, versione S) che devono riprodurre R67 al centesimo. 1 minuto, `TSLAD_T`, deposito 80.000, `Risk=0` e `ForceSymbol=TSLAD_T` unici override. Selezione per stagione e analisi come R67 (parser `ubs_r67_parse.py` adattato). Azioni (MaxLots): KiraTsla 136/227, ArtuTsla 107/179, JackTsla 154/257 (PROP 68/54/77).

**Cancelli (per ciascuno dei 6 set MEDIO/ALTO; confronto con R67 stessa selezione):**
- G0: 27/27 partenze, qualita storico >= 95%, >= 40 operazioni in A e B per MEDIO.
- G1 (controllo): i 3 PROP riproducono R67 (stesso numero di operazioni, netto entro 0,01): il cambio di simbolo non altera niente.
- G2 (lotto): volume = MaxLots del profilo in >= 95% delle operazioni.
- G3 (DD): DD equity massimo (max fra le 4 passate S/I x A/B) = 0,8-1,2x l'obiettivo (MEDIO 6%, ALTO 10% di 80.000) e ordine PROP < MEDIO < ALTO.
- G4 (linearita): DD ALTO / DD PROP entro +-25% del rapporto di azioni (KiraTsla 3,34; ArtuTsla 3,31; JackTsla 3,34).
- G5 (giorno peggiore chiuso): MEDIO <= 3%, ALTO <= 5% di 80.000.
- G6 (notte): >= 99% delle operazioni apre e chiude nello stesso giorno, 0 posizioni a fine passata.
- G7 (PF): MEDIO PF >= 1,20 in A e B e PF entro +-0,03 da R67 PROP (il lotto fisso non cambia il PF).
- G8 (margine): numero di operazioni = R67 (+-1%): nessun ordine rifiutato per margine insufficiente (ALTO fino a ~127k di nozionale su 80.000).
Passa = "i profili veri si comportano come previsto a 1 minuto": NON conferma tick, margine FTMO (30%), sessione 16:35-23:00 ne swap.

**Informativi:** netto per profilo (rapporto con PROP vs rapporto di azioni), nozionale/margine al 30% su 80.000, costi x2, correlazioni mensili, anni positivi.

**Previsioni (scritte prima):**
- P1 27/27 passate partono e aprono operazioni: 90%.
- P2 G1 (3 controlli PROP identici a R67): 90%.
- P3 G2 (lotto = MaxLots) per tutti e 6: 80% (rischio: limite di margine o altro tetto del simbolo clonato).
- P4 G3 (DD 0,8-1,2x obiettivo) per tutti e 6: 75% (il lotto e fisso: DD quasi esattamente lineare nelle azioni).
- P5 G4 (linearita) per tutti e 3: 85%.
- P6 G5 (giorno peggiore) per tutti e 6: 85%.
- P7 G7 (PF entro +-0,03 da R67) per tutti e 6: 75%.
- P8 G8 (operazioni = R67) per tutti e 6: 80%.
- P9 tutti i 3 EA passano tutti i cancelli: 55%.
- P10 il giorno peggiore di ALTO supera il 3% per almeno un EA: 15%.
- P11 netto ALTO/PROP entro +-5% del rapporto di azioni per tutti e 3: 70% (commissioni per azione, nessuna scala col prezzo).

**Limiti dichiarati:** gli stessi di R65-R67 (1 minuto non tick; set di terzi probabilmente in campione; un solo titolo, un solo feed Dukascopy; spread fisso 13 punti; swap BCM); il margine TSLA FTMO (30%) e la sessione non provati; il DD a 1 minuto e un minimo (il flottante intraminuto non si vede); versione per stagione ricostruita da passate parziali. Nessun consiglio su taglie. Nome e magic congelati (KiraTsla 995011-13, ArtùTsla 995021-23, JackTsla 995031-33).
