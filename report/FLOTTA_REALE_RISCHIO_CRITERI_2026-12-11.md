# Flotta reale FTMO 80k: rischio piu alto e regola di ritirata, criteri e previsioni scritti PRIMA (11/12/2026)

**Richiesta di Claudio (11/12 sera):** passare la challenge prima, alzare un po' il rischio degli EA, abbassarlo dopo il primo guardiano; 'fai la simulazione con la flotta reale'.

**Stato di partenza:** saldo 77.452 su conto 80.000 (limite totale 72.000, obiettivo 88.000); Guardian 4,7% giornaliero / 9,5% totale (si simula la chiusura esatta, come in `CHALLENGE_YENZOE_GUARDIAN`).

**Flotta simulata (9 EA + Guardian, serie venerdi-safe):** GoldenZoe 0,5 + GoldenArtu 0,9 + ClauBigben 0,5 + GoldichiClau 0,15 (profilo riga 4) + GoldenEmily MEDIO + YenZoe MEDIO + DowCla MEDIO + **StefyGold PROP a 0,23 lotti (cioe come provato nel tester, NON come ha lavorato dal vivo venerdi a 0,05)** + NasLory MEDIO (solo nella flotta A).
- **Flotta A (con NasLory):** 39 partenze settimanali 07/10/2024-30/06/2025 (la serie di NasLory esiste solo da ottobre 2024: oro e Nasdaq in rialzo, una sola finestra).
- **Flotta B (senza NasLory):** 92 partenze 2020-01..2025-06 (comprende il calo dell'oro 2021-22).

**Moltiplicatore del rischio K:** 1,0 / 1,15 / 1,25 / 1,5 applicato a tutti gli EA (base: percentuale di rischio; set UBS: lotti = serie x K).
**Regola di ritirata (equity a fine giorno):** nessuna / R76 (se equity <= 76.000 il rischio dei nuovi ingressi passa a x0,5 del livello scelto; torna al livello scelto quando l'equity risale a >= 77.452) / R75 (soglia 75.000).
**Semplificazioni dichiarate:** il fattore si applica ai nuovi ingressi dei set a lotto/rischio calcolato all'ingresso (Zoe, Artu, ClauBigben, GoldichiClau) e al valore giornaliero delle serie UBS (intraday: errore trascurabile, ma un trade UBS aperto a cavallo di due giorni viene riscalato a meta); costi e slippage come nelle serie; una finestra per flotta, oro in rialzo quasi sempre; nessun gap del lunedi (venerdi-safe).

**Metriche:** passate (+10% in chiusura), fallite per giornaliero 5% (dopo il Guardian) / per stop totale 10%, non finite entro 900 giorni, mediana e p75 dei giorni, giorno peggiore, chiusure del Guardian. **Lettura (regola gia usata):** quante combinazioni hanno fallite <= 3%, poi tempo minimo; nessuna soglia cambiata dopo aver visto i numeri. Nessun consiglio su taglie: decide Claudio.

## Previsioni (percentuali)
- P1 Flotta A, K=1: passate >= 95% e 0 fallite: 65%.
- P2 Flotta A: da K=1,0 a K=1,25 la mediana scende di almeno il 10%: 65%.
- P3 Flotta B, K=1,5 senza ritirata: fallite >= 10%: 80%.
- P4 Flotta B, K=1,5: la ritirata R76 riduce le fallite di almeno il 30% in valore relativo: 50%.
- P5 Flotta B, K=1,0: la ritirata R76 allunga la mediana di almeno il 10%: 35%.
- P6 In almeno una configurazione il Guardian scatta in piu del 20% delle partenze (K=1,5, flotta B): 60%.
- P7 La flotta A con K=1,0 e piu veloce della flotta B con K=1,0 (mediana): 70%.
