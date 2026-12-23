# UBS R97 - RISULTATO: gli altri 7 ORB Master con orologio corretto (23/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR97_20261223_1838` (28 passate, 489 file, copiati con nomi a backslash -> estratti con `/`). Parser `backtest_pipeline/ubs_r97_parse.py` (selezione per data d'ingresso: versione A -1 h con ora solare USA, B -2 h con ora legale USA; DAX con la stessa regola di R75). Dati: `report/UBS_NOTTE/RISULTATI_R97_2026-12-23.csv`, `TRADES_R97_2026-12-23.csv`. Criteri e previsioni: `UBS_R97_CRITERI_2026-12-23.md` (scritti prima).

## Esito: 28/28 passate valide, controllo orologio 7/7, **0 candidati alla lettera dei cancelli**
Qualita 97-100% (tick 99-100%). Lotto 0,1, deposito 80.000; netto in USD sul conto di prova, DD sul chiuso.

| set | 1 minuto op / PF / netto / DD | tick op / PF / netto / DD | tick/1 min (2025-26) | DD tick/1 min | orologio | cancelli |
|---|---|---|---|---|---|---|
| DAX_M15_f | 486 / 1,19 / +192 / 72 | 436 / 1,12 / +122 / 81 | 0,95 | 1,12 | 96% | NO (PF 1 min 1,19 < 1,20; tick 1,12 < 1,15) |
| US500_M15_a | 177 / 1,11 / +65 / 141 | 158 / 0,92 / -43 / 142 | 0,92 | 1,01 | 99% | NO |
| US500_M15_d | 133 / 1,06 / +28 / 145 | 119 / 0,87 / -58 / 153 | 0,90 | 1,05 | 98% | NO |
| USTEC_M15_g | 199 / 1,26 / +133 / 135 | 180 / 1,10 / +50 / 146 | 0,94 | 1,08 | 100% | NO (tick 1,10 < 1,15) |
| US30_M15_c | 118 / 0,77 / -310 / 494 | 108 / 0,73 / -342 / 510 | 1,00 | 1,03 | 99% | NO |
| US30_M15_f | 139 / 1,21 / +151 / 188 | 125 / 0,93 / -55 / 215 | 0,85 | 1,14 | 99% | NO (tick 0,93) |
| **US30_M15_h** | 155 / **1,59** / +299 / 41 | 137 / **1,31** / +159 / 82 | 0,80 | **2,02** | 100% | **NO per il solo cancello 3: DD tick 2,0x contro 1,5x** (PF e rapporto passano) |

**US30_M15_h** e il solo vicino: passa PF 1 minuto, PF tick, rapporto tick/1 minuto e numero di operazioni; cade sul DD a tick (82 contro 41, cioe 0,10% di 80.000 a 0,1 lotti; il 1 minuto copre 2024-26 e il tick 2025-26). Il cancello e scritto prima e non si cambia: resta NON candidato. Se Claudio lo vuole in categoria B e una sua decisione, non una promozione.

## Decadimento (stesso schema di R75)
PF per finestra, 1 minuto / tick: 2025-01..09 poi 2025-10..2026-11. DAX_f 1,41 / 1,30 -> 1,06 / 1,02; US500_a 1,36 / 1,14 -> 0,81 / 0,80; US500_d 1,49 / 1,27 -> 0,69 / 0,65; USTEC_g 1,57 / 1,45 -> 0,97 / 0,92; US30_f 1,49 / 1,18 -> 0,91 / 0,80; US30_h 2,10 / 1,59 -> 1,43 / 1,19; US30_c 1,15 / 1,14 -> 0,58 / 0,59. **Tutti i 7 set peggiorano dal 2025-10; solo US30_h resta sopra 1 in tutte le finestre.** Coerente con DAX_a/c e gli altri ORB Master di R75: l'effetto dei primi 9 mesi del 2025 non si ripete.

## Previsioni (scritte prima): 8 giuste su 9
P1 orologio 7/7 (80%): giusta (min 96%). P2 almeno 1 candidato (30%): non avvenuto, giusta. P3 almeno 3 (5%): giusta. P4 DAX_f come DAX_a (tick 2025-01..09 >= 1,5 e dopo < 1,0): non avvenuto (1,30 e poi 1,02), giusta. P5 i tre US30 tick >= 1,0 (40%): no (c 0,73, f 0,93), giusta. P6 un US500 tick >= 1,15 (30%): no, giusta. P7 USTEC_g tick >= 1,15 (25%): no (1,10), giusta. P8 1 minuto > tick in media (75%): si, 7/7 set, giusta. **P9 versione giusta meglio della sbagliata in >= 70% dei set (60%): 8 celle su 14 (57%), sbagliata.** Nota non conclusiva: nelle finestre con ora legale USA (versione B) la versione "sbagliata" A (-1 h) ha PF migliore su US500_a/d, USTEC_g, US30_f/h (15-28 operazioni ciascuna): campioni piccoli, osservazione post hoc, non cambia il verdetto.

## Limiti
26 mesi, un solo regime; set di Wim ottimizzati su altri periodi/broker; cloni BCM; DD sul chiuso (non flottante); i tre US30 sono varianti vicine (correlazione con DowCla, ScalpTommy e DowMax non misurata); weekend/chiusura del venerdi non misurati. Contatore prove famiglia ORB Master +28 passate (14 set-versione). Famiglia ORB Master di Wim chiusa senza candidati (R30, R75, R97), con US30_M15_h come quasi-candidato.
