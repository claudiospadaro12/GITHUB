# UBS R22 RISULTATI (05/12/2026): forex, argento e US30 di terzi

Zip `ANNO_ORO_GRADINI_UBSR22_20261205_2109` (34 passate, tutte con report valido), parser `backtest_pipeline/ubs_r22_parse.py`, dati `UBS_NOTTE/RISULTATI_R22_2026-12-05.csv`. Criteri e previsioni scritti il 03/12 (`UBS_R22_CRITERI_2026-12-03.md`). Deposito 100.000, lotti dei set (0,1), nessun input imposto.

## Esito: 1 set su 12 passa i cancelli
| Set | Finestra A / W1 / W2 (PF, operazioni) | Cancello | Esito |
|---|---|---|---|
| **hangsan_JPYc** USDJPY D1 | 2013-19 1,73 (129) / 2020-26 2,13 (133); anni positivi 6/7 e 6/7; DD 6,8% / 3,5% | PF >= 1,20 in entrambe, >= 100 op | **PASSA** |
| hangsan_1 USDJPY D1 | 1,19 (226) / 1,56 (222); anni positivi 4/7 | PF >= 1,20 in entrambe | NO (W1 manca di 0,01) |
| gbpusd_a GBPUSD D1 | 1,59 (160) / 1,15 (153) | idem | NO (W2) |
| eurusd_c EURUSD D1 | 1,11 / 1,21 | idem | NO (W1) |
| hangsan_DS XAGUSD D1 | 2013-19: 0 op / 2020-26 1,94 (17 op) | >= 100 op | NO (0 operazioni nel 2013-19, 17 in tutto) |
| hangsan_Kg XAGUSD D1 | 0 op / 4,75 (20 op) | >= 100 op | NO (come sopra) |
| gbpusd_H1 GBPUSD H1 | tick 2025-26 1,03 (243); 1 minuto 2013-19 3,27 (1.167, gonfiato) | tick PF >= 1,15 | NO |
| hangsan_R3 USDJPY H4 | tick 0,97 (78); 1 minuto 1,51 | tick PF >= 1,15 | NO |
| Till U3V12 US30 M15 | tick 0,99 (120); W1 1,16; W2 1,34 | tick >= 1,15 | NO |
| US30_2 D1 | tick 0,52 (108); W1 1,39; W2 0,75 | tick >= 1,15 | NO |
| US30_1 D1 | tick 0,75 (102); W1 1,78; W2 1,10 | tick >= 1,15 | NO |
| US30_M15_h | tick 0,89 (56); W1 0,96; W2 1,10 | tick >= 1,15 | NO |

Hold-out 2024 (qualita 26-49%, poche operazioni): riportato, non giudicato (gbpusd_H1 1,41/138, hangsan_R3 1,83/42, Till 3,22/15, M15_h 4,22/12).

## Previsioni
- P1 (<= 30% dei set passa A): **giusta** (1 su 12).
- P2 (gbpusd_H1 PF A < 1,5): **giusta** (1,03; il 3,27 a 1 minuto 2013-19 e' l'effetto gia misurato del modello a 1 minuto sui set veloci).
- P3 (un indice passa A e fallisce H): **sbagliata** (nessun US30 passa A: 4 tick su 4 sotto 1,15 anche se W1/W2 a 1 minuto mostrano 1,0-1,8).
- P4 (Invalid stops su indici): **non verificata** (gli indici US500/USTEC/DE40 non erano nella riga v1).

## Letture e limiti
- **hangsan_JPYc** e' un set della community (`9637059_hangsan_JPYc`), USDJPY D1, ~20 operazioni all'anno, positivo in 12 anni su 14; 2024 e' l'unico anno 2020-26 in perdita (-1.418), 2025 +2.533, 2026 +3.002 (a novembre). Sullo stesso mercato la famiglia USDJPY D1 di Wim aveva mostrato un calo del PF dal 2024 (R7); qui la tenuta 2025-26 e' migliore ma con 33 operazioni in 23 mesi. D1 a 1 minuto non gonfia (rapporto 0,92-0,95), ma non e' stato fatto il tick 2025-26 ne l'hold-out 2005-12.
- Periodo di costruzione del set non noto: potrebbe coincidere con 2013-26 (non fuori campione).
- D1 tiene posizioni nel weekend (non Friday-safe, come Daytrade Pro/GoldJack D1): per FTMO Standard serve una prova con chiusura del venerdi.
- Argento: 0 operazioni nel 2013-19 per entrambi i set (condizioni del set o storico BCM XAGUSD): non giudicabile, non e un risultato negativo del set.
- US30: il confronto tick 2025-26 contro 1 minuto 2020-26 mostra lo stesso scollamento visto con i Dow `a`/`c`: il 1 minuto non e' una garanzia.

## Prossimi passi possibili (decide Claudio)
1. hangsan_JPYc: tick 2025-26 + hold-out 2005-12 (stile R6/R9), poi 6 varianti +-20% con magic/commento propri (stile R19), correlazione con la flotta e con la famiglia USDJPY D1 di Wim.
2. hangsan_1 (1,19/1,56): borderline per 0,01, con anni positivi 4/7: non promuoverlo, solo riportato.
3. R22-indici (US500/USTEC/DE40): serve il passo preparatorio con i cloni a tick.
