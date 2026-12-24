# Giorno peggiore con il FLOTTANTE al minuto (21/12/2026)

Criteri e previsioni scritti prima: `WORSTDAY_FLOTTANTE_CRITERI_2026-12-21.md`. Script: `backtest_runner/simulatore/worstday_flottante.py` (5 gambe UBS+Tesla) e `worstday_flottante_own.py` (Zoe 0,5% + Artu 0,9% da `gz_artu_dd_flottante.py`, **a granularita di giorno**). Dati: export M1 del 21/12 (USDJPY BCM, US30F_T, TSLAD_T; 18/18 file, 0 errori, `ABTG_M1_FLOTTA_FINE.txt`), oro M1 FTMO convertito all'orologio BCM. Conto 80.000, 2021-01..2026-11-13, gambe MEDIO (Emily R25, YenZoe R27, DowCla R29, Jack/Artu Tesla R68). Perdita del giorno = equity minima (flottante all'estremo avverso di ogni minuto + chiuso) contro max(saldo, equity) di inizio giorno (giorno FTMO).

## Risultati (grezzi in `WORSTDAY_FLOTTANTE_RISULTATI_2026-12-21.txt`, giorni in `..._5GAMBE_DATI_...csv`)
| Gruppo | Peggior giorno con flottante | Chiuso (22/12 nota prec.) | DD dal picco |
|---|---|---|---|
| Emily | -2,11% (20/03/2026) | -1,24% | -3,75% |
| YenZoe | -1,92% (31/07/2024) | -1,08% | -5,17% |
| DowCla | -2,83% (28/06/2022) | -2,83% | -5,60% |
| JackTsla | -1,64% (18/09/2024) | -1,59% | -3,94% |
| ArtùTsla | -1,44% (29/05/2026) | -1,30% | -5,99% |
| Emily + YenZoe + DowCla | **-2,97%** (21/09/2022) | -2,94% | -6,69% |
| + JackTsla | **-3,54%** (02/12/2021) | -3,54% | -7,76% |
| + ArtùTsla | -2,98% | -2,94% | -7,37% |
| + Jack + Artu | **-3,54%** (02/12/2021) | -3,54% | -7,97% |

Giorni peggiori delle 5 gambe: 02/12/2021 -3,54% (DowCla -2,64, Jack -1,09, Emily -0,48), 15/07/2026 -3,42% (DowCla -1,93, Jack -1,31, Artu -0,35), 21/09/2022 -2,98%, 28/06/2022 -2,83%, 25/08/2023 -2,82%. Giorni < -3%: 2; < -2%: 16.

**Con le gambe nostre su oro:** Zoe 0,5% + Artu 0,9% (simulatori, flottante GIORNALIERO, 2021-26): peggior giorno -1,60% (07/09/2021), mai nello stesso giorno dei giorni peggiori delle 5 gambe. Somma conservativa dei minimi giornalieri (assume stesso minuto): peggior giorno **-3,54%** (02/12/2021, Zoe/Artu a 0), poi -3,42% e -3,13% (25/08/2023). Aggiungendo il tetto per costruzione di Goldichi 0,15% + ClauBigben 0,5% (= 0,65, supponendo stop pieno lo stesso giorno): **-4,19%**; giorni >= 3,5%: 1 (4 con il tetto), >= 4,0%: 0 (2 con il tetto), >= 4,7%: 0, >= 5%: 0.

## Cancelli e previsioni
- G1 (<= 3,5%): le 5 gambe sono a **-3,54%, sopra di 0,04** come nel chiuso (alla lettera NON passa); G2 (<= 4,7%): passa anche col tetto (4,19%); G3 (DD dal picco <= 10%): passa (7,97% per le 5 gambe).
- Validita dei dati (>= 95% degli ingressi nella barra M1): **Dow 100%, Tesla 100%, USDJPY 100%, oro 70,8%** (prezzi FTMO contro tester BCM, scarto di qualche dollaro e orologio convertito con regola approssimata): il flottante dell'oro (Emily, Zoe, Artu) e MENO affidabile; i giorni peggiori sono comunque dominati da DowCla/Jack, non dall'oro.
- Previsioni: P1 (< 4,7%) giusta; P2 (> 3,5%) giusta; P3 (coincide col chiuso, 35%) sbagliata (coincide); P4 (flottante peggiora di >= 0,5, 70%) sbagliata (peggiora di 0,00: posizioni di minuti/ore); P5 (senza Jack/Artu < 3,5%, 40%) sbagliata (2,97%, e < 3,5%); P6 (validita per tutti, 75%) sbagliata (oro 70,8%). **2/5 giuste.**

## Letture e limiti
- Il flottante non cambia il giorno peggiore: le gambe UBS e Tesla tengono posizioni di minuti/ore (la differenza flottante-chiuso e 0,00-0,03 punti sulle 5 gambe; piu grande su singole gambe: Emily +0,87, YenZoe +0,84).
- Il rischio dominante e DowCla (mai meno di -2,5% nei 4 giorni peggiori); JackTsla aggiunge 0,6-1,3 punti solo quando coincide.
- Limiti: Zoe/Artu a granularita di giorno (non al minuto); Goldichi e ClauBigben solo come tetto; oro FTMO contro tester BCM (70,8%); spread/slippage reali non simulati (slippage medio sull'oro ~2,5 USD/oz in ingresso, vedi `SLIPPAGE_E_CLASSIFICA_EA_2026-12-19.md`); una sola storia; le gambe in coincidenza forzata dei peggiori singoli (somma dei 5 minimi) darebbero -8,04% (vedi `WORSTDAY_RIGA4_JACK_ARTU_RISULTATI`): non e avvenuta in 5 anni ma non e esclusa.
- Nessun set toccato, nessuna soglia cambiata, nessuna decisione presa.

## RICONTROLLO 24/12 con l'abbinamento dei deal corretto (`backtest_runner/simulatore/pairing.py`, `worstday_flottante_v2.py`)
Dopo aver trovato che `validator.trades()` abbina i deal in ordine di file (FIFO), il calcolo del 21/12 e stato rifatto con gli stessi dati e lo stesso metodo cambiando solo l'abbinamento (deal ordinati per orario, uscita abbinata all'ingresso con profitto atteso piu vicino). Il vecchio script riprodotto da zero da gli stessi numeri del 21/12.
**Esito: il risultato NON cambia.** 5 gambe (Emily+YenZoe+DowCla+Jack+Artu): peggior giorno **-3,54% il 02/12/2021** (DowCla -2,64, Jack -1,09, Emily -0,49 contro -0,48), 2 giorni sotto -3% invariati; Emily+YenZoe+DowCla -2,97% (21/09/2022); + Artu -2,98%. I giorni sotto -2% passano da 16 a 19 (nel nuovo abbinamento Emily ha 4 giorni sotto -2% invece di 2, DowCla 8 invariato), il DD dal picco da -7,97% a -7,99%. Piccole differenze nei singoli: Jack -1,64 -> -1,59, Artu -1,44 -> -1,30 (ora coincide col peggior giorno chiuso, il vecchio era un artefatto del flottante), 23/06/2023 -2,71 -> -2,46. Le conclusioni del 21/12 (G1 per 0,04 non passa, G2 e G3 passano) restano valide.
