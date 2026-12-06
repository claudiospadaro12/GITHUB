# UBS R27 - set NOSTRI di hangsan_JPYc ("HangsanJPY" provvisorio): RISULTATO (06/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR27_20261206_1705`, 12 passate: **9 valide, 3 non valide** (vedi B). Parser `backtest_pipeline/ubs_r27_parse.py`, analisi `ubs_r27_analisi.py`, dati `UBS_NOTTE/RISULTATI_R27_2026-12-06.csv` e `ANALISI_R27_2026-12-06.csv`. Cancelli e previsioni scritti prima: `UBS_R27_CRITERI_2026-12-06.md`.

## A - set nostri a 1 minuto (8 passate, deposito 80.000): TUTTI I CANCELLI PASSATI
| set | W1 2013-19 PF / op / netto / DD su 80k | W2 2020-26 PF / op / netto / DD su 80k |
|---|---|---|
| originale R22 (riferimento) | 1,73 / 129 | 2,13 / 133 |
| MEDIO_H (solo hard SL) | 1,73 / 129 / +19.088 / 8,98% | 2,13 / 133 / +24.242 / 4,84% |
| PROP (hard SL + venerdi) | 1,83 / 124 / +8.380 / 3,61% | 2,10 / 131 / +10.396 / 2,10% |
| MEDIO (hard SL + venerdi) | 1,83 / 124 / +18.871 / 8,15% | 2,10 / 131 / +23.410 / 4,74% |
| ALTO (hard SL + venerdi) | 1,83 / 124 / +31.469 / 13,58% | 2,10 / 131 / +39.033 / 7,89% |

1. **Hard SL neutro: PASSA.** MEDIO_H = originale al centesimo (1,73/129 e 2,13/133).
2. **Chiusura del venerdi: PASSA.** PF 1,83 e 2,10 (>= 1,20), operazioni 96% e 98% di MEDIO_H, netto -1% / -3%. **0 posizioni attraverso il weekend**: le sole 2 segnalate sono la vigilia di Natale 2015 (24/12 -> 28/12, mercato chiuso) e un ingresso della domenica sera 2021-09-26 23:06 (apertura mercato, non attraversa niente). **Senza la guardia (MEDIO_H) 5 operazioni su 129 e 6 su 133 attraversano il weekend** (circa 4%): il set e' quasi intraday, la guardia costa poco. (Correggo la mia nota "D1 con weekend": l'attraversamento reale e' ~4% delle operazioni.)
3. **DD contro l'obiettivo (equity USD / 80.000) PASSA:** PROP 3,61% / 2,10% (obiettivo 3% = 1,20x / 0,70x), MEDIO 8,15% / 4,74% (obiettivo 6% = 1,36x / 0,79x), ALTO 13,58% / 7,89% (obiettivo 10% = 1,36x / 0,79x): tutti fra 0,5x e 1,6x, ordine PROP < MEDIO < ALTO, PF identico fra i profili (lotto lineare, netto x2,25 e x3,75). Peggior giorno ALTO -2,35% (W1), nessun profilo oltre 4%. Lotti v1 (0,04 / 0,09 / 0,15) tenuti: nessuna correzione v2 necessaria (nel W1 il DD e' ~1,2-1,4x l'obiettivo, nel W2 ~0,6-0,8x).

## B - tick 2022-24: NON MISURABILE su BCM
- **I tick reali di USDJPY sul server BCM partono dal 05/07/2024** (inizio tick EURJPY/EURUSD/USDJPY 2024.07.05 nel referto): la passata MEDIO_H 2022-24 ha qualita **16%** (le barre prima di luglio 2024 non hanno tick reali), quindi NON e' un test a tick reali: 60 op, PF 1,75 non giudicabili. Controllo originale (CTRLT0) e MEDIO_F (MEDIOFT0) su quella finestra: **KO in 18 secondi** (report vuoto, "some error after pass finished"), non valide e non da ripetere perche la finestra resta senza tick.
- **Tick 2025-26 (valido, 100% ticks reali): MEDIO con venerdi PF 2,14 su 35 operazioni**, +6.126, DD 2,95% (controllo originale R22d 2,21 su 35): la guardia del venerdi non cambia il numero di operazioni (35 = 35) e il PF e' in linea; sul D1 il 1 minuto non gonfia (rapporto tick/1 minuto ~0,95 misurato in R7).
- Conseguenza: il passo "secondo periodo a tick (2022-24)" non e' fattibile con questo feed. Un secondo periodo indipendente resta solo l'hold-out a 1 minuto 2005-12 (R22d/R22e, PF 1,23-1,52), che e' gia misurato. Un feed con tick piu lunghi (altro broker) servirebbe per fare di piu: non disponibile.

## Previsioni
P1 hard SL neutro 80%: GIUSTA. P2 venerdi passa 45%: GIUSTA. P3 DD dei tre profili entro 0,5x-1,6x 40%: GIUSTA. P4 controllo 2022-24 PF >= 1,15: NON VERIFICABILE (nessun tick). P5 MEDIO_F tick 2025-26 PF >= 1,15 70%: GIUSTA (2,14). 4 su 4 verificabili.

## Stato
`HangsanJPY` PROP/MEDIO/ALTO (hard SL 600 punti, venerdi 20:30 BCM, magic 983011-983013) sono **provati nel tester su due finestre a 1 minuto e a tick 2025-26** e passano i cancelli A. Restano: (1) il nome provvisorio da decidere prima dell'uso (commento/magic non si cambiano a set attivo); (2) la versione `FTMO/` con venerdi 21:30 non provata; (3) festivi (Natale, Ringraziamento, Venerdi Santo) da coprire con `ABTG_FestiviGuard` se Standard; (4) demo forward a rischio minimo 3-6 mesi (categoria B, decisione di Claudio); (5) limiti invariati: set community non fuori campione, PF in calo verso il presente (tick 2025-26 2,14 contro W1 1,83), le varianti sono un solo edge. Nessun consiglio su taglie.
