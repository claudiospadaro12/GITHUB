# Challenge FTMO 510359516: analisi da quando operano solo gli EA (19/12/2026)

Fonte: ReportHistory-510359516.xlsx generato 19/12/2026 09:48 (33 posizioni chiuse dal 02/12 al 18/12). Nessuna equity nel file, nessuna posizione aperta.

## Fasi
- Fase manuale (aperte 02/12 16:36 - 03/12 09:01, chiuse entro 03/12 13:37): 9 posizioni, netto -2.390,63. Saldo dopo l'ultima chiusura 78.024,28.
- Fase solo EA (dal 03/12 16:00, primo trade GoldenZoe): 24 posizioni, netto -1.667,50 (lordo -1.616,65, commissioni -31,76, swap -19,09), 9 vincenti / 15 perdenti, PF 0,21. Saldo 78.024,28 -> 76.356,78 (-2,14% di 80k).
- Distanza dal floor 72.000: 4.356,78. Dal target 88.000: +11.643,22. Dalla soglia R76 (76.000): 356,78.

## Per EA (n, netto)
GoldichiClau 5 / -449,1; GoldenZoe 2 / -440,3; GoldenEmily 4 / -346,9; ScalpTommy 2 / -343,5; JackTsla 1 / -226,8; NasLory 4 / -36,4; YenZoe 1 / +18,5; StefyGold 2 / +23,7; DowCla 3 / +133,3. GoldenArtu: 8 pendenti, tutti cancellati, 0 ingressi. ClauBigben: nessun ordine. Gruppo oro (Zoe, Goldichi, Emily, Stefy) circa -1.213 = 73% della perdita.

## Controlli
- Frequenza per EA in linea col tester (Emily ~7,5/mese contro 8,9; NasLory ~7 contro 7; DowCla 3 contro 3,7/mese).
- GoldichiClau: i primi 3 trade (04/12, 08/12, 09/12) a ~0,5% di rischio (lotti 0,11/0,15/0,16, set non ancora quello da 0,15%); i successivi 0,06 e 0,05 = 0,15%. Perdita in eccesso stimata circa 210 EUR. Una posizione ha attraversato il weekend (04/12 19:00 -> 07/12 17:00).
- GoldenZoe 0,03 lotti: NON e' un errore. Il lotto e' calcolato sullo stop iniziale di 3 ATR H4 (circa 100-110 USD, ATR14 H4 a novembre 33,8); lo S/L del report e' quello finale dopo il trailing, per questo sembrava corto. Il rischio sull'equity e' coerente con 0,5%.
- Slippage in ingresso sugli ordini stop (sfavorevole): Emily 09/12 buy stop 3821,37 -> 3829,31 (+7,94 USD/oz, circa 225-230 EUR sullo 0,33 lotti); Emily 16/12 +2,33 (~91 USD); Stefy 16/12 +2,72 (~71 USD); NasLory 16/12 +3,37 punti; Yen +0,029. Totale stimato circa 480-540 EUR in 16 giorni (circa 30% della perdita della fase EA); il tester assume ~0. Slippage in uscita sugli SL piccolo (0-8 EUR a trade).
- Giorno peggiore EA: 16/12 circa -370. Nessun giorno vicino a 4,7% (Guardian) o 5% (FTMO).

## Limiti
24 operazioni in 12 giorni di mercato: campione troppo piccolo; il PF 0,21 non contraddice i PF del tester (1,25-2,8). Regime dell'oro in dicembre non verificato con i prezzi (dati M1 oro in mano solo fino al 18/11/2026). Nessun consiglio su taglie.

## Da fare se Claudio vuole (confronto sui grafici di dicembre)
1. Export M1 XAUUSD 01-19/12 dal terminale FTMO (script in sola lettura), per ricostruire il percorso del prezzo e rigiocare ogni EA con il simulatore: stessi ingressi? ingressi mancati? uscite migliori possibili?
2. Parita tester/dal vivo: stessi set nel tester BCM sul 01-18/12, confronto operazione per operazione.
3. Screenshot dei grafici (oro H1/H4, con le operazioni) nei giorni chiave: 04/12, 07/12, 09/12, 16/12.
