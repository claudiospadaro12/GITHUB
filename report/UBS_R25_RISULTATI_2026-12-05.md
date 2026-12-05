# UBS R25: hard SL + chiusura del venerdi sui 6 set nostri, risultati (05/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR25_20261205_1221`, 14/14 passate valide (qualita 98%). Criteri e previsioni: `UBS_R25_CRITERI_2026-12-05.md`. Parser `ubs_r25_parse.py`, dati `UBS_NOTTE/RISULTATI_R25_2026-12-05.csv`. Confronto con le righe MEDIO di R24. DD = equity USD / 80.000.

## Controllo hard SL (GoldenMax `_H`)
**Identico a R24 al centesimo** (A: PF 2,42, 343 op, +15.516, DD 5,14%; B: 3,78, 849 op, +64.604, DD 5,92%): lo stop protettivo non cambia nulla nel tester ideale (come in R12). Non dimostra che protegga dal vivo (disconnessione, latenza). Attenzione: dopo 99 secondi (`SetVSL_to_hardSL_sec_delay=99`) lo stop protettivo diventa lo stop vero.

## Chiusura del venerdi (`KillOpen` + `FridayEnd` 20:30)
| Set (MEDIO) | PF A / B (R24) | operazioni vs R24 | DD A / B (R24) | peggior giorno B | weekend residui A+B |
|---|---|---|---|---|---|
| GoldenCla | 1,54 / 2,82 (1,66 / 3,26) | 98,5% / 99,2% | 4,2 / 5,4 (5,7 / 4,7) | -3,24% | 1+2 |
| GoldenMax | 2,48 / 3,39 (2,42 / 3,78) | 99,7% / 99,5% | 2,8 / 6,3 (5,1 / 5,9) | -4,14% | 1+2 |
| GoldenTommy | 2,06 / 1,99 (2,17 / 2,04) | 95,1% / 96,4% | 5,0 / 5,9 (5,5 / 6,0) | -1,41% | 3+2 |
| GoldenLory | 1,32 / 1,87 (1,28 / 1,96) | 98,3% / 98,7% | 5,9 / 3,2 (6,0 / 3,2) | -1,60% | 0+0 |
| GoldenNiky | 1,33 / 1,89 (1,26 / 1,91) | 97,9% / 98,4% | 4,9 / 3,6 (5,8 / 3,6) | -1,14% | 0+0 |
| GoldenEmily | 1,44 / 2,00 (1,51 / 2,07) | 98,5% / 99,0% | 5,1 / 4,9 (6,1 / 4,7) | -1,24% | 0+0 |
Operazioni aperte attraverso il weekend in R24 MEDIO: Cla 18/11, Max 22/22, Tommy 15/27, Lory 3/4, Niky 3/4, Emily 8/4. Con la regola: 0-3 per finestra.

## Cancelli
1. **Weekend = 0:** **NON rispettato alla lettera per 3 set su 6.** Lory, Niky ed Emily: 0 in entrambe le finestre. Cla (3 casi su 898 operazioni), Max (3 su 1.187), Tommy (5 su 577): tutti in settimane di festivita o chiusure anomale: 3-10/07/2014 (posizione aperta per 6-7 giorni), Natale/Capodanno 2020-21, venerdi del Ringraziamento (27/11/2014, 2015, 2020), Venerdi Santo 2024 (28/03->01/04). In quei giorni il mercato chiude prima delle 20:30 e la finestra non scatta: il metodo nativo NON copre le festivita.
2. **Nessuna chiusura di massa a fine giornata: SUPERATO.** Chiusure fra le 23:50 e le 23:59: 0-1 per passata (max 1 su 845 = 0,1%), come in R24. `KillOpen` agisce solo sul venerdi (le finestre del lunedi-giovedi non chiudono nulla).
3. **PF >= 1,15, >= 70% operazioni, PF >= 0,80 x R24: SUPERATO** (PF minimo 1,32; operazioni >= 95%; rapporto PF minimo 0,87, GoldenCla B).
4. **DD <= 1,25 x R24: SUPERATO** (massimo 1,14x; in 4 finestre su 12 il DD cala del 15-45%).
Controllo `_H`: superato (identico).

## Previsioni
P1 (`_H` = R24): giusta. P2 (>= 5 set su 6 senza weekend): **sbagliata** (3 su 6). P3 (chiusura di massa a fine giornata in >= 1 set): sbagliata (probabilita 35%, non avvenuta: buona notizia). P4 (PF >= 0,80 x R24 in >= 5/6): giusta (6/6). P5 (DD <= 1,25x in 6/6): giusta. Totale 4 su 5.

## Lettura e limiti
- **Friday-safe (nel tester): GoldenLory, GoldenNiky, GoldenEmily.** Per **GoldenCla, GoldenMax, GoldenTommy** resta il buco delle festivita (circa 0,3-0,9% delle operazioni): per FTMO Standard (nessuna posizione oltre pause di mercato > 2 ore) servirebbe un controllo del calendario (chiudere il giorno prima delle festivita) o un gestore esterno; non e' stato provato.
- Il prezzo della regola e' piccolo: PF 0,87-1,06 volte quello di R24 e meno operazioni nei 3 set che tenevano il weekend (GoldenTommy -4%).
- Testato solo MEDIO: PROP e ALTO hanno la stessa logica con lotto diverso (non provati). **ALTO di GoldenMax (peggior giorno -7,0%) e GoldenCla (-5,5%) restano oltre il 5% giornaliero FTMO**: la regola del venerdi non cambia il peggior giorno.
- Gli orari FTMO (21:30 nella cartella `FTMO/`) NON sono provati nel tester BCM. 1 minuto, set di Wim ottimizzati sul 2012-23, tutti oro: una famiglia. Nessun consiglio su taglie.
