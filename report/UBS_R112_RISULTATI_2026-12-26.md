# UBS R112 - petrolio Friday-safe + hard SL: risultato (26/12/2026)

**Cosa e:** i tre set petrolio che avevano passato il controllo con ingressi casuali (P19, P24, P35) rifatti con la chiusura del venerdi (`FridayEnd=20:30` BCM, `KillOpen=true`) su `USOILD_T` (storico Dukascopy 2012-2026), piu una prova sull'hard SL. Zip `ANNO_ORO_GRADINI_UBSR112_20261226_1340`, 21/21 passate valide. Criteri e previsioni scritti prima: `UBS_R112_CRITERI_2026-12-26.md`. Parser `backtest_pipeline/ubs_r112_parse.py`, controllo buchi `ubs_r112_buchi.py`, dati `UBS_NOTTE/RISULTATI_R112_2026-12-26.csv` e `R112_BUCHI_VENERDI_2026-12-26.txt`. Controlli N = passate di R111 (stessi set senza venerdi).

## Risultato per set (aggregato blocchi a-d 2012-08/2024, e blocco k 09/2024-11/2026)
| Set | Op F / N | PF F / N | Netto F / N | PF F per blocco a b c d k | PF con +1/4 spread, +1/2 spread | Weekend non festivi (F) | G2 | G3 |
|---|---|---|---|---|---|---|---|---|
| P19 (H1) | 610 / 658 (0,93) | 1,204 / 1,263 | 202 / 278 (0,73) | 1,16 1,13 1,35 1,21 1,64 | 1,125 / 1,050 | 0 | passa | passa |
| P24 (H1) | 1.134 / 1.163 (0,98) | 1,323 / 1,374 | 783 / 934 (0,84) | 1,46 1,14 1,25 1,34 1,43 | 1,259 / 1,197 | 9 (buchi dati) | passa | passa |
| P35 (D1) | 398 / 406 (0,98) | 1,332 / 1,385 | 663 / 938 (0,71) | 2,14 1,61 1,28 1,03 1,06 | 1,305 / 1,278 | 9 (buchi dati) | passa (netto 0,71, al limite) | **non passa** (k 1,06; anche N-k 0,98) |

Netti in USD a 0,1 lotti (10 barili). Weekend: nel senza-venerdi (R111) a-d 26 / 107 / 122 posizioni a cavallo, nel blocco k 2 / 10 / 26; con il venerdi nel blocco k **0 per tutti e tre**, e in c-d-k dati migliori 0 non festivi.

## Cancelli
- **G0 passa:** 21/21 valide, nessun ordine rifiutato nei giornali, F-k riproduce N-k (operazioni 0,87 / 0,96 / 0,97).
- **G1 (0 posizioni a cavallo non festive): alla lettera NON passa per P24 e P35 (9 e 9), passa per P19 (0).** Diagnosi (`R112_BUCHI_VENERDI`): **tutte le 18 posizioni cadono su venerdi in cui Dukascopy non ha barre dopo le 20:30 BCM** (ultima barra 15:42-20:29, e il 13/06/2014 zero barre): il tester non ha avuto un tick per far scattare la chiusura. Sono nei blocchi a-c (2013-14, 2017-18, qualita 63-78%); nei blocchi d e k (qualita 91%) zero. Non e un difetto dell'EA, ma il cancello scritto non e rispettato e non lo riscrivo.
- **G2 passa per tutti e tre:** il venerdi costa PF -0,05..-0,06 e netto -16..-29% (P35 71%, appena sopra il 70%).
- **G3: P19 e P24 passano; P35 no** perche il blocco k fa PF 1,06 (il controllo senza venerdi era gia 0,98: non e colpa del venerdi); P35 blocco d 1,03.
- **G4: tutte e 6 le passate H e K sono IDENTICHE al centesimo a F-k** (operazioni, PF, netto): nessuno dei due valori (150 / 1500, 135 / 1350, 270 / 2700) cambia nulla. Il parametro `VirtualSL_Safety_Hardstop_dist` in queste unita e ridondante o non agisce; per sapere se e il livello a essere troppo largo servirebbe un valore stretto (non provato). Non si usa come protezione senza prova.
- **G5 (costo):** a mezzo spread extra P19 1,050 (esattamente al limite 1,05), P24 1,197, P35 1,278.

## Lettura onesta
- **P24** (H1) e il piu solido: regge il venerdi (PF 1,32, 5 blocchi su 5 sopra 1,14), costo del venerdi 16% di netto, mezzo spread extra PF 1,20. Il guadagno resta minuscolo (783 USD in 13 anni a 10 barili = circa 0,7 USD per operazione).
- **P19** regge tutto ma al limite sul costo; **P35** (D1) perde il vantaggio nel 2021-2026 anche senza venerdi.
- L'EA chiude il venerdi dove i dati arrivano: i 14-15 residui di P24/P35 con festivi sono quelli noti.
- Limiti invariati: feed Dukascopy con regola dell'orologio scattata in R111, 1 minuto, spread fisso 0,049, nessuno slippage, storico BCM del petrolio solo dal 2024-09, set di terzi in campione.

**Candidati, non promozione:** nessun set promosso, nessuna categoria B (decide Claudio). Per il funded Standard sarebbe "compatibile" (G0-G3) solo P19 e P24; G1 di P24 non rispettato alla lettera per buchi di dati.

## Previsioni (9/12 giuste)
P1 21 valide (85%) giusta; **P2 (G1 0 weekend, 70%) sbagliata**; P3 P24 passa G2 (50%) giusta; **P4 P35 passa G2 (45%) sbagliata** (passa, netto 0,71); P5 P19 passa G2 giusta; P6 P24 netto F < 85% (0,84) giusta; P7 G3 P24 giusta; P8 H e K entrambi neutri per tutti giusta; P9 H non neutro e K neutro (25%) non avvenuta = giusta; P10 P24 PF >= 1,05 a mezzo spread giusta; **P11 P19 PF >= 1,05 a mezzo spread (35%) sbagliata** (1,0504, al limite); P12 almeno un set compatibile (G0-G3) giusta (P19).

Contatore prove petrolio: +21.
