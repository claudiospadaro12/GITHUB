# Confronto conto piccolo a scalini contro challenge + finanziato - RISULTATI (22/12/2026)
Criteri e previsioni scritti prima: `CONFRONTO_COLLEGA_CRITERI_2026-12-22.md`. Script `backtest_runner/simulatore/confronto_collega.py`, dati `CONFRONTO_COLLEGA_DATI_2026-12-22.csv`. Flotta NOSTRA (6 gambe, tester BCM/FTMO), NON il portafoglio UBS da 43 strategie. 5.000 percorsi, orizzonte 700 giorni (23 mesi), slippage oro x0,36 / x0,78 del reale misurato.

Netto della flotta a 80k (profilo MEDIO): T (2025-26, tick, oro in rialzo) +63.456 (x0,36) / +48.565 (x0,78); F1 (2021-22, 1 minuto, oro fermo, slippage COSTANTE) +27.968 / **-2.028**.

## A - conto reale da 1.000 EUR, rischio a scalini (k10 = scala del livello alto; 1 = MEDIO)
| Finestra, slippage | k10 | >=20.000 | >=100.000 | rovina | saldo mediano 12 mesi | saldo mediano 23 mesi (p10-p90) | DD mediano |
|---|---|---|---|---|---|---|---|
| T x0,36 | 1 | 0% | 0% | 0% | 1.507 | 2.204 (1.753-2.764) | 6% |
| T x0,36 | 4 | 50% | 0% | 0% | 4.598 | 19.241 (7.690-31.737) | 23% |
| T x0,78 | 1 | 0% | 0% | 0% | 1.368 | 1.832 | 8% |
| T x0,78 | 4 | 15% | 0% | 0% | 3.126 | 9.040 (3.634-21.596) | 28% |
| F1 x0,36 | 4 | 0% | 0% | 0% | 1.793 | 3.073 | 29% |
| F1 x0,78 | 1 | 0% | 0% | 0% | 980 | 962 | 16% |
| F1 x0,78 | 4 | 0% | 0% | 0% | 852 | 729 (361-1.481) | 54% |
Nessun percorso arriva a 100.000 in 23 mesi; la rovina non scatta perche il rischio e proporzionale al saldo (con lotti continui). Con oro fermo e slippage pieno il conto piccolo perde.

## B - challenge 80.000 + Fase 2 + finanziato + pagamenti (split 80%, quota 600, IPOTESI)
Netto (pagamenti - quote) mediano a 23 mesi:
| Finestra, slippage | K | q=0 | q=10% | q=25% | % percorsi in positivo | passa le 2 fasi |
|---|---|---|---|---|---|---|
| T x0,36 | 1 | +39.756 | +35.478 | +29.258 | 100% | 100% |
| T x0,78 | 1 | +28.345 | +25.281 | +20.822 | 99,7% | 99,9% |
| T x0,78 | 1,5 | +45.842 | +40.856 | +33.796 | 99,8% | 100% |
| F1 x0,36 | 1 | +10.676 | +9.516 | +7.589 | 91% | 95% |
| F1 x0,78 | 1 | -1.200 | -1.200 | -1.200 | 16% | 29% |
| F1 x0,78 | 1,5 | -1.729 | -1.800 | -1.800 | 34% | 63% |
q = probabilita che un pagamento non venga pagato (ipotesi, non misura). Percorsi persi a 12 mesi (p10): da -600 a -3.000 nelle finestre sfavorevoli.

## Lettura onesta
- **Il collega ha ragione su una cosa che i numeri confermano:** il risultato dipende dalla finestra e dallo slippage piu che dalla scelta conto/challenge. Con oro fermo e slippage pieno (F1 x0,78) SIA il conto piccolo SIA la challenge perdono (conto: 1.000 -> circa 960-730; challenge: -1.200 di quote).
- **Dove il collega sbaglia nel confronto:** le due curve non sono confrontabili in euro. Il conto da 1.000 EUR parte con un capitale 80 volte piu piccolo: a livello MEDIO la nostra flotta lo porta a 2.200 in 23 mesi (finestra favorevole); per arrivare a 20.000 serve k10=4 (DD mediano 23-28%, in 50% dei casi nel migliore dei casi, 0% se oro fermo). La challenge usa capitale della prop (80.000): lo stesso edge rende decine di migliaia, al costo di quota e rischio di controparte. Per questo il vantaggio di B vale solo se la controparte paga: anche con 25% di pagamenti mancati il netto resta positivo nelle finestre favorevoli, ma un BAN (perdere tutto e subito) non e modellato da q.
- **Limiti:** 2 finestre (circa 5 blocchi indipendenti ciascuna), 4 gambe oro su 7 (corr. 0,4-0,5), lotto minimo e lotti continui NON modellati in A (a 1.000 EUR il lotto 0,01 costa quanto il guadagno medio: gia visto sul reale), quote e split ipotizzati, flottante non simulato, bootstrap con rimescolamento di blocchi (non l'ordine reale), slippage oro a prezzi bassi non misurato. Nessun consiglio su taglie.

## Previsioni (scritte prima)
P1 (mediana non arriva a 20.000, k10=1): giusta (2.204 e 1.832). P2 (T, k10=4 almeno 50% oltre 20.000, 55%): sbagliata (49,9% a x0,36, 14,5% a x0,78). P3 (F1 k10=4 rovina >20%, 60%): sbagliata (0%: scalatura proporzionale, ma saldo 729 e DD 54%). P4 (nessun k10 con >=100.000 oltre 10% e rovina <10%, 80%): giusta (100.000 mai raggiunto). P5 (B, T, K=1, q=0 netto positivo, 85%): giusta. P6 (B, F1, K=1,5 netto negativo, 50%): mista (negativo a x0,78 = -1.729, positivo a x0,36 = +20.386). P7 (B, T, q=25% positivo, 60%): giusta. P8 (la finestra cambia il segno del verdetto, 75%): giusta a x0,78, no a x0,36. Giuste 4, sbagliate 2, miste 2.
