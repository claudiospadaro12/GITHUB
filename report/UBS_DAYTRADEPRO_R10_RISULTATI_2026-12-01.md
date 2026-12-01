# R10: Daytrade Pro EURUSD J008 e USDJPY J037, robustezza e varianti (01/12/2026, zip `ANNO_ORO_GRADINI_UBSR10_20261201_2029`)
61 passate a 1 minuto 2005-2012, 0,1 lotti, UBS 9.5. Dati: `UBS_NOTTE/RISULTATI_R10_2026-12-01.csv`. Criteri (scritti prima): `UBS_DAYTRADEPRO_R10_CRITERI_2026-12-01.md`.
| | EURUSD J008 | USDJPY J037 |
|---|---|---|
| Controllo (deve ridare R9) | **2,25 / 378 op: RIPRODOTTO** | **1,42 / 341 op: RIPRODOTTO** |
| Vicini +-20% (1 parametro) con PF >= 1,20 | **23/23** (PF 1,58-2,80, mediana 2,26) | **24/24** (PF 1,20-1,75, mediana 1,42), nessuno in perdita |
| Robustezza (>= 70%) | **PASSA** | **PASSA** (il piu basso e 1,20 esatto: margine nullo su Exit_stop -20%) |
| Varianti congiunte utilizzabili (>= 4/6) | **6/6** (PF 1,93-3,44, 339-488 op) | **5/6** (1,42 / 1,32 / 1,85 / 1,20 / 1,80; la sesta 1,18) |
**Previsioni:** P1 controlli riprodotti CORRETTA; P2 robustezza CORRETTA per entrambi; P3 >= 4/6 congiunte CORRETTA per entrambi; **P4 (congiunte con PF mediano inferiore al controllo) SBAGLIATA**: EURUSD mediana 2,46 contro 2,25, USDJPY 1,56 contro 1,42 (le varianti non peggiorano: il set di Wim non e un massimo isolato; ma nessuna e stata scelta sul PF).
**Lettura:** entrambi i set sono robusti ai parametri nel 2005-12 e le varianti sono set DIVERSI e utilizzabili. USDJPY e piu fragile (PF vicino al cancello, calo recente noto). **Limiti:** stessa finestra del R9 (non vergine); 1 minuto; i vicini sono in-sample; tick 2025-26 non ancora misurato per le varianti (R11); stop virtuali senza hard stop; set di Wim; la riga con 13 parametri insieme ha funzionato.
**Set creati** (magic e commento propri, valori delle varianti congiunte, lotto invariato dal set base): `forward_demo/DAYTRADEPRO_VARIANTI/DTP_EURUSD_V0_base + V1-V6` (magic 977100-977106, commento `DTP EURUSD Vn`) e `DTP_USDJPY_V0_base + V1-V5` (977200-977205). **Non usarli prima di R11 (tick 2025-26).**
