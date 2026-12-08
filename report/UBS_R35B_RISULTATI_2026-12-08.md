# UBS R35B, risultato (08/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR35B_20261208_2010` (22 MB, 678 file). 38/38 passate valide (qualita tick 100%). Parser: `backtest_pipeline/ubs_r35_parse.py ... B`; dati `report/UBS_NOTTE/RISULTATI_R35B_2026-12-08.csv` e `_SET.csv`. Criteri e previsioni scritti prima: `UBS_R35_CRITERI_2026-12-07.md` (cancelli invariati).

| Set | Controllo T (nostro / rif. R34A) | Varianti utilizzabili | Promosso (>=4/6) | PF tick mediano varianti |
|---|---|---|---|---|
| goldtradepro_a_9001 (oro D1) | 2,71 / 2,71, 82 op: riprodotto | 6/6 | SI | 3,04 |
| Zairex_c (oro D1) | 2,01 / 2,01, 121 op: riprodotto | 6/6 | SI | 2,10 |

- **2 set su 2 promossi, 12/12 varianti utilizzabili.** Nessuna caduta su A (2004-11), B (2012-19), T o cancello relativo. PF A 1,99-2,38, PF B 1,30-1,65 (il blocco B resta il piu debole, come in R34A), tick 1,85-3,61, DD tick 0,50-0,93.
- Previsioni verificabili: P1 (controllo riprodotto) SI; P7 (B il vincolo piu frequente) NO, nessuna caduta; P8 (mediana T varianti sotto il controllo) NO su entrambi; P9 (almeno un set 6/6) SI. P6 (>= 6 su 10 promossi) si giudica con R35C.
- **Limiti (non cancellati dal verdetto):** sono set oro D1 della stessa famiglia 'oro D1 di Wim' (GoldJack, R2, R34A): un solo edge, probabile correlazione fra loro e con le altre gambe oro. Le varianti +-20% hanno 80-99% di ingressi in comune con l'originale (misura R31): R35 prova la robustezza, NON rende i trade unici. Il T 2025-26 e contaminato dalla scelta di malek (set pescati su 2026). Non e fuori campione per i set di Wim (IS 2012-2023). D1: posizioni di giorni, weekend da gestire (chiusura venerdi + hard SL + FestiviGuard) prima di FTMO Standard.
- **Prossimo:** R35C (kp_goldnew_c, goldtradepro_a v7, goldreaper_8005, daytradepro_main), poi R37 (set PROP/MEDIO/ALTO nostri per i set che passano, nomi di Claudio). GinoLeoPro e GinoLeoRush (da 9001 e v7) hanno gia i set PROP/MEDIO/ALTO; Zairex_c e in R37 (nome provvisorio ZairexC).
