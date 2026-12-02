# Ichimoku TK con chiusura del venerdi (v3.10): risultati (02/12/2026)
Criteri e previsioni scritti prima: `ICHIMOKU_VENERDI_CRITERI_2026-12-02.md`. EA `mql5/Experts/Gold_Ichimoku_TK_ATR_EA.mq5` v3.10 (NON compilato ne collaudato da me): nuovi input `InpFridayCloseHour/Min` (default -1 = spento = v3.00), `InpFridayNoEntryHour/Min` (default -1); il venerdi, ogni tick, chiude la posizione dopo l'ora indicata (server) e a ogni nuova barra non apre dopo l'ora di stop ingressi. Script `backtest_runner/simulatore/ichimoku_venerdi.py`, challenge `challenge_4ea_ichimoku.py` con `ICHI_FRI=1`, dati `CHALLENGE_4EA_ICHIMOKU_VENERDI_DATI_2026-12-02.csv`.

**Replica Python (oro H1 2004-26, chiusura 20:30 BCM, niente ingressi dopo le 19:30):**
| | Operazioni | PF IS | PF OOS | PF HO | Costi x2 | DD chiuso | Anni + | R totale | Weekend |
|---|---|---|---|---|---|---|---|---|---|
| Base (v3.00) | 2.008 | 1,32 | 1,20 | 1,33 | 1,07 | 47,2R | 70% | 349,7 | 17,2% |
| **Venerdi (v3.10)** | **1.949 (97%)** | 1,35 | **1,13** | 1,27 | 1,07 | 44,1R | 78% | 294,1 (-16%) | **0,1%** |
- PF IS 1,35 sopra il cancello (1,25), **PF OOS 1,13 sotto il cancello (1,15) di 0,02**: la versione venerdi non passa i cancelli di PF; la base li passava. Resta candidato B debole, non una promozione.
- Si perde il 16% del rendimento totale (si tagliano i weekend in trend); il DD chiuso scende, gli anni positivi salgono (78%). Il residuo 0,1% di operazioni oltre il weekend sono venerdi dove il feed non ha barre dopo le 20:00.

**Challenge 80.000 (stessa griglia di 48 combinazioni, 118 partenze 2014-24, stessa regola):** la combinazione migliore resta **Zoe 0,5 + Artu 0,9 + GBPUSD_H 0,9 + Ichimoku PROP 0,15: 118/118 complete, mediana 584,5 giorni (583 senza chiusura), DD 9,9% (9,5%), giorno peggiore 1,95%**, contro 732,5 giorni senza Ichimoku (-20%). Ichimoku MEDIO/ALTO: ancora nessuna combinazione senza fallite (giorno peggiore > 3,5% in 12 casi su 24). A Zoe 1,3 le fallite sulla storia lunga: 59 / 116 / 187 con Ichimoku 0,15 / 0,30 / 0,50 (53 senza). **Gruppo 2025 (gen-giu):** la combinazione migliore completa 15/26 (mediana 326 giorni) contro 25/26 (294) senza la chiusura: nel 2025 il guadagno dell'EA stava proprio nei weekend in trend.
**Previsioni:** P1 (PF IS e OOS sopra i cancelli) SBAGLIATA (OOS 1,13); P2 (PF cala di >= 0,05) giusta (OOS -0,07); P3 (operazioni >= 95%) giusta (97%); P4 (mediana entro +15%) giusta (584,5); P5 (DD non peggiora) giusta.
**Limiti:** orario BCM ricostruito dall'ora legale italiana; chiusura al punto medio della barra 20:00 come proxy delle 20:30; una finestra recente con oro in rialzo; replica Python, set non provati nel tester; Ichimoku e oro come Zoe e Artu (correlazione 0,44-0,49: vantaggio di tempo, non di diversificazione). Nessun consiglio su taglie.
**Da fare sul PC (se Claudio vuole):** compilare v3.10 e provarla nel tester con i set `forward_demo/Ichimoku_set/Ichimoku_set_*_Venerdi.set` (riga da preparare).
