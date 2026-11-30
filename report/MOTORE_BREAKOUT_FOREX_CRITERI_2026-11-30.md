# Motore di GoldenArtù sul forex: criteri scritti PRIMA dei risultati (30/11/2026)

**Domanda:** il motore (pivot forza 3 / N10 / N20 + filtro compressione + SL/TP in ATR, intraday, OCO) funziona su 10 coppie forex senza ritocchi? Sugli indici NO (29/11).

**Dati:** sul server NON c'e M1 forex completo (la cartella `br` e solo finestre attorno agli eventi). Ci sono H1 BCM 2005-2026 di 10 coppie (`fxh1`). Quindi **motore a barre H1 con regola PESSIMISTA**: nella stessa barra SL prima di TP; nella barra di ingresso conta solo lo SL (mai il TP); entrambi i livelli OCO toccati nella stessa barra: ingresso sul lato con SL piu vicino al close (peggiore) — in pratica: si prende il lato che perde. Giornata = 17:00 New York (server GMT+1 fisso -> fuso NY con ora legale USA).

**Calibrazione obbligatoria (oro):** stesso motore H1 pessimista sull'oro (H1 dai M1 FTMO 2004-26, giornata di calendario come nel simulatore M1). La cella di riferimento M1 ha PF IS 2,04 / OOS 1,70 / HO 2,39. Se il motore H1 pessimista sull'oro da PF di riferimento < 1,3 (troppo pessimista), il verdetto sul forex vale solo come "non smentito/smentito a minimo"; se >= 1,3 il verdetto e pieno.

**Celle:** le 45 celle dell'oro invariate (`MOTORE_BREAKOUT_D1_V2_PLATEAU_NULL_2026-11-29.csv`); riferimento P3, filtro, SL 1,0 ATR, TP 3R, senza BE. Nessuna ottimizzazione.

**Costi forex (spread tipico x 1,5 per scorrimento, in pip):** EURUSD 1,2, GBPUSD 1,5, USDJPY 1,5, AUDUSD 1,5, USDCAD 2,0, USDCHF 2,0, NZDUSD 2,2, EURGBP 1,8, EURJPY 2,2, GBPJPY 3,5. Stress: costo zero e costo x2.

**Cancelli per coppia (cella di riferimento, 2005-26):** PF netto >= 1,20; >= 100 operazioni; >= 60% anni positivi; rango contro 100 ingressi casuali (stessi giorni, barra e lato casuali, ingresso all'open) >= 95; mediana delle 45 celle PF >= 1,10. **Il cestino passa se >= 3 coppie su 10 passano** (le coppie con USD sono correlate: lo dichiaro nel referto). Divisione periodi: IS 2005-2014, OOS 2015-2022, 2023-26 in sola lettura (nessuna scelta fatta su di esso).

**Previsioni (scritte prima):** (P1) il filtro di compressione aiuta meno che sull'oro (oro: PF 1,33 -> 2,00): previsione PF mediano 45 celle 0,85-1,00; (P2) 0-2 coppie su 10 passano; (P3) il lordo (costo zero) e vicino a 1,0 su quasi tutte; (P4) il rango casuale e < 80 per la maggior parte. Se mi sbaglio lo dichiaro.

**Contatore prove:** famiglia 2 = 172 (108+64); questo test aggiunge 0 celle nuove (stesse 45) ma 10 mercati.

**Se passa:** richiedere export M1 delle coppie candidate per la replica fedele. **Se non passa:** la famiglia resta specifica dell'oro e si cerca altro sull'oro (richiesta di Claudio 30/11).
