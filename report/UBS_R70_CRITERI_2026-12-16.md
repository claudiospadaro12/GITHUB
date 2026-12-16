# UBS R70: il trailing TP di GoldenEmily aiuta o peggiora? - criteri e previsioni (scritti PRIMA, 16/12/2026)
**Origine:** sul conto FTMO il 16/12 un sell di GoldenEmily MEDIO (0,39 lotti a 3651,72) e' stato chiuso a 3662,08 con commento `[tp 3662.42]` e risultato -379,54. Dai parametri del set (`Exit_stop` 4500 = 45 USD, `Exit_limit` 1600 = 16 USD, `Exit_TrailTP_Start` 800, `Exit_TrailTP_size` 225) e' coerente con un trailing TP che avvicina l'uscita quando il prezzo va contro e la chiude in perdita piccola invece che allo stop da 45 USD. **Il significato esatto dei due parametri NON e' verificato** (nessun manuale nel repo): questa prova misura l'EFFETTO, non conferma il meccanismo.
**Set:** `GoldenEmily_MEDIO_F.set` di R25, byte identico (venerdi 20:30, hard SL, StartLots 0,41, Risk=0), nel zip `UBS_R70_SET.zip`. XAUUSD H1, deposito 80.000, motore UBS 9.5, BCM, terminale principale.
**Varianti (un solo parametro cambia):** C0 = come da R25; OF = trailing TP spento (`Exit_TrailTP_Start=99999`: non si attiva mai, a prescindere da come e' definito); S4 = Start 400; S12 = Start 1200. `Exit_TrailTP_size` invariato.
**Passate (12):** A 1 minuto 2013-2015 e B 1 minuto 2020-2026.10 per C0, OF, S4, S12 (8); T tick reali 2025-01..2026-11-13 e U 1 minuto stessa finestra per C0 e OF (4). Stima 2-3 ore.
**Riferimento R25 (C0):** A 324 op, PF 1,44, netto +13.533,85, DD 4,36%; B 704 op, PF 2,00, netto +49.395,54, DD 4,77%.

## Cancelli (soglie non modificabili dopo i risultati)
- **G0 validita:** 12/12 passate valide; qualita storico >= 90% (A, B, U) e >= 95% (T).
- **G1 riproduzione:** C0A e C0B danno operazioni entro +-3% e PF entro +-0,05 da R25. Se no, il resto non e' interpretabile.
- **G2 la leva e' attiva:** OF differisce da C0 di almeno 1% nelle operazioni o 0,03 nel PF in A o in B. Se identico al centesimo, il parametro e' inerte o la sua semantica non e' quella ipotizzata: nessun verdetto.
- **Verdetto sul trailing TP (solo se G0-G2 passano):** AIUTA se PF(C0) >= PF(OF) + 0,05 sia in A sia in B; PEGGIORA se PF(OF) >= PF(C0) + 0,05 sia in A sia in B; altrimenti NEUTRO. Il DD, il netto e il giorno peggiore sono riportati accanto.
- **Leva migliorativa (S4, S12):** PF >= PF(C0) + 0,10 in A e in B con >= 70% delle operazioni di C0. **Niente viene adottato dalla sola prova**: un cambio a un set vivo richiede conto piatto, stesso magic e commento, una conferma a tick e la decisione di Claudio.
- **Tick:** C0 a tick (T) con PF >= 1,15 e rapporto T/U >= 0,75; il verdetto a tick (C0T contro OFT) va nella stessa direzione di quello a 1 minuto di B.
- **Informativi (non cancelli):** quota di chiusure con commento `tp` e profitto negativo in C0, perdita media di quelle chiusure, quante operazioni attraversano il weekend.

## Previsioni (probabilita che si verifichino)
- **P1** C0 riproduce R25 (G1): **85%**.
- **P2** OF differisce da C0 (G2): **90%**.
- **P3** Verdetto AIUTA: **55%** (il set e' di Wim, ottimizzato in campione sul periodo che testiamo).
- **P4** Verdetto PEGGIORA: **20%**.
- **P5** Il DD in equity di OF e' maggiore di quello di C0 sia in A sia in B: **55%**.
- **P6** Almeno una fra S4 e S12 e' leva migliorativa (+0,10 in A e B): **15%**.
- **P7** In C0 almeno il 10% delle operazioni chiude con commento `tp` e profitto negativo: **60%** (non misurabile se i commenti dei deal non riportano il livello).
- **P8** Rapporto PF(C0T)/PF(C0U) >= 0,75: **75%**.
- **P9** Il verdetto a tick (C0T contro OFT) ha lo stesso segno di quello a 1 minuto di B: **65%**.

## Limiti dichiarati
Set di terzi, ottimizzato da Wim in campione; 12 passate, 4 varianti di un solo parametro; il 2013-15 e un oro in calo, il 2020-26 un oro in rialzo; la semantica del trailing TP e' dedotta dai nomi; il trade del 16/12 e' un solo caso. Nessun consiglio su taglie.
