# UBS R57 - varianti NOSTRE di G50561 e Zairex_MT5_longterm_O (13/12/2026): criteri e previsioni scritti PRIMA dei numeri

**Perche:** R56 (`UBS_R56_RISULTATI_2026-12-13.md`) ha mostrato che i due set passano i cancelli sui blocchi storici 2004-2011 e 2012-2019 (G50561 PF 1,66 / 1,27; longterm_O 1,32 / 1,60). G80388 e G80482 sono gia stati trattati in R19. R57 e il passo 'come al solito' (stile R35): controllo + 6 varianti congiunte +-20% per set; poi, per i set promossi, set PROP/MEDIO/ALTO con magic/commento propri, venerdi + hard SL e nome scelto da Claudio PRIMA dell'uso.

**Una riga, 38 passate, stima 8-12 ore** (principale BCM chiuso, `UBS_R34_SET.zip` gia sul Desktop, deposito 100.000, 0,1 lotti, `Risk=0`, EA UBS 9.5, XAUUSD H1).
Per ogni set: 6 varianti congiunte (seed 20261213 + 100 + indice) sui 10 parametri del motore S/R (`ST1_HL_strength_L/R`, `ST1_countback`, `ST1_MinDist_to_HL`, `ST1_UpDiff`, `ST1_DownDiff`, `Exit_stop`, `Exit_limit`, `Exit_TrailSL_size`, `Exit_TrailSL_Start`; almeno 5 realmente cambiati per variante) x 3 finestre: **A** 1 minuto 2004-2011, **B** 1 minuto 2012-2019, **T** tick reali 2025-01..2026-11-13. Il controllo (set originale) si rilancia solo su T (riproduzione); A e B del controllo = R56, T del controllo = R34C (G50561 1,79/185 op; longterm_O 4,60/203 op).

## Cancelli (invariati rispetto a R35)
1. **Controllo riprodotto su T:** operazioni entro +-3% e PF entro +-0,03 da R34C (la finestra T e la stessa di R34C), altrimenti la riga non vale per quel set.
2. **Variante utilizzabile:** PF >= 1,15 in A e in B (>= 30 operazioni ciascuna) E T PF >= 1,15 (>= 30 operazioni, H1) E T >= 0,75 x PF T del controllo.
3. **Set promosso:** >= 4 varianti utilizzabili su 6.
4. Il blocco C (2020-26) non si rilancia: T lo rappresenta. Nessun cancello di correlazione.

## Previsioni (probabilita scritte ora)
- P1 controllo T riprodotto per entrambi i set: 85%.
- P2 G50561 promosso (>= 4/6): 45% (il suo blocco B e il piu debole, PF 1,27: le varianti scendono facilmente sotto 1,15).
- P3 longterm_O promosso: 50% (blocchi 1,32 / 1,60, anni negativi 2004-05 e 2018).
- P4 entrambi promossi: 25%.
- P5 il blocco B e il vincolo che boccia piu varianti: 65%.
- P6 PF T mediano delle varianti sotto quello del controllo (il controllo ha T di 1,79 e 4,60, ben sopra A/B): 75%.
- P7 almeno una variante di longterm_O con PF T >= 3,0: 55%.

## Limiti dichiarati
1. Le varianti +-20% sono set con parametri diversi ma NON trade unici (80-99% degli ingressi in comune con l'originale, R31/R35/R39/R40); misurano la robustezza, non il rischio ban.
2. Tutto oro: stessa famiglia di mercato della flotta oro; le varianti di un set sono un solo edge.
3. A e B a 1 minuto su H1 gonfiano il PF dei set veloci (fattore mediano 1,24, code fino a 3x): il giudice e T a tick.
4. longterm_O: origine/IS non noti; G50561: IS dichiarato non noto.
5. Fuso orario dei set, chiusura del venerdi e hard SL non toccati: li aggiunge il passo PROP/MEDIO/ALTO.
