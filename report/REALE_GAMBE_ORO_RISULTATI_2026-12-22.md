# Conto reale: confronto sulle gambe oro (22/12/2026)

Criteri e previsioni scritti prima: `REALE_GAMBE_ORO_CRITERI_2026-12-22.md`. Dati: R77 (set P3 con lotti reali, 1 minuto, deposito 1.409), anni interi 2020 / 2025. Script `backtest_runner/simulatore/reale_gambe_oro.py`, dati `REALE_GAMBE_ORO_DATI_2026-12-22_{GAMBE,PORTAFOGLI,CORR}.csv`. Scenari: A tester, B = A meno slippage reale medio (ingresso 1,95, sl 0,32 USD/oncia), C = p90 (4,29 / 0,745). Importi in EUR (2020 / 2025).

## Per gamba
| Gamba | Netto A | Netto B | Netto C | DD B | Operazioni | Guadagno medio per operazione (A, EUR) | Costo slippage per operazione (B, EUR) |
|---|---|---|---|---|---|---|---|
| GoldenCla | 90 / 130 | -91 / -28 | -312 / -221 | 99 / 55 | 86 / 76 | 1.1 / 1.7 | 2.1 |
| GoldenTommy | 130 / 390 | 9 / 281 | -137 / 150 | 71 / 57 | 59 / 53 | 2.2 / 7.3 | 2.0 |
| GoldenLory | 55 / 197 | -117 / 16 | -325 / -202 | 135 / 107 | 88 / 89 | 0.6 / 2.2 | 2.0 |
| GoldenNiky | 56 / 182 | -104 / 31 | -297 / -151 | 111 / 77 | 84 / 77 | 0.7 / 2.4 | 1.9 |
| GoldenMax | 210 / 443 | -253 / -1 | -816 / -541 | 275 / 99 | 110 / 105 | 1.9 / 4.2 | 4.2 |
| GoldenEmily | 9 / 464 | -351 / 83 | -785 / -378 | 362 / 125 | 91 / 94 | 0.1 / 4.9 | 4.0 |
| ArtuGolden | 165 / 276 | 94 / 206 | 8 / 122 | 26 / 26 | 36 / 35 | 4.6 / 7.9 | 2.0 |
| ZoeGoldie | 96 / 613 | 11 / 545 | -92 / 463 | 50 / 32 | 44 / 35 | 2.2 / 17.5 | 1.9 |
| StefyGold | -29 / 257 | -279 / 16 | -581 / -274 | 281 / 53 | 126 / 120 | -0.2 / 2.1 | 2.0 |
| GoldHarbor | 44 / 210 | -48 / 127 | -160 / 26 | 49 / 53 | 47 / 42 | 0.9 / 5.0 | 2.0 |
| MaxGold | 84 / 273 | -138 / -1 | -406 / -331 | 146 / 151 | 116 / 142 | 0.7 / 1.9 | 1.9 |
| ClauOro | 22 / 81 | -121 / -50 | -295 / -208 | 124 / 86 | 71 / 64 | 0.3 / 1.3 | 2.0 |
| GinoLeoPro | 284 / 377 | 89 / 212 | -146 / 13 | 82 / 85 | 51 / 42 | 5.6 / 9.0 | 3.8 |
| ReapKiraGold | 417 / 1439 | -1374 / 506 | -3536 / -622 | 1428 / 308 | 438 / 475 | 0.9 / 3.0 | 4.1 |
| MaxBotOro | 614 / 734 | 138 / 295 | -436 / -234 | 130 / 219 | 242 / 225 | 2.5 / 3.3 | 2.0 |

Il costo di slippage per operazione (circa 2 EUR a 0,01 lotti, 4 a 0,02) e dello stesso ordine del guadagno medio per operazione di quasi tutte le gambe a lotto minimo: per questo molte gambe passano da positive (A) a nulle o negative (B).

## Regola scritta prima: da tenere = netto B > 0 in entrambi gli anni
5 gambe su 15: ArtuGolden, GinoLeoPro, MaxBotOro, ZoeGoldie, GoldenTommy (classifica per netto B / DD B del peggior anno: ArtuGolden 3,6, GinoLeoPro 1,1, MaxBotOro 1,1, ZoeGoldie 0,22, GoldenTommy 0,13). Le altre 10 hanno netto B <= 0 in almeno un anno (Cla, Lory, Niky, Max, Emily, Stefy, GoldHarbor, MaxGold, ClauOro, ReapKiraGold; Max e MaxGold per -1 / -0,5 nel 2025).

## Portafogli (scenario B; 2020 / 2025)
| Portafoglio | Netto B | DD B | Peggior giorno B | Max posizioni insieme | Netto C |
|---|---|---|---|---|---|
| Tutte 15 | -2.536 / +2.240 | 2.775 / 1.051 | -286 / -290 | 29 / 30 | -8.317 / -2.388 |
| Top 3 (ArtuGolden, GinoLeoPro, MaxBotOro) | +322 / +714 | 182 / 272 | -73 / -103 | 10 / 10 | -574 / -99 |
| Top 5 (+ GoldenTommy, ZoeGoldie) | +342 / +1.540 | 237 / 277 | -88 / -130 | 13 / 13 | -803 / +514 |
Top 8 = Top 5 (solo 5 gambe superano la regola). Correlazione giornaliera mediana fra le 15 gambe 0,21 (media 0,23).
Cancelli del punto 4 (B, peggior anno: DD <= 580, peggior giorno <= 174, netto > 0 in entrambi): **Top 3 e Top 5 passano; le 15 NO** (DD 2.775, peggior giorno -290, netto 2020 negativo). Nello scenario C (stress) anche Top 3 e Top 5 sono negativi nel 2020.
Controllo sul 21/12 (giorno reale): le 15 gambe -200 chiusi, le 5 scelte -88 (ZoeGoldie non ha operato).

## Previsioni
P1 giusta (10 gambe su 15 con netto B <= 0 in un anno). P2 SBAGLIATA (togliendo gambe il DD scende molto piu che proporzionalmente: 2.775 -> 237 con 15 -> 5 gambe, per il peso di Reaper). P3 giusta (le 15 non passano). P4 giusta (le 5 passano). P5 SBAGLIATA (nel 2025 le 5 tengono il 69% del netto B delle 15, con il 26% del DD). P6 SBAGLIATA a meta (Reaper in basso, MaxBotOro in alto). P7 SBAGLIATA (correlazione mediana 0,21). **3 su 7.**

## Limiti
Due anni con oro in rialzo, selezione sugli stessi anni (in campione: un nuovo anno potrebbe cambiare la classifica; ZoeGoldie e GoldenTommy hanno un rapporto netto/DD basso); slippage da 8 ingressi; ReapKiraGold e MaxBotOro hanno lotto dinamico (nel report il lotto reale e quello usato); a lotto 0,01-0,02 il lotto minimo e l'arrotondamento pesano; le chiusure `sl` sono approssimate come uscite a mercato; nessun flottante. Nessun consiglio su taglie: decide Claudio.
