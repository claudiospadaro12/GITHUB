# Miscele per il FRATELLO di Claudio (EA diversi dalla riga 4 di Claudio) - 10/12/2026
Script `backtest_runner/simulatore/challenge_fratello.py` (derivato da `challenge_3nuovi.py`), dati `CHALLENGE_FRATELLO_DATI_2026-12-10.csv`. Esplorativo: **criteri NON pre-scritti.** Serie venerdi-safe dei test R25/R37, 92 partenze 2020-01..2025-06 da 77.600 su 80k, Guardian 4,7% (stop totale 9,5%).
Vincolo: nessun EA in comune con la riga 4 di Claudio (Zoe, Artu, ClauBigben, GoldichiClau, Emily, YenZoe, DowCla, StefyGold, NasLory). Restano solo gambe ORO: Max, Lory, Niky, Cla, ClauOro (Tommy escluso: giorno peggiore 6,2%).

| miscela | passate / 92 | fallite (stop 10%) | mediana giorni | giorno peggiore |
|---|---|---|---|---|
| F1 Max+Lory MEDIO | 92 | 0 | 246 | 3,6% |
| F2 Max+Lory+ClauOro MEDIO | 86 | 6 | 216 | 4,6% |
| F3 Lory+Niky+ClauOro MEDIO | 73 | 19 | 312 | 6,0% |
| F4 Max+Lory+Niky+ClauOro MEDIO | 71 | 21 | 179 | 6,9% |
| F5 + Cla (5 gambe) MEDIO | 69 | 23 | 132 | 8,2% |
| F6 Max+Lory+ClauOro PROP | 92 | 0 | 424 | 2,2% |
| F7 Max+Lory+Niky+ClauOro PROP | 92 | 0 | 325 | 3,3% |

**Lettura:** con regola 'zero fallite' le miscele del fratello sono **F1 (246 gg, 8 mesi)**, F7 (325 gg) e F6 (424 gg), tutte di sola oro. Piu gambe MEDIO = piu veloci ma 6-25% di fallite per lo stop totale (il guardiano non le salva: sono perdite lente). Rispetto alla riga 4 di Claudio (178 gg, 92/92) sono piu lente perche manca la diversificazione fuori oro (YenZoe, DowCla, NasLory, ClauBigben sono gia sul conto di Claudio).
**Limiti:** una finestra con oro in rialzo; tutte le gambe sono set UBS di Wim della stessa famiglia oro (correlazioni 0,25-0,5 fra loro) e stesso motore di quelli di Claudio: FTMO chiede strategia unica per conto e il rischio 'sembra la stessa strategia' NON e' risolto dalla scelta di EA diversi. Per aprire il fratello su altro mercato servirebbero set non-oro propri (es. un secondo YenZoe/DowCla con magic e parametri diversi, da testare). Nessun consiglio su taglie.
