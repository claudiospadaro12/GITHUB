# Challenge 80.000 con GoldenZoe chiuso il venerdi + Dow `g` + GoldJack (30/11/2026)

Script: `backtest_runner/simulatore/gz_venerdi_portafoglio.py` (stesso della tabella del 28/11, `FRI=0` la riproduce: MIX Fase 1 71% / 139 giorni). 90 partenze settimanali dal 26/09/2024, limiti giornaliero 5% e totale 10%, flottante contato. **V1** = GoldenZoe chiude il venerdi 20:00 e rientra col segnale; **V2** = rientro solo su nuovo breakout. Rischi come il 28/11 (PROP 0,5 / MEDIO 0,9 / ALTO 1,3 % per l'oro). Una sola finestra, oro in rialzo, Dow e GoldJack invariati.

| Combinazione (oro + Dow + GoldJack) | Fase 1 (+10%) base | Fase 1 con V2 | Fase 2 (+5%) base | Fase 2 con V2 |
|---|---|---|---|---|
| PROP | 32% / 420 gg | 33% / 333 gg | 67% / 210 gg | 62% / 168 gg |
| MEDIO | 66% / 210 gg | 62% / 170 gg | 97% / 112 gg | 90% / 99 gg |
| ALTO (Dow ALTO) | 43% / 141 gg, 42 fallite | 58% / 126 gg, 25 fallite | 88% / 67 gg, 11 fallite | 88% / 63 gg, 11 fallite |
| MIX oro ALTO + Dow MEDIO + Jack ALTO | 71% / 139 gg | 67% / 120 gg | 91% / 81 gg | 90% / 78 gg |
| Oro + Dow senza GoldJack, ALTO | 51% / 154 gg, 42 fallite | 44% / 154 gg, 42 fallite | 60% / 77 gg, 36 fallite | 78% / 78 gg, 20 fallite |

V1 e V2 sono quasi uguali (V2 un po' piu veloce). Letture: (1) la chiusura del venerdi non cambia l'ordine di grandezza: le percentuali di passate cambiano di pochi punti (da -9 a +15, dipende dalla combinazione) e i tempi mediani non peggiorano, anzi calano un po' perche le operazioni piu brevi chiudono prima il profitto; (2) dove il rischio e alto (ALTO) il numero di fallite per perdita giornaliera scende (42 -> 25, 36 -> 20): meno flottante tenuto nel weekend; (3) il costo per periodo lungo e quello misurato il 30/11 (R annuo -16%), che qui, su 2 anni di oro in rialzo, si vede poco. **Una finestra e 90 partenze sovrapposte: non e una prova, e un ordine di grandezza.**

**EA modificato:** `mql5/Experts/GoldenZoe_H4.mq5` v1.14 (NON compilato da me): input `InpFridayClose` (false = v1.13 identica), `InpFridayCloseHour` (20), `InpFridayReentry` (1 = rientro solo su nuovo breakout, come V2). Set con chiusura del venerdi: `forward_demo/GoldenZoe_set_PROP_Venerdi.set`, `..._MEDIO_...`, `..._ALTO_...` (magic 972321/22/23, rischio 0,5 / 0,9 / 1,3 come gli originali, VPS non toccato). Da fare prima dell'uso: compilare, prova nel tester oro H4 (confronto con l'attesa: circa 2,2 R/anno contro 2,65, PF 1,39 contro 1,52) e verificare l'ora del venerdi sul server FTMO/broker.
