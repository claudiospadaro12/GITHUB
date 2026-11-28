# GoldJack (= set n. 4 `O04_XAUUSD_D1_GVD_SEL_p233`, motore UBS 9.5 di Wim): per quanti giorni tiene le posizioni (28/11/2026)
Script `backtest_pipeline/ubs_terzo_ea_durata.py` (apertura/chiusura dalle operazioni dei report R4 e R5, abbinate FIFO; GoldenZoe dalla ricostruzione H4). Domanda: serve un conto che consenta di tenere posizioni nel weekend (FTMO funded Standard non lo consente; Swing/Challenge/Verification si)?

| EA / periodo | Operazioni | Durata mediana | Media | 90% sotto | Massima | Oltre 1 giorno | Attraversa il weekend |
|---|---|---|---|---|---|---|---|
| **GoldJack 2004-12** | 130 | ~15 min (0,01 g) | 1,4 ore | ~1,2 ore | 2,7 giorni | 1% | **1 su 130 (1%)** |
| **GoldJack 2023-24 (hold-out)** | 33 | ~15 min | 2 ore | ~1,2 ore | 2,2 giorni | 3% | **1 su 33 (3%)** |
| **GoldJack 2025-26 (tick)** | 28 | ~15 min | 2 ore | ~1,4 ore | 2,1 giorni | 4% | **1 su 28 (4%)** |
| GoldenZoe 2004-26 | 396 | 3,8 giorni | 4,5 giorni | 9,2 giorni | 20 giorni | 86% | **57%** |
| GoldenZoe 2025-26 | 39 | 3,5 giorni | 4,0 giorni | 7,8 giorni | 12 giorni | 87% | **49%** |

**Lettura:** GoldJack chiude quasi sempre in minuti o poche ore (stop e target stretti); quasi tutte le posizioni sono gia' chiuse prima del weekend e solo 1 operazione per periodo attraversa il sabato. Il vincolo FTMO "niente posizioni oltre una pausa > 2 ore" riguarda quindi **GoldenZoe (circa meta' delle operazioni attraversa il weekend)**, non GoldJack (se la regola e' applicata alla lettera, 1-4% delle operazioni di GoldJack e' a rischio, da chiarire con FTMO). Limiti: durate dal tester a barre da 1 minuto e a tick 2025-26; GoldenZoe e' una ricostruzione H4; il giorno chiuso/vuoto e le pause di mercato giornaliere non sono analizzate; la regola FTMO sulle news (2 minuti prima/dopo sul funded Standard) non e' stata misurata su GoldJack.
