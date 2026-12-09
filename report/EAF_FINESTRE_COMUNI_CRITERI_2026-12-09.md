# R43, 4 EA nostri da zero sulle stesse finestre (criteri e previsioni scritti PRIMA, 09/12/2026)
**Cosa:** GoldenZoe_H4 v1.14, GoldenArtu v1.03, ClauBigben (= EAF_RSIPB_GBPUSD_H), GoldichiClau (= Gold_Ichimoku_TK_ATR_EA v3.10, logica identica alla v3.11) nel tester BCM principale, deposito 80.000, rischio di produzione (Zoe 0,5%, Artu 0,9%, ClauBigben 0,5%, GoldichiClau 0,15%), chiusura del venerdi con orari BCM (= FTMO meno 1 h), Shield/Guardian spenti. Finestre come gli altri EA: A 2013-2015 (1 minuto), B 2020-2026.11 (1 minuto), T tick reali 2025-2026.11. 12 passate, jobs `ea_factory/jobs/nostri_finestre.csv`, runner `backtest_pipeline/righe/EAF_RUN_nostri_finestre.ps1`. Nessun EA da installare (gia compilati sul principale da pilota 1, M6, GoldenArtu v1.03, Ichimoku v3.10).
**Non incluso:** NasLory (Nasdaq nativo solo da 09/2024: A e B impossibili; resta R36 su `NASUSD_EXT_T`, qualita 0%).
**Confronto, non cancelli:** nessuna promozione dalla R43; serve solo per mettere PF, DD (% su 80.000) e peggior giorno sulla stessa finestra di R25/R37.
**Previsioni (probabilita che siano GIUSTE):**
- P1 GoldenZoe ha PF B > 1,40 e PF A < PF B: **75%**.
- P2 GoldenArtu ha PF A < 1,40 (30 operazioni in 27 mesi: nel 2013-15 poche e instabili): **65%**.
- P3 ClauBigben (GBPUSD H4) ha PF A e B entrambi >= 1,15 ma tutti sotto 1,6: **60%**.
- P4 GoldichiClau ha PF A < 1,20 (oro in calo): **60%**.
- P5 almeno 2 dei 4 EA hanno PF tick T piu alto del PF B (come nei set UBS): **45%**.
**Limiti:** orari equivalenti BCM, non il feed FTMO; lotti a rischio percentuale (non lotti fissi dei set UBS: il DD non e confrontabile alla lettera con le taglie PROP/MEDIO/ALTO); costi/swap BCM di oggi su prezzi vecchi (oro 2013-15: swap sovrastimato, come in pilota 1: si ripesa al 5,5%); una sola finestra per regime.
