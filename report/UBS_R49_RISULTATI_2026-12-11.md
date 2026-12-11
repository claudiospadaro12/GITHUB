# UBS R49: ZoeNikkey (JP225 C15 nostro) nel tester con venerdi e hard SL, risultati (11/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR49_20261211_1356`, 12/12 passate valide (qualita 99% a 1 minuto, 100% a tick). Criteri e previsioni scritti prima: `UBS_R49_CRITERI_2026-12-11.md`. Parser `backtest_pipeline/ubs_r49_parse.py` (corretto: il job 'NA' veniva letto come NaN da pandas), dati `UBS_NOTTE/RISULTATI_R49_2026-12-11.csv`. 225JPY H1, deposito 80.000, A = 1 minuto 2024-01..2026-11 (storico BCM dal 26/09/2024), T = tick reali dal 2025-01.

| Passata | PF | Op | Netto | DD equity su 80k | Peggior giorno chiuso | Weekend |
|---|---|---|---|---|---|---|
| PROP A / T | 1,25 / 1,38 | 235 / 207 | 2.377 / 2.914 | 2,65% / 1,75% | -0,37% / -0,29% | 1 / 1 |
| MEDIO A / T | 1,25 / 1,38 | 235 / 207 | 4.810 / 5.888 | 5,33% / 3,52% | -0,74% / -0,58% | 1 / 1 |
| ALTO A / T | 1,25 / 1,38 | 235 / 207 | 7.995 / 9.814 | 8,94% / 5,91% | -1,24% / -0,97% | 1 / 1 |
| N (MEDIO, senza venerdi, hard SL 0) A / T | 1,26 / 1,33 | 246 / 218 | 5.469 / 5.718 | 6,27% / 4,10% | -0,94% | 23 / 19 |
| H12 (hard SL 1200) A / T | identico a N | | | | | |
| H60 (hard SL 60000) A / T | identico a N | | | | | |

## Cancelli
1. **N riproduce R48: SI** (A 1,26/246 contro 1,25/246; T 1,33/218 contro 1,32/218).
2. **Hard SL neutro: SI.** H12 e H60 identici a N al centesimo (stesse operazioni, netto 5.469,29 / 5.717,58). Nessuna delle due unita ipotizzate taglia i trade: l'unita 0,01 di prezzo (1200 = 12 punti-indice) avrebbe tagliato tutto, quindi il parametro e in punti del simbolo (o non agisce). **Non provato che protegga:** gli ordini hanno gia SL e TP veri sul broker (es. buy stop 39.024 con SL 38.552 e TP 39.732 nel report), come per DowCla in R29: l'hard SL e ridondante.
3. **DD su 80.000: SI.** A 0,88 / 0,89 / 0,89 x gli obiettivi 3 / 6 / 10%; T 0,58-0,59x (finestra piu corta, banda 0,5-1,2); ordine PROP < MEDIO < ALTO; linearita sul netto (1 : 2,02 : 3,36 contro lotti 1 : 2 : 3,34).
4. **PF con venerdi: SI.** MEDIO A 1,25 contro N 1,26, operazioni 95,5% (>= 90%); T 1,38 contro 1,33; tutti e tre i profili >= 1,15 in A e T. Costo del venerdi sul netto A -12% (4.810 contro 5.469), T +3%.
5. **Weekend: SI.** 1 sola posizione a cavallo del sabato per passata = giovedi 17/04/2025 17:26 -> lunedi 21/04 07:42 (Venerdi Santo, mercato chiuso: caso FestiviGuard "giovedi prima del Venerdi Santo" 21:30). N ne ha 19-23.
6. **Peggior giorno chiuso: SI.** ALTO -1,24% (< 4%), MEDIO -0,74% (< 3%); flottante non incluso.

**Lotto reale = circa 0,64 x StartLots** (mediana 4,7 / 9,4 / 15,8 lotti a 7,3 / 14,6 / 24,4; massimo 26 nel profilo ALTO): scala col prezzo, come NasLory. Tutti i cancelli sono stati rispettati a StartLots 7,3 / 14,6 / 24,4: **nessuna correzione dei lotti (v2) necessaria.**

## Previsioni: 10 su 10 giuste
P1 giusta (N riproduce), P2 giusta (H12 e H60 identici, 55%), P3 giusta (H60 non differisce, 30%), P4 giusta (H12 non differisce, 20%), P5 giusta (DD A in banda, 50%), P6 giusta (DD T in banda, 60%), P7 giusta (PF entro +-0,15), P8 giusta (weekend <= 2), P9 giusta (ALTO < 4%), P10 giusta (PF >= 1,15 ovunque).

## Limiti
Set di Ba Sa in gran parte in campione (IS 2021-25); 26 mesi con il Nikkei da 39.000 a 66.000 (il lotto scalato col prezzo e il DD per lotto non sono stabili: se l'indice scende i lotti salgono); un solo edge (C15 = C11); tick 2025-26 contro 1 minuto: rapporti non rilevanti qui (PF tick >= 1 minuto). Il tester BCM non prova il feed FTMO: `JP225.cash` ha contratto e valore per punto uguali al BCM (0,0573 EUR/punto/lotto), point 0,01 contro 1,0; versione `FTMO/` (hard SL 120000, venerdi 21:30) non provata; margine per lotto di JP225.cash non misurato (mercato chiuso al controllo del 11/12). Nessun consiglio su taglie.
