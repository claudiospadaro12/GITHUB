# UBS R35 - varianti NOSTRE dei set oro utilizzabili di R34A (07/12/2026): criteri e previsioni scritti PRIMA dei numeri

**Perche:** R34A ha mostrato che 10 set oro su 13 del pacchetto TMGM di malek passano i cancelli (`UBS_R34A_RISULTATI_2026-12-07.md`). Claudio (07/12) vuole **i set nostri per tutti** ("non voglio lasciare nulla in giro"): R35 e il passo 'come al solito' = controllo + 6 varianti congiunte +-20% per set; poi i set PROP/MEDIO/ALTO con magic e commento propri (R37, nome scelto da Claudio) per i set che reggono. Ordine chiesto: ndre_h, goldreaper_8006, kp_goldnew_a, liveport_d, poi goldtradepro_a_9001 e Zairex_c; la riga C aggiunge gli altri 4 utilizzabili.

**Tre righe (un tester alla volta, principale BCM chiuso; zip dei set `UBS_R34_SET.zip` gia sul Desktop da R34; deposito 100.000, 0,1 lotti, `Risk=0`, EA UBS 9.5; stessi parametri di R34A):**
- **R35A (76 passate, 15-25 h):** ndre_h (H1), goldreaper_8006 (H1), kp_goldnew_a (D1), liveport_d (D1).
- **R35B (38 passate, 8-12 h):** goldtradepro_a_9001 (D1), Zairex_c (D1).
- **R35C (76 passate, 15-25 h):** kp_goldnew_c (D1), goldtradepro_a v7 (D1), goldreaper_8005 (H1), daytradepro_main (D1: e Daytrade Pro, escluso dalla flotta; misurato solo per completezza).
Per ogni set: 6 varianti congiunte (seed 20261207 + indice) con i 10 parametri del motore S/R perturbati +-20% (`ST1_HL_strength_L/R`, `ST1_countback`, `ST1_MinDist_to_HL`, `ST1_UpDiff`, `ST1_DownDiff`, `Exit_stop`, `Exit_limit`, `Exit_TrailSL_size`, `Exit_TrailSL_Start`; almeno 5 parametri realmente cambiati per variante: sui D1 `HL_strength` vale 2-4 e `DownDiff` 0 in kp_goldnew_a restano uguali per arrotondamento) x 3 finestre: A 1 minuto 2004-2011, B 1 minuto 2012-2019, T tick reali 2025-01..2026-11; il **controllo** (set originale) si rilancia solo su T (verifica della riproduzione), A e B del controllo = valori di R34A.

## Cancelli (scritti prima, soglie invariate)
1. **Controllo riprodotto su T** (operazioni entro +-3% e PF entro +-0,03 da R34A), altrimenti la riga non vale per quel set.
2. **Variante utilizzabile:** PF >= 1,15 in A e in B (>= 30 operazioni ciascuna) E T tick PF >= 1,15 (>= 15 operazioni se D1, >= 30 se H1) E T >= 0,75 x PF T del controllo.
3. **Set (famiglia) promosso:** >= 4 varianti utilizzabili su 6.
4. Il blocco C (2020-26) non si rilancia per le varianti: T lo rappresenta (stesso regime). Nessun cancello di correlazione (Claudio 03/12).

## Previsioni (prima dei numeri)
P1 controllo T riprodotto per tutti i 10 set: 85%. P2 ndre_h promosso (>= 4/6): 55%. P3 goldreaper_8006 promosso: 50%. P4 kp_goldnew_a promosso: 55%. P5 liveport_d promosso: 50%. P6 almeno 6 dei 10 set promossi: 45%. P7 il blocco B (2012-19) e il vincolo che boccia piu varianti: 70%. P8 PF T mediano delle varianti sotto quello del controllo (il T dei controlli e contaminato dalla scelta di malek): 65%. P9 almeno un set con tutte e 6 le varianti utilizzabili: 40%.

## Limiti dichiarati
1. **Set di Wim/community, in campione per l'IS di Wim 2012-23 (B) e per la scelta di malek (T):** le varianti sono set unici ('nostri' per nome e magic, non per idea), non miglioramenti (R4: l'ottimizzazione non batte i controlli).
2. **Stessa famiglia di mercato (oro):** 6 dei 10 set sono D1 della stessa famiglia 'oro D1 di Wim' di GoldJack; le varianti di un set sono un solo edge (R19, R22d, R31: correlazione fra varianti 0,7-0,98).
3. Il 1 minuto gonfia i set veloci H1 (1,8-2,7x): per H1 il giudice e T a tick.
4. Fusi orari dei set (`Time_Source=2`) e chiusura del venerdi/hard SL non toccati: R37 (set PROP/MEDIO/ALTO) li aggiunge e li misura.
