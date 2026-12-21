# PF per anno ripesati di GoldenZoe, GoldichiClau e GoldenArtu: risultati (21/12/2026)

Criteri e previsioni scritti prima: `ALLINEA_PF_RIPESATI_CRITERI_2026-12-21.md`. Script `backtest_runner/simulatore/pf_ripesati_oro.py`; tabella per anno `ALLINEA_PF_RIPESATI_PER_ANNO_2026-12-21.csv`. Oro M1 FTMO 2004-06..2026-11-18 (compatto), costo 0,35 USD/oz, swap long 5,5% annuo (Artu intraday: nessuno swap), replica Python a 1 minuto. Regimi dell'oro dal rendimento annuo D1 (anni parziali esclusi).

```
## Zoe_V2: 509 operazioni, PF totale 1.38, R netto 51.5, anni positivi 16/23
  rialzo    n= 325 anni=13 PF 1.70 R 56.3
  laterale  n= 144 anni= 7 PF 0.84 R -7.1
  ribasso   n=  26 anni= 2 PF 1.35 R 2.0
  OSTILI (laterale+ribasso) n=170 PF 0.90
  anni ribasso: 2013 PF 0.55 (n 10), 2015 PF 2.03 (n 16)
  anni laterale: 2008 1.37/22, 2012 1.00/21, 2014 0.85/17, 2016 1.45/20, 2018 0.43/21, 2021 0.49/24, 2022 0.97/19
  2004-14 PF 1.26 | 2015-22 1.20 | 2023-26 2.17
## Zoe_V0: 393 operazioni, PF totale 1.49, R netto 59.5, anni positivi 15/23
  rialzo    n= 250 anni=13 PF 1.89 R 62.1
  laterale  n= 111 anni= 7 PF 0.89 R -4.2
  ribasso   n=  21 anni= 2 PF 0.90 R -0.7
  OSTILI (laterale+ribasso) n=132 PF 0.89
  anni ribasso: 2013 PF 0.34 (n 9), 2015 PF 1.31 (n 12)
  anni laterale: 2008 3.60/14, 2012 0.59/16, 2014 0.63/15, 2016 1.88/16, 2018 0.47/15, 2021 0.30/20, 2022 1.20/15
  2004-14 PF 1.27 | 2015-22 1.38 | 2023-26 2.29
## Goldichi_v310: 2001 operazioni, PF totale 1.24, R netto 291.5, anni positivi 18/23
  rialzo    n=1155 anni=13 PF 1.35 R 245.5
  laterale  n= 614 anni= 7 PF 1.11 R 41.2
  ribasso   n= 155 anni= 2 PF 1.00 R -0.3
  OSTILI (laterale+ribasso) n=769 PF 1.09
  anni ribasso: 2013 PF 0.96 (n 84), 2015 PF 1.04 (n 71)
  anni laterale: 2008 1.91/86, 2012 1.05/94, 2014 1.07/66, 2016 1.36/88, 2018 0.69/108, 2021 0.80/94, 2022 1.21/78
  2004-14 PF 1.32 | 2015-22 1.13 | 2023-26 1.27
## Artu_P3: 342 operazioni, PF totale 1.92, R netto 49.6, anni positivi 21/23
  rialzo    n= 175 anni=13 PF 1.96 R 22.8
  laterale  n= 123 anni= 7 PF 1.83 R 18.5
  ribasso   n=  31 anni= 2 PF 2.18 R 6.5
  OSTILI (laterale+ribasso) n=154 PF 1.90
  anni ribasso: 2013 PF 1.95 (n 19), 2015 PF 2.80 (n 12)
  anni laterale: 2008 1.92/16, 2012 5.52/17, 2014 1.32/24, 2016 2.19/17, 2018 1.57/16, 2021 1.21/22, 2022 2.31/11
  2004-14 PF 2.00 | 2015-22 1.69 | 2023-26 2.39
```

## Lettura (limiti: repliche Python, 1 minuto, nessuno slippage, set vivi con rischio proprio)
- **GoldenArtu e l'unico dei tre che regge TUTTI i regimi:** PF ostili 1,90 (n 154), ribasso 2,18 (2013 1,95, 2015 2,80), laterale 1,83; 21 anni su 23 positivi. Intraday, nessuno swap.
- **GoldenZoe (V2 con venerdi) DIPENDE DAL RIALZO:** PF rialzo 1,70, ostili 0,90 (n 170). Nel laterale perde (0,84; 2018 0,43, 2021 0,49, 2014 0,85, 2022 0,97), nel ribasso 2013 0,55 (n 10) e 2015 2,03 (n 16); solo 26 operazioni in ribasso, cella non giudicabile (< 30). La V0 senza venerdi e peggio negli ostili (0,89/0,90). **Dicembre 2026 (oro in inversione dopo il rialzo, 03-18/12 PF reale 0,21 su 24 operazioni) e coerente col profilo di Zoe nei regimi non rialzisti.**
- **GoldichiClau (v3.10) e al limite:** PF ostili 1,09 (n 769, sotto 1,10 di poco), ribasso 1,00 (2013 0,96, 2015 1,04), laterale 1,11 (2018 0,69, 2021 0,80); rialzo 1,35. Regge senza guadagnare: vantaggio quasi tutto nel rialzo.
- Il PF 2004-14 ripesato (Zoe 1,26, Goldichi 1,32) e molto sopra quello del tester BCM col swap di oggi (Zoe IS ~1,04-1,06, Goldichi raw 0,89): lo swap sul prezzo vecchio falsava il tester (R42/R70-era).

## Previsioni (4/7)
P1 sbagliata (Zoe ostili 0,90, previsto >= 1,10 al 60%), P2 giusta (Goldichi 1,09 < 1,10), P3 giusta (Artu 1,90 con n 154), P4 giusta (Zoe 26 operazioni nel ribasso), P5 sbagliata (Goldichi 2015 PF 1,04, non in perdita), P6 sbagliata (Artu 2013 1,95, 2015 2,80; Zoe 2015 2,03), P7 giusta (Zoe e Goldichi 2004-14 ripesati molto sopra il tester BCM).

## Implicazioni (decide Claudio)
Nei regimi non rialzisti il contributo della flotta oro viene da Artu e dai set UBS (Emily, Max, ecc., gia misurati con PF ostili >= 1,10); Zoe e Goldichi pesano soprattutto nel rialzo. Nessuna modifica ai set; contatore prove +0 (nessuna leva provata). Non e una promozione.
