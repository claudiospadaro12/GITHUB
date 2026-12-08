# UBS R41 — RISULTATO PARZIALE (08/12/2026), NasLory: breakout contro retest (TestVersion di Wim)
Fonte: `R41_PARZIALE_COPIA.zip` (4 passate su 11 scritte, la riga e stata fermata a mano). Criteri e previsioni: `UBS_R41_CRITERI_2026-12-08.md`.

| passata | modalita | operazioni | PF | netto | riferimento R33 |
|---|---|---|---|---|---|
| V0W 1 minuto 2024-26 | breakout (EntryModel=1) | 176 | 1,38 | +8.877 | 184 op, PF 1,56 |
| V0T tick 2025-26 (qualita 99%) | breakout | 150 | 1,04 | +955 | 158 op, PF 1,25 |
| V1W 1 minuto 2024-26 | retest, trigger 50, scadenza 0 | 0 | - | 0 | - |
| V1T tick 2025-26 | retest, trigger 50, scadenza 0 | nessun report (tester finito 11:30:58, 0 operazioni attese) | - | - | - |

## Letture
1. **Gate 1 NON superato: il controllo non riproduce R33** (W 176 contro 184 operazioni = -4,3%, PF 1,38 contro 1,56; T 150 contro 158, PF 1,04 contro 1,25; tolleranze +-3% e +-0,03). La TestVersion in modalita breakout NON e lo stesso motore della 9.5/9.93 con cui abbiamo misurato NasLory (build di luglio, default diversi o logica diversa: non verificabile, il binario non si apre). Per la regola scritta R41 non giudica.
2. **Il retest non funziona nel tester su `NASUSD_T`:** in V1W 0 operazioni e 7.847 rifiuti nella sola prima ora di V1T: `failed buy stop limit 6.2 NASUSD_T at 20129.28 (20128.95) ... [Invalid price]` / `CTrade::OrderSend ... unknown error 4756 when setting entry order`. Il trigger e a soli 0,33-0,36 punti-indice dal prezzo limite con RetestTrigger=50: la causa del rifiuto (distanza minima del clone, stops level, logica dell'EA) NON e determinata. L'EA ripete l'ordine a ogni tick (log da 3,9 MB in 15 minuti).
3. La riga sembrava bloccata perche la passata V1T non ha prodotto il report (zero operazioni): il tester e finito alle 11:30:58, la riga ha aspettato il report. Causa probabile, non verificata sul PC.

## Previsioni (3 verificabili): P1 controllo riprodotto 65% -> NO (sbagliata); P2 retest apre >= 30 op 90% -> NO (sbagliata); P5 una variante passa tutti i cancelli 10% -> no (giusta). 1/3.
## Non misurato: unicita (ingressi in comune), PF retest, effetto di trigger 150/500 e della scadenza 2 ore (passate V2-V6 mai lanciate).
## Strade (decide Claudio): (a) sonda breve R41b = 4 passate di 1 mese a 1 minuto (retest trigger 50/150/500 + controllo) per vedere se un trigger piu largo viene accettato; poi, se funziona, confrontare il retest con il controllo DELLA STESSA TestVersion (deviazione dichiarata dal gate 1); (b) chiudere: build di prova di Wim, controllo non riproducibile, retest rifiutato; aspettare la funzione nella versione normale (9.99 e successive). Nessuna soglia modificata. R39/R40 davano 0/21 varianti uniche.
