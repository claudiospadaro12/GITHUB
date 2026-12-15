# UBS R66, set Tesla con chiusura giornaliera: risultati (15/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR66_20261215_1727`, parser `backtest_pipeline/ubs_r66_parse.py`, csv `UBS_NOTTE/RISULTATI_R66_2026-12-15.csv` e `CANCELLI_R66_2026-12-15.csv`. Criteri e previsioni scritti prima: `UBS_R66_CRITERI_2026-12-15.md`. 40/40 passate valide, qualita 97%, nessuna posizione aperta a fine corsa.

**Esito: 5 set su 10 passano tutti i cancelli con la chiusura giornaliera (15:50 NY): BK_TSLA C, BK_TSLA D, TSV07, TSV09, SR_H4.** Passa = "passa a 1 minuto senza posizioni notturne"; NON confermato (un feed, nessun tick).

| set | PF A 2021-23 (R65) | PF B 2024-26 (R65) | op A / B | stesso giorno | anni + | esito |
|---|---|---|---|---|---|---|
| BKA | 1,195 (1,24) | 1,27 (1,25) | 432 / 512 | 99,8% | 6/6 | NO per 0,005 (G2) |
| BKB | 1,15 (1,25) | 1,34 (1,38) | 322 / 384 | 99,9% | 5/6 | NO (G2) |
| BKC | 1,20 (1,29) | 1,28 (1,27) | 286 / 403 | 99,9% | 5/6 | passa |
| BKD | 1,25 (1,30) | 1,46 (1,49) | 133 / 206 | 99,7% | 5/6 | passa |
| V02 | 1,32 (1,44) | 1,17 (1,21) | 923 / 958 | 99,7% | 6/6 | NO (B) |
| V07 | 1,45 (1,58) | 1,28 (1,40) | 206 / 250 | 99,6% | 6/6 | passa |
| V09 | 1,41 (1,54) | 1,29 (1,36) | 209 / 262 | 99,6% | 6/6 | passa |
| V12 | 1,28 (1,46) | 1,13 (1,26) | 1.111 / 1.224 | 99,7% | 6/6 | NO (B) |
| SH4 | 1,88 (2,40) | 1,55 (2,43) | 122 / 128 | 100% | 6/6 | passa |
| SD1 | 2,29 (3,14) | 0,65 (1,54) | 31 / 46 | 100% | 1/6 | NO (< 40 op, B 0,65) |

**Come leggere la tabella.** Il PF scende di 0,04-0,13 nei set H1 (0,5-0,9 in SH4/SD1); le operazioni restano ~100% (H1: gli ingressi sono gli stessi, cambiano solo le uscite). Il netto rispetto a R65: BK 76-90%, TSV 46-73%, SH4 36%, SD1 6%. SH4 (H4) perde il 31% delle operazioni (ordini cancellati ogni sera); SD1 (D1) e un set da giorni: la chiusura giornaliera lo distrugge. Le operazioni che passavano la notte erano le piu redditizie, come previsto per i trend.

**Chiusura:** versione S (20:50 BCM) = 0-0,8% di operazioni notturne in tutte le stagioni; versione I (21:50 BCM) con l'ora legale USA non chiude (sessione 20:59): 7-29% notturne. Selezione per data d'ingresso (S in ora legale USA, I altrimenti): >= 99,6% stesso giorno. 0-4 posizioni per set attraversano un weekend (probabili mezze giornate/festivi: 13:00 NY chiude prima delle 15:50; FestiviGuard).

**Costi x2** (altri 11,8 EUR a operazione, A/B): BKC 1,10 / 1,20, BKD 1,12 / 1,35, V07 1,32 / 1,19, V09 1,28 / 1,19, SH4 1,68 / 1,41. BKC e BKD in A scendono a 1,10-1,12 (non e un cancello).

**Famiglie dei 5 passati = 3 edge:** BK_TSLA C/D (breakout H1, corr. mensile 0,69), TSV07/TSV09 (Till, corr. 0,90: un solo edge) e SH4 (S/R H4, corr. 0,02-0,19 con tutti i volatility H1). Media correlazione fra i 10: 0,41.

**Previsioni (scoring: probabilita dichiarata contro esito):** P1 giusta, P2 giusta, P3 giusta (PF mediano scende), P4 SBAGLIATA (25%: ne passano 5), P5 SBAGLIATA (SH4 passa, 45%), P6 giusta (SD1 fallisce), P7 giusta (V12 fallisce), P8 SBAGLIATA (BKD passa, 35%), P9 giusta (tutti >= 69% delle operazioni). **6/9.**

**Limiti:** 1 minuto (non tick: sul Nasdaq il tick perdeva il 20-25%; i set con PF 1,2-1,3 potrebbero scendere sotto 1,15), set di terzi probabilmente in campione, un solo titolo e un solo feed Dukascopy, spread fisso 13 punti, lotto fisso 99, swap BCM, unione per stagione ricostruita da due passate. Non provato: orario 22:50 FTMO, sessione TSLA FTMO 16:35-23:00, margine 30% (99 azioni a 400 USD = circa 40k nozionale per posizione, con piu set insieme il margine pesa), regola FTMO sul funded Standard (chiusura giornaliera ora soddisfatta in teoria).

**Prossimi passi possibili (decide Claudio):** correlazione dei 5 con la flotta; tick Dukascopy 2026 per misurare quanto il 1 minuto gonfia; set PROP/MEDIO/ALTO di un set per famiglia (BKD o BKC, TSV07 o TSV09, SH4) con nome scelto prima dell'uso, hard SL, FestiviGuard, specifiche TSLA FTMO; "si puo migliorare?" sui falliti per un soffio (BKA, BKB).
