# Giorno peggiore della riga 4 con JackTsla e ArtùTsla (21/12/2026)

Criteri e previsioni scritti prima: `WORSTDAY_RIGA4_JACK_ARTU_CRITERI_2026-12-21.md`. Script `backtest_runner/simulatore/worstday_riga4_jack_artu.py`, uscita completa `WORSTDAY_RIGA4_JACK_ARTU_RISULTATI_2026-12-21.txt`. **Profitti chiusi per giorno di chiusura, 2021-01..2026-11, % di 80.000, lotti = quelli dei set FTMO.** Il flottante a minuto della flotta intera non e rifacibile (serie e prezzi M1 non piu nel container).

## Gambe UBS (misurate) e tetto per le gambe nostre
| Gruppo | Peggior giorno chiuso | Giorno | Giorni < -1% / < -2% |
|---|---|---|---|
| Emily M + YenZoe M + DowCla M | **-2,94%** | 02/12/2021 (DowCla -2,65, Emily -0,29, YenZoe 0) | 12 / 2 |
| + JackTsla | **-3,54%** | 02/12/2021 (Jack -0,60) | 22 / 2 |
| + ArtùTsla | -2,94% | invariato (Artu 0,00 quel giorno) | 14 / 2 |
| + Jack + Artu | **-3,54%** | 02/12/2021 | 25 / 2 |
| Somma dei peggiori singoli (coincidenza forzata): 3 gambe UBS / 5 gambe | -5,15% / **-8,04%** | | |

Peggiori singoli: Emily -1,24%, YenZoe -1,08%, DowCla -2,83% (28/06/2022), Jack -1,59%, Artu -1,30%. Gli altri giorni peggiori delle 5 gambe: 28/06/2022 -2,83% (solo DowCla), 15/07/2026 -1,84% (Jack + Artu), 24/02/2025 -1,83% (Emily + Jack), 14/09/2022 -1,74% (YenZoe + Jack + Emily).

**Le 4 gambe nostre (Zoe 0,5%, Artu 0,9%, ClauBigben 0,5%, Goldichi 0,15%) non sono sommabili:** si usa il tetto per costruzione 2,05% (rischio per operazione, una posizione per gamba, slippage e gap esclusi).
- Tetto: 3 gambe UBS 4,99%; **5 gambe (con Jack e Artu) 5,59%**; coincidenza forzata 10,09%.
- **Stima, non misura:** la riga 4 completa (7 EA) ha un giorno peggiore con flottante di 4,04% (2020-26, `CHALLENGE_DD_COMBINAZIONI`); se il giorno peggiore coincidesse con lo scarto di +0,60 punti che Jack porta in quel giorno si arriverebbe a circa 4,6%, sotto il guardiano 4,7% di circa 0,1 punti. Il giorno del 4,04% non e noto, quindi e un ordine di grandezza.

## Sovrapposizione
Su 995 giorni con chiusure, 101 (10,2%) hanno chiusure di almeno 3 delle 5 gambe e solo 5 giorni vedono 3 o piu gambe in perdita insieme.

## Cancelli (soglie invariate) e previsioni
- **G1 (<= 3,5%): NON passa per 0,04 punti** (-3,54% il 02/12/2021). Senza Jack sarebbe -2,94%; Artu non cambia il giorno peggiore. G2 (tetto <= 4,7%): **non passa** (5,59%): e un tetto di costruzione, non una misura.
- **Previsioni: 1 giusta su 5.** P1 sbagliata (3 gambe UBS -2,94% contro <= 2,5% previsto al 65%), P2 sbagliata (Jack + Artu alzano il peggior giorno di 0,60, previsto < 0,5 al 70%), P3 sbagliata (G1), P4 giusta (G2 non passa, previsto 40%), P5 sbagliata (sovrapposizione 10,2% contro 30% di probabilita che arrivasse a 10%).

## Lettura
Il giorno peggiore e dominato da DowCla (-2,65% a dicembre 2021, -2,83% a giugno 2022) e non dai Tesla; Jack lo ha aggravato di 0,60 punti perche quel giorno ha perso anche lui, Artu no. Aggiungere Artu non cambia il peggior giorno (+3 giorni sopra -1%). Limiti: chiuso non flottante, giorno BCM (reset FTMO +1 h), 4 gambe nostre solo come tetto, nessun gap oltre lo stop, set di terzi in campione, rialzo dominante. Per una misura vera della flotta intera servono le serie flottanti rifatte (zip R25/R27/R29/R68 gia ricevuti, ma servono i prezzi M1 di USDJPY, US30.cash e TSLA da riesportare). Nessun consiglio su taglie.
