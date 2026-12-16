# Midas col CICLO VERO: risultati (16/12/2026)

Criteri e previsioni scritti prima: `MIDA_CICLO_VERO_CRITERI_2026-12-16.md`. Script `backtest_runner/simulatore/mida_ciclo_vero.py` (= `mida_7e9.py` con solo cy1/cy5/cy15 sostituiti dal ciclo vero di `PL_CICLO_HTF_V08_8`, export tester BCM `CICLOLUNGO_20261216_203251`), dati completi `MIDA_CICLO_VERO_RISULTATI_2026-12-16.txt`. Oro FTMO M1, costo 0,35 $ a giro, IS 2018-22 / OOS 2023-24 / HO 2025-26.

## 1. Cancelli di validita
- **G0a orologio: FALLITO alla lettera.** Mediana |chiusura M15 BCM - FTMO| 0,04 $ (soglia 0,5: ok); correlazione dei rendimenti M15 0,961 all'offset della regola contro 0,76-0,81 a +-1 h (ok; stagione solare USA 0,986 contro 0,984 a +1 h: poco decisiva, estiva 1,000 contro 0,94); **95 percentile 2,72 $ (soglia 1,5: FALLITO)**. L'allineamento orario e giusto (nessuna traccia di sfasamento), il p95 viene dal rumore dei prezzi di chiusura fra i due feed nel 2020-24 (p95 3,7-4,0 $; 2018-19 1,7-1,8; **2025-26 0,14-0,25**). Per regola scritta i risultati non si giudicano: si leggono come INFORMATIVI. Il verdetto non cambia (nessun candidato).
- **G0b identita: passato.** Sovrapposizione con l'export del 16/12 sera: M15 9.940 righe, M5 29.819, M1 42.840, identiche al 100% (max differenza 0).
- **G0c copertura: passato.** 99,80-99,82% delle barre M1 di ogni finestra con cy1, cy5 e cy15 presenti.
- Informativo: concordanza di segno ricostruzione/vero **79-81%** (M1 80,4, M5 79,6, M15 79,2 in W6), non 92-93%: la ricostruzione era meno fedele di quanto stimato.

## 2. Risultati V4a (cicli M1+M5+M15 allineati, ciclo vero)
PF lordo (a costo zero) | PF netto (0,35 $) | sumR a costo zero, n operazioni:
| cella | IS | OOS | HO |
|---|---|---|---|
| **S7** 08:00-10:00 srv (07:00-09:00 IT) | 1,08 / 0,32 / +2,7R, n 76 | 1,11 / 0,55 / +2,3R, n 43 | **0,89** / 0,58 / **-1,2R**, n 23 |
| W6 07:30-10:00 srv (06:30-09:00 IT), post hoc | 1,20 / 0,36 / +8,6R, n 100 | 1,50 / 0,70 / +10,0R, n 49 | 1,36 / 0,88 / +4,4R, n 30 |
| A 07:30-08:00 | 1,90 (n 26) | 7,70 (n 7) | 7,10 (n 8) |
| B 10:00-11:00 | 0,84 | 0,92 | 0,38 |
| C 08:30-10:30 | 0,89 | 1,01 | 0,72 |
| D 07:30-09:30 | 1,27 | 1,82 | 1,32 |
Senza ciclo (V4c): S7 lordo 0,84 / 1,12 / 1,25 (n 238/103/48, sumR0 -19,0 / +5,8 / +5,4); W6 0,87 / 1,02 / 1,82. Candele HA (informativo): S7 0,98 / 0,90 / 0,97, W6 1,13 / 1,29 / 1,54.
- **Il ciclo vero aggiunge davvero** a IS: S7 +0,24 (0,84 -> 1,08), W6 +0,33 (0,87 -> 1,20): toglie circa 2/3 dei segnali e quelli che restano sono meno peggiori.
- **Costi:** a 0,12 $ (spread dichiarato da un altro utente): W6 PF 0,82 / 1,16 / 1,18 (sumR -9,6 / +3,7 / +2,3); S7 0,74 / 0,87 / 0,77. A 0,35 $ il costo vale circa 0,4R per operazione contro un vantaggio lordo di 0,03-0,09R.

## 3. Criterio di sopravvivenza (S7) e verdetto
- Sopravvive solo se PF lordo > 1,05 in IS, OOS e HO E sumR a costo zero > 0 nei tre periodi. **S7 NON sopravvive** (HO lordo 0,89, sumR0 -1,2). Quindi nessun giro "si puo migliorare?" secondo la regola scritta.
- **0 candidate** (netto IS 0,32-0,36, <200 operazioni IS, 0/5 anni positivi). Triage: la leva e il costo, non il segnale.
- W6 (cella scelta guardando i dati): lordo > 1,05 in tutti e tre i periodi, ma e una cella post hoc con 100/49/30 operazioni e un vantaggio di circa 0,09R per operazione che il costo mangia; non e il criterio scritto. Resta un'osservazione, non una promozione.
- Contatore prove Midas 81 -> 97.

## 4. Previsioni (9 su 11 giuste)
P1 G0a passa 90%: **sbagliata** (p95 fallito). P2 identita 85%: giusta. P3 copertura 95%: giusta. P4 concordanza 88-96%: **sbagliata** (79-81%). P5 S7 lordo >1,05 nei tre periodi 35%: non avvenuto, giusta. P6 S7 lordo IS < 1,12 55%: 1,08, giusta. P7 il ciclo aggiunge >= +0,10 50%: +0,24, giusta. P8 segnali diversi oltre 15% 45%: 225 contro 253 (-11%), giusta. P9 <200 operazioni IS 95%: giusta. P10 nessuna cella passa 96%: giusta. P11 sopravvive 30%: no, giusta.

## 5. Limiti
G0a fallito alla lettera (rumore dei prezzi 2020-24, non sfasamento); prezzi standard (la live usa HA); costo fisso; campione piccolo (<=100 operazioni IS); oro in rialzo 2025-26; celle scelte guardando i dati; ciclo esportato solo nelle ore 04-11 server BCM. Midas resta strumento discrezionale con diario. Nessun consiglio su taglie.
