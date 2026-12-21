# PF per anno RIPESATI di GoldenZoe, GoldichiClau e GoldenArtu: criteri e previsioni (21/12/2026)

Scritto PRIMA di eseguire. Perche: nei report del tester BCM il PF per anno di Zoe/Goldichi e falsato dallo swap di OGGI su prezzi vecchi (oro 400-1.500 nel 2004-14) e Zoe ha pochissimi trade nel ribasso 2013 (11). Si usano le repliche Python gia validate (stesse regole dei set vivi), con costi FTMO: costo fisso 0,35 USD/oz a giro e **swap long 5,5% annuo del nozionale** (swap short non usato: solo long). Dati: oro M1 FTMO compatto 2004-06..2026-11-18 (riga 00:00 aggregata gia scartata). Nessun dato di dicembre (la serie compatta finisce il 18/11).

## Cosa si calcola
- **GoldenZoe**: H4 breakout canale 55, stop 3 ATR + trail 3 ATR, SOLO long, versione V2 con chiusura del venerdi (= set `_Venerdi` vivo) e, come riferimento, versione senza chiusura (V0). Fonte logica: `goldenzoe_venerdi.py`.
- **GoldichiClau** (Gold_Ichimoku_TK v3.10): H1, replica `ichimoku_venerdi.simula(fri=True)` (stop 1,5 ATR, uscita su cross opposto, venerdi 20:30 BCM), swap 5,5%.
- **GoldenArtu**: cella di riferimento P3 filtro (pivot 3 + compressione < 0,8 ATR14, SL 1 ATR, TP 3R, intraday, nessuno swap), `motore_breakout_d1_v2` con gap realistico.
- Per anno: operazioni, PF netto (somma R positivi / somma R negativi), R netto, anni positivi. Per regime dell'oro (da `ALLINEA_ORO_RENDIMENTI_ANNUI_2026-12-21.csv`: rialzo >= +10%, ribasso <= -10%, laterale altrimenti, anni parziali esclusi): PF aggregato con n.

## Cancelli (invariati)
Regge un regime ostile: PF aggregato ribasso+laterale >= 1,10 con >= 30 operazioni. Cella con < 30 operazioni = non giudicabile. Non e una promozione, e una tabella di confronto.

## Previsioni (probabilita che accada)
- P1: Zoe (V2) ha PF ostile (ribasso+laterale) >= 1,10 con >= 30 op: 60%.
- P2: Goldichi ha PF ostile < 1,10: 65%.
- P3: Artu ha PF ostile >= 1,10 con >= 30 op: 55%.
- P4: Zoe ha < 30 operazioni nel solo ribasso (2013+2015): 70%.
- P5: Goldichi ha il 2015 in perdita (PF < 1): 80%.
- P6: nessuno dei tre ha un anno di ribasso con PF >= 1,5: 60%.
- P7: la correzione dello swap (5,5% invece dello swap di oggi) cambia il PF 2004-14 di Zoe/Goldichi di oltre 0,15 rispetto al tester BCM: 85% (riferimento: Ichimoku BCM raw 0,89 contro 1,42 ripesato).

## Limiti
Repliche Python a 1 minuto (non tick); H1 costruita dal M1 compatto (la barra delle 00:00 del file FTMO ufficiale puo differire); nessuno slippage; 3 EA sullo stesso mercato; i set vivi hanno rischio e filtri propri (qui conta il PF per anno, non il rischio).
