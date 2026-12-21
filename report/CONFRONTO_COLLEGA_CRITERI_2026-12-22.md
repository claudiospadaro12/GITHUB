# Confronto "conto reale piccolo a rischio a scalini" contro "challenge + fase finanziata + pagamenti" - CRITERI E PREVISIONI (scritti PRIMA di calcolare)

Origine: il collega propone l'esperimento sul portafoglio UBS da 43 strategie (che NON abbiamo). Lo facciamo con i NOSTRI trade veri (6 gambe: GoldenEmily, StefyGold, YenZoe, DowCla, ScalpTommy, JackTsla+ArtuTsla), stesse serie e stessi costi di `montecarlo_tick.py` / `montecarlo_calo.py`, slippage misurato (x0,36 e x0,78 del valore reale dell'oro).

## Finestre (le serie giornaliere sono a lotti fissi, scala 80.000 EUR, profilo MEDIO)
- T: 2025-01..2026-11, tick reali (oro in rialzo: finestra favorevole).
- F1: 2021-22, 1 minuto (oro fermo/in calo, indici in calo): slippage oro COSTANTE (pessimistico).
Bootstrap a blocchi di 4 settimane, 5.000 percorsi, orizzonti 365 e 700 giorni.

## Scenario A - conto reale piccolo
- Parte da 1.000 EUR. P/L del giorno = serie a 80k x (saldo/80.000) x K(saldo): K = k10 sotto 20.000, k10/2 fino a 100.000, 0,3 x k10 oltre (stesso rapporto 10:5:3 del collega). k10 in {1, 2, 3, 4} (k10=1 = livello MEDIO della nostra flotta; il "10%" del collega NON e paragonabile ai nostri set: si leggono i DD misurati).
- Rovina = saldo <= 100 EUR (10% dell'inizio). Nessun limite di drawdown artificiale.
- Limite NON modellato (ottimistico): lotto minimo 0,01 e lotti continui; con 1.000 EUR i lotti proporzionali non esistono (vedi il reale: costo ~2 EUR/operazione ~ guadagno medio).
- Metriche: P(>=20.000), P(>=100.000), P(rovina), saldo finale p10/p50/p90, DD massimo mediano.

## Scenario B - challenge + fase finanziata + pagamenti (80.000)
- Fase 1 +10%, Fase 2 +5%, limite giornaliero 5% (Guardian 4,7% simulato), perdita totale 10% statica (stop 9,5%). Flotta a moltiplicatore K in {1, 1,5, 2} rispetto al MEDIO.
- Finanziato: stessi limiti; ogni 28 giorni (dopo 14) se saldo > 80.000 si preleva split x (saldo-80.000), il saldo torna a 80.000. Split 80% (IPOTESI, non verificata come regola unica). Fallimento in qualunque fase = quota persa e nuova challenge subito (ricompra) fino alla fine dell'orizzonte.
- Quota challenge F in {0, 600 EUR} (IPOTESI: il prezzo reale non e verificato qui).
- Rischio di controparte: probabilita q che un pagamento non venga pagato o il conto chiuso (q in {0, 10%, 25%} per pagamento): serve a vedere quanto deve valere q per annullare il vantaggio, non e un dato misurato.
- Metriche: P(superare entrambe le fasi), n pagamenti, netto (pagamenti - quote) mediano/p10/p90 a 365 e 700 giorni.

## Previsioni (probabilita che la frase sia vera)
- P1 (A, T, k10=1) la mediana a 700 giorni NON arriva a 20.000: 90%.
- P2 (A, T, k10=4) in almeno 50% dei percorsi si supera 20.000 entro 700 giorni: 55%.
- P3 (A, F1, k10=4) la rovina supera il 20%: 60%.
- P4 (A) nessun k10 combina P(>=100.000) > 10% e P(rovina) < 10% in entrambe le finestre: 80%.
- P5 (B, T, K=1, F=600, q=0) netto mediano a 700 giorni positivo: 85%.
- P6 (B, F1, K=1,5, F=600, q=0) netto mediano a 700 giorni negativo: 50% (sotto 50%: se avviene e giusta solo con P<50% non avvenuta...).
- P7 (B, T) il netto con q=25% resta positivo: 60%.
- P8 la finestra (T contro F1) cambia il segno del verdetto di A e di B: 75%.

## Limiti dichiarati prima
Flotta nostra e non UBS 43; 2 finestre, ~5 blocchi indipendenti ciascuna; oro 4 gambe su 7 (stesso mercato); costi challenge e split ipotizzati; lotto minimo non modellato in A; flottante non simulato; nessun consiglio su taglie.

## AGGIUNTA (22/12, richiesta di Claudio: "aggiungi il caso del ban") - scritta PRIMA di calcolare
Modello del ban: rischio h al MESE (1%, 2%, 5% = probabilita di ban in 23 mesi circa 21%, 37%, 69%), indipendente dall'andamento, applicato a ogni conto attivo (challenge o finanziato). Al ban: conto chiuso subito, nessun pagamento futuro, nessuna nuova challenge (la prop non vende piu), quote gia pagate perse, pagamenti gia incassati tenuti. Stessi percorsi, K in {1; 1,5}, F=600, split 80%, q=0. Confronto con A: guadagno (saldo - 1.000) del conto piccolo con k10=1 e k10=4, stessa finestra e slippage. Metriche: netto B medio, mediano, % percorsi in positivo, ban cumulato; h di pareggio (netto medio B = guadagno medio A).
Previsioni: P1 (T x0,78, K=1, h=2%) netto mediano B ancora positivo: 75%. P2 (T x0,78) h di pareggio B contro A con k10=4 maggiore del 5% al mese: 55%. P3 (F1 x0,78) il ban non cambia il segno (gia negativo): 90%. P4 (T x0,78, K=1, h=5%) netto medio B sotto il 50% del valore a h=0: 75%. P5 (T x0,36) B con h=5% batte ancora A con k10=1: 80%.
Limite: h e un'IPOTESI (nessun dato sul tasso reale di ban); il ban non e correlato alla performance (nella realta potrebbe esserlo con trade anomali o profitti alti).
