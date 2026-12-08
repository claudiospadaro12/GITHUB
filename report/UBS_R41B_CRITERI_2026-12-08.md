# UBS R41b — SONDA: il retest funziona con un trigger piu largo? (08/12/2026, scritto prima dei risultati)
Perche: R41 con RetestTrigger=50 ha dato 0 operazioni (ordini stop limit rifiutati `Invalid price`, errore 4756, 7.847 rifiuti in 15 min) e il controllo breakout non riproduceva R33 (`UBS_R41_RISULTATI_2026-12-08.md`).
4 passate a 1 minuto, NASUSD_T, 2025-01-01 -> 2025-03-01, deposito 80000, stesso set `TV_NasLory_breakout.set`: V0 breakout (EntryModel=1); V3a/V3b/V3c retest (EntryModel=2) con RetestTrigger 150 / 300 / 500, scadenza 0. Timeout 25 minuti per passata (le passate senza operazioni non scrivono il report).
## Cosa misura (NON PF, NON unicita)
- Funziona = la variante apre >= 3 operazioni e i rifiuti `Invalid price` nel giornale sono < 100.
- Il controllo V0 apre >= 5 operazioni (conferma che la finestra ha segnali).
## Previsioni (giusta se p>=50% e avviene, o p<50% e non avviene)
- P1 V0 apre >= 5 operazioni: 90%.
- P2 almeno una fra V3a/V3b/V3c funziona: 45%.
- P3 V3c (trigger 500) funziona: 40%.
- P4 se una funziona, ha MENO operazioni del controllo: 85%.
- P5 V3a (trigger 150) funziona: 30%.
## Dopo
- Se nessuna funziona: R41 chiusa (retest non misurabile nel tester su clone; aspettare la funzione nella versione normale).
- Se una funziona: R41c = confronto retest contro il controllo della STESSA TestVersion (deviazione dichiarata dal gate 1: il controllo non riproduce R33) su 1 minuto 2024-26, cancelli di unicita invariati (ingressi in comune <= 30% entro 5 min, PF >= 1,20, >= 100 operazioni), previsioni scritte prima.
Limiti: 2 mesi, 1 set, build di prova di Wim. Nessuna soglia modificata.
