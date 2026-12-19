# PF con slippage reale: risultati (19/12/2026)

Criteri e previsioni scritti prima: `SLIPPAGE_PF_CRITERI_2026-12-19.md`. Script `backtest_runner/simulatore/slippage_pf.py`, dati `SLIPPAGE_PF_DATI_ABS_2026-12-19.csv` e `..._BPS_...csv`. Report del tester (R70, R37, R33, R63), slippage misurato sulla challenge (media: oro ingresso 2,5 / uscita SL 0,3 USD/oz; indici ingresso 1,3 / uscita 1,2 punti) sottratto a ogni ingresso e a ogni uscita su SL.

## Versione dei criteri (valori assoluti, uguali in tutte le finestre)
| EA | Finestra | n | PF test | x0,5 | **x1** | x2 | Netto test -> x1 (EUR) |
|---|---|---|---|---|---|---|---|
| GoldenEmily | 2013-15 1 min | 324 | 1,47 | 0,48 | **0,17** | 0,02 | 14.174 -> -68.223 |
| GoldenEmily | 2020-26 1 min | 704 | 2,04 | 0,98 | **0,51** | 0,17 | 50.242 -> -53.272 |
| GoldenEmily | tick 2025-26 | 175 | 2,67 | 1,71 | **1,06** | 0,48 | 15.884 -> 1.066 |
| StefyGold | 2013-15 1 min | 416 | 1,42 | 0,35 | **0,02** | 0,00 | 6.049 -> -39.835 |
| StefyGold | 2020-26 1 min | 849 | 1,73 | 0,80 | **0,37** | 0,07 | 33.802 -> -61.226 |
| StefyGold | tick 2025-26 | 202 | 2,56 | 1,64 | **1,03** | 0,39 | 23.082 -> 717 |
| NasLory | 2024-26 1 min | 184 | 1,56 | 1,51 | **1,47** | 1,39 | 13.706 -> 11.989 |
| NasLory | tick 2025-26 | 158 | 1,25 | 1,21 | **1,18** | 1,12 | 5.729 -> 4.306 |
| ScalpTommy v2 | 2020-23 1 min | 632 | 1,34 | 1,26 | **1,19** | 1,07 | 26.628 -> 16.460 |
| ScalpTommy v2 | 2024-26 1 min | 440 | 1,46 | 1,39 | **1,33** | 1,23 | 24.135 -> 19.055 |
| ScalpTommy v2 | tick 2025-26 | 273 | 1,48 | 1,42 | **1,37** | 1,28 | 16.491 -> 13.677 |

Gate a x1 (>= 1,15 regge, 1,00-1,15 si assottiglia, < 1,00 non regge): NasLory e ScalpTommy **reggono** in tutte le finestre; Emily e Stefy **non reggono** a 1 minuto e **si assottigliano** a tick (1,06 / 1,03).

## Variante scalata sul prezzo (post hoc, dichiarata)
2,5 USD/oz su un oro a 1.200 (2013-15) pesa piu del doppio che a 3.700: la variante scala lo slippage in proporzione al prezzo (riferimento 3.700 oro, 26.500 Nasdaq, 49.000 Dow). Emily x1: 0,68 / 0,87 / 1,05; Stefy 0,55 / 0,63 / 0,99; NasLory 1,48 / 1,19; ScalpTommy 1,24 / 1,35 / 1,37. Stessa conclusione per le due gambe sull'oro, meno estrema.

## Previsioni (esito)
P1 Emily 2020-26 perde >= 15%: SI (60% -> giusta). P2 Stefy 2020-26 resta >= 1,15: NO, 0,37 (70% -> sbagliata). P3 NasLory tick sotto 1,15: NO, 1,18 (55% -> sbagliata). P4 ScalpTommy < 10% in tutte e tre: NO, 2020-23 -11% (45% -> giusta). P5 a x2 almeno una sotto 1,00: SI, molte (40% -> sbagliata). P6 oro perde piu degli indici: SI (65% -> giusta). P7 nessun EA passa da regge a non regge su una finestra lunga: NO, Emily e Stefy (60% -> sbagliata). **3/7.**

## Lettura e limiti (importanti)
- Emily e Stefy guadagnano in media circa 2 USD/oz per operazione nel tester (Emily +70 EUR su ~0,4 lotti): uno slippage di 1,7-2,5 USD/oz all'ingresso (mediana-media misurate) ne mangia quasi tutto. Per questo sono molto piu fragili di NasLory e ScalpTommy, i cui stop sono grandi rispetto allo slippage (1,3 punti su stop da centinaia di punti).
- **Campione piccolo:** 6 ingressi sull'oro, 3 nello stesso spike del 16/12 e 1 nello spike del 09/12; il valore "x1" e a code pesanti, non uno slippage fisso su ogni ordine. A x0,5 (circa la mediana) Emily 2020-26 da 0,98 e tick 1,71: il caso reale sta fra x0,5 e x1.
- **Doppio conteggio nelle finestre a tick:** il tester a tick fa eseguire lo stop al primo tick oltre il livello, quindi una parte dello slippage c'e gia: i PF a tick "x1" sono un limite inferiore.
- Il campione live di Emily (4 operazioni, PF 0,12) e coerente col quadro ma non lo prova.
- Non misurati: gap di apertura, spread allargato, slippage di JackTsla/DowCla/YenZoe/GoldichiClau/Zoe (a mercato o con pochi fill).
- Nessun consiglio su lotti o taglie. Prossime misure possibili: (1) raccogliere piu fill reali (una settimana); (2) tester a tick con esecuzione "ritardo casuale" su Emily/Stefy; (3) confronto stop contro stop-limit.

## Aggiunta (19/12, dal parser di R81 su un report R70): il tester a tick ha gia un po' di slippage
`ubs_r81_parse.py` sul controllo C0T di R70 (Emily, tick 2025-26, 175 ingressi stop): slippage di ingresso del tester = prezzo del deal in meno prezzo dell'ordine: **media 0,54 USD/oz, mediana 0,09, massimo 13,15 (totale circa 2.570 EUR)**; nelle finestre a 1 minuto e' sempre 0. Quindi nelle finestre a tick lo slippage da sottrarre in piu e' circa 2,5 - 0,54 = 1,96 USD/oz. Ricalcolato a tick con 1,96: **Emily x0,5 1,90 / x1 1,27 / x2 0,65; Stefy 1,80 / 1,25 / 0,59** (invece di 1,06 / 1,03). Il confronto resta: reale (6 fill, media 2,47, mediana 1,7) contro tester a tick (media 0,54, mediana 0,09). Le finestre a 1 minuto restano come sopra (nessuno slippage nel tester). Conclusione corretta: a tick Emily e Stefy rimangono sopra 1,15 a x1 ma perdono circa meta del PF.
