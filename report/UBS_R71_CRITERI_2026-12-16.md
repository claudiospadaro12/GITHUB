# UBS R71 - BK_TSLA A e B: si puo migliorare? (criteri e previsioni scritti PRIMA, 16/12/2026)

Regola fissa del 02/12: ogni candidato debole passa dalla domanda "si puo migliorare?". BKA e BKB (Tesla H1, famiglia volatility, set di Wim/Zairex, chiusura giornaliera come R66) sono caduti in R66 solo sulla finestra A 2021-23: BKA PF 1,195 (cancello 1,20, manca 0,005), BKB PF 1,15. In B (2024-26) passano (1,27 / 1,34).

## Disegno
- 2 set (BKA = `R66_BKA_*`, BKB = `R66_BKB_*`, byte identici a `UBS_R66_SET.zip`), versioni S (chiude 20:50 BCM) e I (21:50), TSLAD_T H1, 1 minuto, deposito 80.000, StartLots 10 (come R66), Risk=0.
- 5 parametri, UNO ALLA VOLTA, a -20% e +20% (arrotondati al passo del set; AtrPeriod di BKA = 2 -> 1 e 3): minSize, AtrPeriod, DevFactor, Exit_stop, Exit_limit = 10 leve per set (valori in `UBS_NOTTE/LEVE_R71.csv`). Non provati (dichiarato): VolCandles, VolMaxTrades, Exit_TrailSL_size/Start, Exit_TrailTP_size/Start.
- SOLO la finestra A (2021-01-01 .. 2024-01-01): la scelta delle leve si fa qui; la finestra B 2024-26 resta INTATTA come conferma indipendente (R72) per le leve candidate.
- 4 controlli (A00S, A00I, B00S, B00I) rifatti. Totale 44 passate. Selezione per stagione come R66: operazioni della versione S se l'ingresso e in ora legale USA, I altrimenti.

## Cancelli (scritti prima)
- G0 validita: qualita storico >= 90% in tutte; i 4 controlli riproducono R66 (stesse operazioni, PF +-0,02: BKAAS 421 op 1,19; BKAAI 432 / 1,25; BKBAS 319 / 1,17; BKBAI 320 / 1,21). Se G0 fallisce: nessun verdetto.
- Leva CANDIDATA = PF selezionato per stagione in A >= PF controllo + 0,10 E operazioni >= 70% del controllo E >= 40 operazioni. Se ENTRAMBE le direzioni dello stesso parametro migliorano di >= 0,10: segnata come "sospetto rumore" (il controllo sarebbe un minimo locale).
- Leva DANNOSA = PF <= controllo - 0,10. Le altre sono neutre. Leve con < 70% operazioni segnalate a parte (cambiano la strategia, non la affinano).
- NESSUNA leva si adotta da questo giro: le candidate vanno a R72 (finestra B 2024-26 con la leva, plateau a 3 valori, costi x2, correlazione). Una leva e promossa solo se B non peggiora di oltre 0,10 e PF A >= 1,20 e PF B >= 1,20 con >= 70% operazioni. Soglie non abbassate.
- Contatore prove: BKA/BKB +20 leve (le 5 + 5 parametri x 2 direzioni x 2 set) +4 controlli; con R65/R66 si aggiungono 2 set x 2 versioni gia contati.
- Rumore atteso: con ~430 operazioni la differenza di PF fra due varianti vicine ha una dispersione di 0,05-0,08: per puro caso si attendono 1-3 leve su 20 oltre +0,10. Un risultato con 1-3 candidate non si distingue dal caso senza B.

## Previsioni (probabilita che l'evento accada; punteggio: <50% accaduta = sbagliata, >=50% non accaduta = sbagliata)
- P1 i 4 controlli riproducono R66 (G0): 85%.
- P2 almeno 1 leva candidata su BKA: 55%.
- P3 almeno 1 leva candidata su BKB: 50%.
- P4 4 o piu leve candidate in totale (su 20): 15%.
- P5 le leve dannose sono piu delle candidate: 55%.
- P6 almeno una leva con < 70% delle operazioni (minSize o AtrPeriod): 70%.
- P7 le 4 leve Exit_limit (due set x due direzioni) cambiano il PF di meno di 0,05: 35%.
- P8 almeno una candidata passa poi anche B (R72): non valutabile ora, 30%.

## Limiti dichiarati
Set di terzi, scelti in campione; 1 minuto (non tick); un solo titolo; 5 parametri su 11 attivi; la finestra A e 3 anni (2022 -65% del titolo); leve scelte guardando A, B come conferma.
