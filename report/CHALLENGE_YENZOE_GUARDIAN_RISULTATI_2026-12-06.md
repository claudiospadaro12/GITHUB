# Challenge FTMO 80k con YenZoe e con il Guardian a 4,7% (06/12/2026)

Stesso schema di `CHALLENGE_YENZOE_RISULTATI_2026-12-06.md` (partenza 77.755,5, 92 partenze 2020-26, base 4 EA venerdi-safe + un Golden + YenZoe), con il Guardian v1.18 simulato come nel test del 02/12: se la perdita del giorno raggiunge il **4,7%** (`InpDailyLossPct=4.7`) chiude TUTTO alla soglia e blocca fino al giorno dopo (le posizioni chiuse non rientrano); a **-9,5% di saldo** blocco definitivo (la challenge si ferma: la conto/prova non e ancora persa ma e finita di fatto, contata come fallita 'stop 9,5%'); una variante con slittamento fino a 4,9% e una dove il guardiano non ferma oltre -6% (gap). Script `backtest_runner/simulatore/challenge_yenzoe_guardian.py`, dati `CHALLENGE_YENZOE_GUARDIAN_DATI_2026-12-06.csv` (senza guardiano riproduce la corsa precedente).

## Risultati (passa % / fallite per 5% giornaliero / stop 9,5% o 10% / non finite; mediana giorni; chiusure del guardiano nelle 92 partenze)
| combinazione | senza guardiano | con guardiano 4,7% |
|---|---|---|
| base 4 EA | 85 / 0 / 2 / 12 - 423,5 | 84 / 0 / 3 / 12 - 421 (0 chiusure) |
| base + YenZoe PROP | 96 / 0 / 0 / 4 - 394,5 | 95 / 0 / 1 / 4 - 394 (0) |
| base + YenZoe MEDIO | 99 / 0 / 1 / 0 - 284 | 99 / 0 / 1 / 0 - 284 (0) |
| **base + YenZoe ALTO** | 85 / **12** / 2 / 0 - 239 | **93 / 0 / 6** / 0 - 245 (12) |
| base + Emily + YenZoe PROP / MEDIO | 100 - 223 / 100 - 209 | 100 - 223 / 100 - 209 (0) |
| **base + Emily + YenZoe ALTO** | 91 / **8** / 0 - 183,5 | **99 / 0 / 1** - 186 (8) |
| base + Max + YenZoe PROP / MEDIO | 100 - 206,5 / 100 - 193 | 99 (1 stop 9,5%) - 206 / 99 (1) - 193 (0) |
| **base + Max + YenZoe ALTO** | 91 / **7** / 1 - 165 | **96 / 0 / 4** - 167,5 (7) |
| base + Lory + YenZoe PROP / MEDIO | 100 - 251 / 100 - 228 | 100 - 251 / 100 - 228 (0) |
| **base + Lory + YenZoe ALTO** | 90 / **9** / 0 - 192 | **97 / 0 / 3** - 200 (9) |
| YenZoe ALTO da sola | 64 / 0 / 2 / 31 - 625 | 57 / 0 / 9 / 31 - 668,5 (18); con slittamento 55% |

Lo scenario 'non ferma oltre -6%' e quello con slittamento fino a 4,9% danno gli stessi numeri (nessun giorno oltre -6% nelle 92 partenze; lo slittamento costa al massimo 2 punti, solo a YenZoe ALTO da sola).

## Letture
- **Il guardiano non serve ai profili PROP e MEDIO: non scatta mai** (0 chiusure: il peggior giorno e <= 3,6%). Costa invece un po': lo stop definitivo a 9,5% (non 10%) taglia 1 partenza su 92 che sarebbe poi passata (base 85 -> 84, Max + YenZoe 100 -> 99). **Tutti i verdetti PROP/MEDIO restano quelli del test senza guardiano; la migliore con la regola (0 fallite, peggior giorno <= 3,5%) e ancora `base + Emily + YenZoe MEDIO`: 100%, 209 giorni** (il guardiano non cambia niente).
- **Il guardiano cambia il quadro solo per YenZoe ALTO:** le fallite per il 5% giornaliero (7-12%) spariscono, ma una parte diventa 'stop 9,5%' (1-6%) perche la perdita realizzata a -4,7% lascia il conto vicino al limite: base + Emily + YenZoe ALTO sale da 91% a 99% passate con 186 giorni (contro 209 del MEDIO senza guardiano), con 8 chiusure del guardiano su 92 partenze (ogni chiusura realizza -3.760). E una scelta di profilo piu veloce (-11% di giorni), non gratis: nelle partenze dove scatta, il guardiano butta via una posizione che poteva recuperare.
- Nel 2020-26 il guardiano a 4,7% non e mai stato aggirato da un gap oltre -6%; fuori da questa finestra non e noto.

## Limiti
Risoluzione giornaliera (minimo del giorno): il guardiano chiude alla soglia esatta, nella realta controlla ogni N secondi e puo chiudere dopo; i trade chiusi dal guardiano non rientrano fino al giorno dopo, ma **GoldenZoe e GoldenArtu non leggono il Guardian**: in lockdown possono riaprire a ogni candela e il guardiano richiude (costo di spread e richieste, non simulato); YenZoe: le operazioni di YenZoe aperte alla chiusura sono scartate finche il loro trade non finisce (approssimazione); stessi limiti del test precedente (flottante YenZoe H1, lotti fissi, una finestra con oro in rialzo, set community, stop definitivo al 9,5% contato come fallita). Il comportamento vero del Guardian (chiusure su un conto con gli EA) non e stato provato. Nessun consiglio su taglie.
