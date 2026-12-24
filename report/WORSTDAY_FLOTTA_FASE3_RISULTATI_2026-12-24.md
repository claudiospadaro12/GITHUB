# Giorno peggiore con flottante, FASE 3: 11 gambe (24/12/2026)
Richiesta di Claudio: aggiungere Emily, YenZoe, Stefy e le Tesla alle 5 gambe della fase 2b. Criteri e previsioni scritti prima: `WORSTDAY_FLOTTA_FASE3_CRITERI_2026-12-24.md`. Script `backtest_runner/simulatore/worstday_flotta_fase3.py`, dati `WORSTDAY_FLOTTA_FASE3_DATI_2026-12-24.csv`.
Metodo: equity al minuto (profitti chiusi cumulati + flottante; nella barra d'ingresso solo la chiusura, poi l'estremo avverso con lo spread), perdita del giorno contro l'ultimo minuto del giorno prima, giorno BCM, 80.000. Finestra comune 2024-09-26..2026-07-31 (la finestra estesa al 13/11/2026 da' gli stessi numeri a +-0,1).

## Risultato (11 gambe = LoryDaq, NasLory, DowCla, DowMax, ScalpTommy, Emily, YenZoe, Stefy, Jack, Artu; stesso profilo per tutte)
| Profilo | Peggior giorno | Insieme | Somma dei minimi singoli | Giorni con >= 2 gambe sotto -1% |
|---|---|---|---|---|
| PROP | 17/10/2025 | **-1,68%** | -7,82% | 0 |
| MEDIO | 17/10/2025 | **-3,39%** | -15,24% | 4 |
| ALTO | 17/10/2025 | **-5,72%** | -24,65% | 27 |

Il 17/10/2025 (giorno peggiore di NasLory) in MEDIO: NasLory -2,03, Jack -0,94, DowCla -0,33, ScalpTommy -0,37, DowMax -0,14, le gambe sull'oro e YenZoe 0. Le gambe oro, YenZoe e Artu non perdono quel giorno.
Confronti (MEDIO): solo i 5 indici (fase 2b) -2,86%; solo Emily+YenZoe+Stefy+Jack+Artu **-2,06% (16/01/2026, Stefy -2,06)**; 9 gambe senza Emily e Stefy -3,39%. Minimi singoli MEDIO: Lory -2,01, Nas -2,03, DowCla -2,05, DowMax -1,66, Tommy -1,01, Emily -0,84, YenZoe -0,85, Stefy -2,06, Jack -1,43, Artu -1,30.
**Aggiungere Emily, YenZoe, Stefy e Tesla alle 5 gambe indici alza il giorno peggiore di 0,5 punti (da -2,86 a -3,39 in MEDIO), solo perche Jack perde nel giorno di NasLory; le gambe oro e USDJPY perdono in giorni diversi.**
**Flotta "come caricata" (ipotesi: Emily MEDIO x1,146, YenZoe MEDIO x1,111, Stefy PROP x1,130, NasLory x1,15, DowCla/DowMax/ScalpTommy/Jack/Artu MEDIO, senza LoryDaq; DowMax a MEDIO e solo un'assunzione): peggior giorno -3,70% il 17/10/2025** (NasLory -2,34, Jack -0,94, DowCla -0,33, ScalpTommy -0,37, DowMax -0,14), 2 giorni con due gambe sotto -1%.

## Cancelli e previsioni
G0 (ingressi dentro la barra, con tolleranza dello spread): Lory 98%, Nas 97%, DowCla 100%, DowMax 100%, Tommy 99%, **Emily 97%, Stefy 97% (oro FTMO convertito all'orologio BCM, soglia 70%: passa)**, YenZoe 100%, Jack 99%, Artu 100%. G1 MEDIO <= 3,5% passa per 0,11 punti; G3 PROP <= 2% passa; G2 ALTO <= 4,7% NON passa (5,72).
Previsioni: P1 (40%: MEDIO passa) sbagliata; P2 (5%: ALTO passa) giusta; P3 (45%: PROP passa) sbagliata; P4 (30%: giorno peggiore = 17/10/2025) sbagliata; P5 (>= 3 giorni con due gambe sotto -1%) giusta (4); P6 (oro G0 >= 70%) giusta; P7 (almeno 0,3 punti sotto il -2,86%) giusta (0,53); P8 (flotta caricata <= 4,7%) giusta. **5/8.**

## Errori trovati e corretti durante il calcolo (importante)
1. **Abbinamento ingresso/uscita nei report del tester:** `ea_factory/validator.py` `trades()` abbina i deal in ordine di FILE (FIFO). In alcuni report i deal non sono in ordine cronologico (R37 S3MB 07-08/04/2026: ingresso 00:05 prima dell'ingresso 20:45 dello stesso giorno) e con posizioni sovrapposte dello stesso lato e volume il FIFO scambia le uscite (R63 12/02/2025 14:30: due short da 5,2 lotti con prezzi d'ingresso 44.221 e 44.283). Prima correzione effetto: un falso Stefy -4,83% il 08/04/2026 (una posizione finta di 3 ore). Ora lo script ordina i deal per orario e, fra piu posizioni candidate, sceglie quella il cui profitto atteso (K x movimento) e piu vicino al profitto dell'uscita. Differenze di abbinamento: NasLory 54 operazioni su 184, Emily 116, Stefy 75, DowMax 21, ScalpTommy 14, Jack 4-28; **le 5 gambe indici della fase 2b cambiano di meno di 0,02 punti (-1,48/-2,86/-4,68%): i numeri di quella fase restano validi.** Non ricontrollati con il nuovo abbinamento: `worstday_flottante.py` del 21/12 (Emily+YenZoe+DowCla+Jack+Artu, -3,54%) e `worstday_nas_dow.py`; PF e totali dei report del tester non cambiano (la somma dei profitti e la stessa), possono cambiare durata e vincite/perdite per singola operazione dove ci sono posizioni sovrapposte.
2. Emily PROP/ALTO: nei report esiste solo MEDIO (R25); ho scalato col rapporto degli StartLots (0,20/0,41 e 0,68/0,41): ipotesi lineare.

## Limiti
1 minuto, nessuno slippage/gap/news. **Oro dal feed FTMO (nessun export BCM dell'oro): conversione di orologio con la regola dell'ora legale USA e spread 0,30 USD assunto**, ingressi dentro la barra 97%. 22 mesi con indici e oro in rialzo, giorno BCM (1 ora di scarto da FTMO), Jack e Artu con spread TSLA del tester (13 punti, non il mediano di FTMO misurato il 16/12 = 30 punti). Gli EA nostri da zero (Zoe, Artu, ClauBigben, GoldichiClau) non sono inclusi: il 21/12 il loro tetto aggiungeva circa 0,65 punti al peggior giorno. Nessun consiglio su taglie.
