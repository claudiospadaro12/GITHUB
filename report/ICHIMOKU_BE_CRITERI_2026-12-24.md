# GoldichiClau (Gold_Ichimoku_TK, oro H1, solo long): break-even e trailing — criteri e previsioni (24/12/2026)

**Scritti PRIMA di eseguire il test.** Richiesta di Claudio: GoldichiClau e andato piu volte in profitto e poi e stato chiuso dallo stop loss; vuole sapere se un break-even o un trailing migliora. Regola fissa "si puo migliorare?" (leve una alla volta, scelta sull'IS, giudizio sull'OOS, hold-out solo riportato, contatore prove, soglie invariate).

## Metodo
- Replica Python gia usata (`ichimoku_migliora.py`: segnali Tenkan/Kijun + nuvola, oro H1 FTMO 2004-26, ingresso all'apertura della barra dopo il segnale, SL iniziale 1,5 ATR, uscita sul cross opposto, costo 0,35 USD + swap 5,5% annuo). Base = B0 (EXIT_CROSS, nessun trailing).
- Regola intrabarra conservativa su H1: il nuovo stop vale dalla barra SUCCESSIVA a quella che attiva la regola (lo stop iniziale resta valido nella barra di attivazione). Secondo scenario con slippage di 0,3 USD/oz su ogni uscita a stop.
- Varianti (una alla volta, 6): BE a +0,5R / +1,0R / +1,5R / +2,0R (stop portato all'ingresso); trailing stretto attivato a +1R con chandelier 2 ATR e a +1R con 3 ATR (il 3 ATR e il chandelier del codice, qui attivato solo dopo 1R). Si registra anche la quota di operazioni di base che raggiungono +0,5R / +1R / +2R e poi finiscono in perdita.

## Cancelli
- **Variante migliorativa** (stessa logica delle leve precedenti): PF IS (2004-14) e PF OOS (2015-22) entrambi >= base + 0,05; R netto totale >= 85% della base; DD in R <= base; anni positivi >= base; numero di operazioni >= 90% della base.
- **Adozione solo se**: migliorativa con la regola scritta e almeno 3 dei 4 valori di BE (stessa famiglia) la passano (plateau); hold-out 2023-26 riportato, non usato per scegliere. Un cambio al set vivo solo a conto piatto, con conferma di Claudio, senza toccare magic e commento; l'EA va modificato (il codice ha il trailing solo in modalita ATRTRAIL, non un BE).

## Previsioni
- P1 (15%): almeno una variante passa tutti i cancelli.
- P2 (75%): tutte le varianti BE riducono il R netto totale (il guadagno viene da poche vincenti grandi che ritracciano prima di ripartire).
- P3 (65%): il DD in R scende con i BE.
- P4 (60%): almeno il 15% delle operazioni di base che toccano +1R finisce comunque in perdita (e il fenomeno che Claudio ha visto).
- P5 (70%): il win rate sale con BE ma il PF no.
- P6 (30%): trailing 2 ATR dopo 1R migliora il PF IS ma non l'OOS.

Limiti: replica Python (46 operazioni piu di dicembre non coperte dal tester), barre H1, un solo mercato, ordine intrabarra ignoto, set di terzi non applicabile (qui l'EA e nostro).
