# Slippage reale FTMO misurato dall'export (21/12/2026)

Dati: `report/FTMO_SLIPPAGE_DATI_2026-12-21.csv` (92 deal del conto 510359516 dal 02/12 al 21/12, script `ABTG_SlippageExport` v1.00 compilato ed eseguito da Claudio, tick letti per gli 8 ingressi stop sull'oro), analisi `backtest_runner/simulatore/slippage_export_analisi.py`, uscita completa `FTMO_SLIPPAGE_ANALISI_2026-12-21.txt`. Nessuna previsione scritta prima (misura descrittiva, dichiarato). Slippage = peggio del prezzo richiesto dall'ordine, in unita di prezzo.

## Oro, ingressi su ordine stop (8 fill, 5 episodi indipendenti: Emily e Stefy scattano insieme)
Media **1,95 USD/oz** (IC90 0,74-3,51), mediana **0,90** (0,37-2,53); prima 6 fill: 2,48 / 1,73. I due fill nuovi del 21/12 sono bassi (0,59 e 0,16). Rispetto alla scala del Monte Carlo (x1 = 2,5): media = **x0,78**, mediana = **x0,36**.
Scomposizione (tick): al primo tick che attraversa il prezzo dell'ordine il mercato e' gia' oltre di 0,91 in media (gap), poi altri 1,04 fino al fill. Esempio estremo, Emily 09/12: ordine 3821,37, primo tick 3825,07 (+3,70), fill 3829,31 (+7,94 totale) 341 ms dopo.
**Ritardo dal primo tick oltre il prezzo al fill: 186, 341, 1.108, 1.160, 1.548, 1.549, 1.743, 1.778 ms (mediana 1,35 s, oltre 1 s in 6 su 8).** Emily e Stefy sono eseguite nello stesso secondo. Il tick e' quello del terminale (stesso orologio server del deal), ma non si distingue ritardo di feed da ritardo di esecuzione.
Spread al momento del trigger: 0,39-1,11 USD (media 0,82): ampio perche' i trigger avvengono in mercato veloce (il tester assume 0,30).

## Uscite su stop loss
Oro n=10 media 0,32 USD/oz (IC90 0,10-0,56): uguale alla stima precedente (0,30). US30.cash n=6 media 1,20 punti (0,27-1,72), US100.cash n=3 media 0,80 (rumoroso), TSLA 0,045, USDJPY/CADJPY/AUDJPY ~0. Take profit oro n=3: -0,24 (a favore).

## Altri ingressi su ordine stop (senza tick)
US100.cash n=4 media 1,28 punti (0,22-3,37), US30.cash n=3 media -0,24 (a favore), JackTsla 0,03 USD, YenZoe 0,03 yen.

## Costi e volumi confermati
Commissione oro **2,385 EUR/lotto per lato** (n=32, 2,33-2,50), USDJPY 2,30, indici USA 0, TSLA 0,00175% del nozionale per lato. **Volumi TSLA: JackTsla 154 azioni e ArtùTsla 107 azioni = MaxLots (chiude la verifica sul primo ordine).** Il commento `ArtùTsla MEDIO` arriva al server con l'accento intatto.

## Letture
1. Con 8 fill la stima dello slippage d'ingresso sull'oro scende: **x0,36-0,78 invece di x0,55-1,0** (vedi Monte Carlo del 21/12: 2021-22 a x0,55 76-97% di passate, a x1 10-71%).
2. I numeri sono ancora pochi: 5 episodi indipendenti, 15 giorni, oro in regime di prezzo alto/volatile; lo slippage a prezzi bassi resta non misurato.
3. Il ritardo di 1-1,8 s e' molto sopra i 250 ms della soglia vista in R83 su DowCla (quel caso era uno stop stretto con modifica), ma il tester a 1000 ms (R81) costava solo -5% di PF a Emily/Stefy: il ritardo conta meno del gap iniziale.
4. Per gli indici USA (il tick non e' stato letto) lo slippage in ingresso e' piccolo (circa 1 punto) e quello in uscita sullo SL US30 ~1,2 punti, come assunto.

Nessun consiglio su taglie.
