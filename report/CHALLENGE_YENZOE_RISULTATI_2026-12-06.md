# Challenge FTMO 80k con YenZoe (06/12/2026)

**Cosa:** simulazione della Fase 1 (+10% = 88.000 da 80.000; limite giornaliero 5%, perdita totale 10% statica) partendo dal saldo reale 77.755,5, con YenZoe (set R27 con chiusura del venerdi, 3 profili) da sola e insieme alla flotta venerdi-safe: base = Zoe 0,5 + Artu 0,9 + ClauBigben 0,5 + GoldichiClau 0,15 (+ un Golden). Script `backtest_runner/simulatore/yenzoe_serie.py` (serie giornaliere di YenZoe), `challenge_yenzoe.py` (finestra 2020-26), `sim_yenzoe_A.py` (finestra 2013-19), dati `CHALLENGE_YENZOE_DATI_2026-12-06.csv` e `CHALLENGE_YENZOE_A2013_DATI_2026-12-06.csv`.
**Regola di lettura (la stessa dei challenge precedenti, scritta prima di guardare):** 0 fallite, peggior giorno <= 3,5%, poi tempo minimo. Nessuna soglia cambiata.

## Come e' costruita la serie di YenZoe
Operazioni vere del tester (R27, MEDIO_F/PROP_F/ALTO_F, 1 minuto, 2013-19 e 2020-26; netto = report, verificato: 8.380 / 18.871 / 31.469 e 10.396 / 23.410 / 39.033). Il flottante intragiornaliero e' APPROSSIMATO con barre H1 di USDJPY BCM (minimo/massimo di barra) e il fattore di conversione yen -> conto per operazione (lordo del report / formula). Picco di flottante contro il saldo: PROP -1.136 / -994, MEDIO -2.559 / -2.237, ALTO -4.269 / -3.815 (2013-19 / 2020-26), coerente con il DD del tester (3.792 MEDIO nel 2020-26).

## Finestra 2020-26 (92 partenze: 66 mensili 2020-01..2025-06 + 26 settimanali 2025-H1; oro in rialzo)
| combinazione | passa | fallite | non finite | mediana giorni | peggior giorno |
|---|---|---|---|---|---|
| base 4 EA | 85% | 2% | 13% | 423,5 | 1,63% |
| YenZoe PROP da sola | 0% | 0% | 100% | - | 1,24% |
| YenZoe MEDIO da sola | 36% | 0% | 64% | 987 | 2,80% |
| YenZoe ALTO da sola | 64% | 2% | 34% | 625 | 4,77% |
| base + YenZoe PROP | 96% | 0% | 4% | 394,5 | 1,64% |
| base + YenZoe MEDIO | 99% | 1% | 0% | 284 | 3,06% |
| base + YenZoe ALTO | 85% | 15% | 0% | 239 | 5,04% |
| base + Emily + YenZoe MEDIO | 100% | 0% | 0% | **209** (senza YenZoe 236) | 3,32% |
| base + Emily + YenZoe PROP | 100% | 0% | 0% | 223 | 2,89% |
| base + Max + YenZoe MEDIO | 100% | 0% | 0% | 193 (senza 214) | 3,56% |
| base + Max + YenZoe PROP | 100% | 0% | 0% | 206,5 | 3,56% |
| base + Lory + YenZoe MEDIO | 100% | 0% | 0% | 228 (senza YenZoe 282,5) | 3,32% |
| base + Lory + YenZoe PROP | 100% | 0% | 0% | 251 (senza 282,5) | 3,32% |
| base + qualsiasi Golden + YenZoe ALTO | 90-91% | 9-10% | 0% | 165-192 | 5,0-5,3% |
| coppia Max + YenZoe MEDIO (senza base) | 100% | 0% | 0% | 286 | 3,56% |
| coppia Emily + YenZoe MEDIO | 100% | 0% | 0% | 321 | 3,05% |

**Con la regola (0 fallite, peggior giorno <= 3,5%) la migliore e `base + GoldenEmily + YenZoe MEDIO`: 100% passate, 0 fallite, mediana 209 giorni (~7 mesi), peggior giorno 3,32%**, contro 236 giorni senza YenZoe (-11%). `base + Max + YenZoe MEDIO` e' piu veloce (193) ma il peggior giorno 3,56% e' di Max, appena fuori dalla regola. YenZoe PROP con la base accorcia poco (394,5 contro 423,5, -7%) e porta le non finite da 13% a 4%. **YenZoe ALTO e' fuori: 9-15% di fallite per il limite del 5% giornaliero.**

## Finestra 2013-19 (oro in calo 2013-15; 30 partenze mensili 2013-01..2015-06, solo Golden MEDIO + YenZoe; la flotta base non ha dati prima di 12/2014)
| combinazione | passa | fallite | non finite | mediana giorni | peggior giorno |
|---|---|---|---|---|---|
| YenZoe PROP / MEDIO / ALTO da sola | 0% / 77% / 37% | 0 / 0 / 63% | 100% / 23% / 0% | - / 1.289 / 772 | 1,42 / 3,20 / 5,34% |
| GoldenMax MEDIO da solo | 17% | 0% | 83% | 445 | 1,70% |
| Max + YenZoe PROP / MEDIO / ALTO | 40% / 77% / 63% | 0 / 0 / 37% | 60% / 23% / 0% | 472 / 600 / 265 | 1,70 / 3,20 / 5,34% |
| Tommy + YenZoe MEDIO | 77% | 0% | 23% | 306 | 4,51% |
| Emily MEDIO da solo / + YenZoe MEDIO | 20% / 73% | 0% | 80% / 27% | 402 / 842 | 2,71 / 4,61% |
In un regime di oro in calo YenZoe e' la gamba che fa progredire il conto (da 17-20% a 73-77% di passate con un Golden, sempre 0 fallite a PROP/MEDIO), ma i tempi sono lunghi (600-1.289 giorni): il +10% arriva dopo anni.

## Letture e limiti
- YenZoe aggiunge velocita e riduce le non finite senza peggiorare il peggior giorno quando e' a MEDIO con un solo Golden; a ALTO fa fallire per il 5% giornaliero (peggior giorno 5,0-7,8%).
- Correlazione bassa con l'oro (in 2025-26 negativa, mensile fino a -0,59: regime, non stabile) = l'effetto di diversificazione visto nel 2013-19.
- **Limiti:** flottante approssimato (H1, non M1); lotti fissi dei set (nessun compounding); due finestre, una con oro in rialzo e yen debole 2020-24; set community non fuori campione, PF in calo verso il presente (tick 2025-26 2,14 contro 1,83 nel 2013-19); strategia unica FTMO / un EA su un solo conto; nessun consiglio su taglie (decide Claudio). Guardian 4,7% non simulato in questo giro.

**Correzione (06/12, stesso giorno):** la riga `base + Lory + YenZoe MEDIO` riportava per errore il valore di una prima corsa con la serie di YenZoe sbagliata (flottante contato due volte nella barra di chiusura): 88% / 12% fallite / 5,26%. Il valore giusto e' quello della tabella (100% / 0% / 228 giorni / 3,32%). Le altre righe erano gia della corsa corretta.
