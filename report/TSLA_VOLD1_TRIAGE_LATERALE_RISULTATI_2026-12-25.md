# Triage Tesla `BK_TSLA_VOL_D1ATR` (R108): il laterale 2018 si puo migliorare? — risultati (25/12/2026)

Criteri e previsioni scritti prima: `TSLA_VOLD1_TRIAGE_LATERALE_CRITERI_2026-12-25.md`. Script `ea_triage_routine/adapters/tsla_vold1_trades.py` (log operazioni da R108, tag ER20 D1 causale) e `tsla_vold1_laterale.py`; uscite grezze `TSLA_VOLD1_TRIAGE_LATERALE_RISULTATI_2026-12-25.txt` e `ea_triage_routine/SCARTATI/TSLA_VOLD1_R108_20261225/`. Dati D1 da Dukascopy (split corretti). Costi: spread nei prezzi, commissioni+swap in cost_R.

## STEP 1 e 2 del triage (soglie di `soglie.json`, non toccate)
- **N (come consegnato, 406 op 2017-26): BASELINE_OK** — PF IS 1,85 / OOS 1,67, costo 0,026 R (5% del lordo). Nessun recupero richiesto sul PF. Unica leva che passa: "togliere ore server 16-19" (6 leve testate, 3 informative: rumore, non adottata).
- **S/I (chiusura giornaliera, 440 op): SCARTA** — nessuna leva porta il PF OOS >= 1,05 con >= 100 op.

## D1: il 2018 e caso?
Bootstrap (33 op estratte dagli altri anni di N, 20.000 volte): **P(PF <= 0,73) = 10,8%**, PF mediano 1,66, 5-95% 0,54-4,04. **Il 2018 non e statisticamente anomalo**: con 33 operazioni un anno cosi esce una volta su nove anche se il set non cambia. PF per anno N: 1,60 / **0,73** / 1,51 / 1,07 / 2,16 / 2,83 / 1,70 / 1,55 / 1,22 / 2,16.

## D3: dentro il 2018 (descrittivo)
- **Lato: long 18 op PF 1,38 (+0,48 R), short 15 op PF 0,11 (win 13%, -1,16 R).** Tutta la perdita e dello short. Ma nell'intero log lo short non e sempre debole (IS 1,07, OOS 1,87): "solo long" ha IS 2,51 e OOS 1,49 < baseline 1,67, quindi la leva cade sull'OOS (lezione gia vista in altri set: il lato migliore cambia da periodo a periodo).
- Ora d'ingresso: 25 operazioni su 33 alle 14-15 server (apertura USA), perdite sparse; terzile ER20: basso 19 op PF 0,30, medio 8 op PF 2,01, alto 6 op 0,86.
- Perdenti: 23, di cui 13 short e 10 long.

## D2: leve di regime (causali, soglia = mediana/terzile su 2017-26)
| Leva | PF IS (n) | PF OOS (n) | 2018 (n, PF) | Tolte |
|---|---|---|---|---|
| L1 salta ER20 <= 0,131 | 1,65 (159) | **1,88** (101) | 14, **1,53** | 36% |
| L2 salta prezzo vicino alla SMA50 | **1,83** (128) | 1,62 (71) | 13, 0,79 | 51% |
| L3 salta compressione 20 g | 0,94 (120) | 0,84 (75) | 16, 0,22 | 52% |
Baseline IS 1,76 / OOS 1,71. **Scelta sull'IS: L2** (PF IS piu alto): OOS 1,62 (-0,09), 71 op (< 100), 2018 PF 0,79 su 13 op, toglie il 51%: **non passa**. L1 migliora l'OOS (+0,17) e porta il 2018 a PF 1,53, ma l'IS peggiora (1,65 contro 1,76: non e scelta dal metodo) e il 2018 filtrato ha 14 operazioni (< 15); L3 peggiora tutto. **Nessuna leva "laterale risolto".** (La stessa L1 ha ER_basso come tag: PF 1,62 sull'intero log, quindi un terzile "basso" non e un laterale perdente in generale.)

## Verdetto
**No: il triage non migliora il laterale.** (1) Il 2018 e compatibile col caso (10,8%). (2) Le leve di regime non reggono il cancello IS/OOS; l'unica con un po' di segno (L1) ha ordine IS/OOS invertito e lascia 14 operazioni. (3) Il G3 originale (>= 30 op nel laterale) non si puo raggiungere con un filtro per costruzione. Il G3 resta fallito per mancanza di campione, non per un difetto dimostrato.
Il problema vero del set e un altro (R108): il vantaggio 2024-25 sta in 13 operazioni notturne e la versione compatibile col funded Standard (S/I) ha PF 0,74 in quei due anni; il triage la scarta senza leve.

## Previsioni
| N | Previsione | Esito |
|---|---|---|
| P1 | P(PF <= 0,73) > 5% (75%) | giusta (10,8%) |
| P2 | L1 non migliora il PF OOS di >= 0,05 (80%) | sbagliata (+0,17, ma con IS peggiore) |
| P3 | almeno una leva "risolto" (15%) | giusta (nessuna) |
| P4 | > meta delle perdenti 2018 sono short (45%) | sbagliata (13 su 23 = 57%) |
| P5 | la leva scelta tolse > 30% delle op (25%) | sbagliata (51%) |
Previsioni 2 giuste su 5. Contatore prove Tesla +3 leve + 6 del kill-switch.

## Limiti
Un solo anno laterale (33 op, storico 70% di qualita), ER20/SMA50/compressione scelti da me, soglie sulla distribuzione intera 2017-26, prezzi D1 split-corretti, nessuna prova nel tester. Tesla gia in flotta (Jack, Artu): questo set non aggiunge nulla da qui. Nessun consiglio su taglie.
