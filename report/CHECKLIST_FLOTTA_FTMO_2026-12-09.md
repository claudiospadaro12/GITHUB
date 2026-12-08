# Checklist caricamento flotta su FTMO (09/12/2026, terminale `C:\FTMO_P4` sul VPS, conto 510359516)

Regola: un passo per volta, dopo ogni EA guarda il giornale Esperti e il sorriso sul grafico. Set da `Carica` in `MQL5\Presets`. Nessun consiglio su taglie: scelte di Claudio.

| # | EA | Grafico | Set | Magic | Controllo dopo il caricamento |
|---|----|---------|-----|-------|-------------------------------|
| 0 | Prima: Algo Trading acceso, ora server = ora italiana + 1, Chrome chiuso | | | | |
| 1 | ABTG_Guardian_v118 | EURUSD M1 nuovo | 5_Guardian_v118_FTMO.set | 779001 | riga di avvio con 4,7% / 9,5% / 80000 |
| 2 | ABTG_FestiviGuard | grafico nuovo | default, `InpSoloLog=true` | - | avvio senza errori (prima festa 24/12 19:00) |
| 3 | GoldenZoe_H4 | XAUUSD H4 | 1_GoldenZoe_FTMO_rischio0.5.set | 972321 | Input stampati = set |
| 4 | GoldenArtu | XAUUSD H1 | 2_GoldenArtu_FTMO_rischio0.9.set | 974311 | **gia in funzione stanotte (log 00:05): verificare gli Input, rischio 0,9 e non il default** |
| 5 | ClauBigben | GBPUSD H4 | 3_ClauBigben_FTMO_rischio0.5.set | 976302 | rischio 0,5, chiusura venerdi 20 |
| 6 | GoldichiClau (v3.11) | XAUUSD H1 | 4_GoldichiClau_FTMO_rischio0.15.set | 979101 | rischio 0,15; se parte con default l'EA non parte (Alert) |
| 7 | GoldenEmily (UBS 9.99) | XAUUSD H1 | 6_GoldenEmily_MEDIO_FTMO.set | 982062 | licenza UBS attiva su 510359516 |
| 8 | YenZoe (UBS 9.99) | USDJPY D1 | 7_YenZoe_MEDIO_FTMO.set | 983012 | simbolo USDJPY ok |
| 9 | DowCla (UBS 9.99) | US30.cash M15 | 8_DowCla_MEDIO_FTMO.set (StartLots 40) | 984012 | **ULTIMO, solo dopo le Specifiche di US30.cash**: volume max >= lotto, primo ordine pendente = ~25-32 lotti x contratto 1 |

Dopo ogni passo: rilanciare `report/RIGA_PREPARA_FTMO_RIGA4.txt` con `$env:FTMO_DATI = "$env:APPDATA\MetaQuotes\Terminal\59EF0F89033F6F9CFF5584BD0E143756"; ` davanti. Mai cambiare magic/commento a set attivo.

Aperti (non provati): licenza UBS sul conto FTMO (max 10 attivazioni per EA), simbolo/tick size USDJPY e US30.cash su FTMO, FestiviGuard dal vivo, Guardian dal vivo (chiusure vere mai provate con gli EA), tutti i set FTMO mai provati sul feed FTMO (tester FTMO non utilizzabile). Simulazione di riferimento (oro in rialzo, una finestra): 92/92 passate, 174 giorni, giorno peggiore 4,0%.
