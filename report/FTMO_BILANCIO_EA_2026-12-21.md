# Challenge FTMO 510359516: bilancio per EA al 21/12/2026 17:44 (ReportHistory)

Fonte: `ReportHistory-510359516.xlsx` (46 posizioni, 02/12-21/12). Bilancio = equity 74.992,81 (80k di partenza: -5.007,19 = -6,3%); floor 72.000 a 2.992,81; obiettivo 88.000 a +13.007. Nessuna posizione aperta, 11 pendenti attivi (YenZoe, NasLory, Emily x3, Stefy x3, ScalpTommy, Jack x2 per il giorno).
**Il bilancio e sceso sotto 76.000 il 21/12 alle 16:42:55 = soglia della regola di ritirata R76 (chiusura <= 76.000 -> set RIT, cambio solo a conto piatto).**

Fasi: manuale + prima del 03/12 16:00 = 18 operazioni, -1.975,72 (incluso -1.018 CADJPY segnale esterno); solo EA dal 03/12 16:00 = 28 operazioni, -3.031,47, PF 0,13, 9 vincenti su 28 (32%): lordo + 446,9 / lordo - 3.478,4.

Solo EA, per EA (netto di commissioni e swap):
| EA | op | vincenti | netto |
|---|---|---|---|
| GoldenEmily MEDIO | 5 | 2 | -815,54 |
| ScalpTommy MEDIO | 3 | 0 | -510,80 |
| GoldichiClau | 5 | 1 | -449,12 |
| GoldenZoe | 2 | 0 | -440,33 |
| ArtùTsla MEDIO | 1 | 0 | -422,98 |
| StefyGold PROP | 3 | 1 | -281,38 |
| JackTsla MEDIO | 1 | 0 | -226,76 |
| NasLory MEDIO | 4 | 1 | -36,44 |
| YenZoe MEDIO | 1 | 1 | +18,54 |
| DowCla MEDIO | 3 | 3 | +133,34 |
(GoldenArtu e ClauBigben: nessuna operazione.)

Per settimana (solo EA): sett. 49 -268,5; 50 -303,6; 51 -1.095,4; 52 (fino al 21/12) -1.364,0.
Il 21/12: Emily e Stefy hanno aperto SELL insieme alle 16:31:28 a 3614,58, chiusi alle 16:42:55 dal TP trascinato 3627,3 (-468,6 e -305,1 = -773,7); ArtùTsla -423,0 (stop 395,55 contro 395,63, slippage trascurabile); ScalpTommy -167,3.
Lettura: perdita per il 70% oro (Emily, Stefy, Goldichi, Zoe), concentrata nelle ultime due settimane; Emily e Stefy aprono la stessa operazione nello stesso secondo (non sono due scommesse indipendenti); le perdite medie (~-183) sono ~3,7 volte le vincite medie (~-50 vs +50): coerente con trailing TP che chiude in perdita piccola (R70) e con regime laterale/inversione dell'oro. Con 28 operazioni e gambe correlate il campione non e decisivo, ma PF 0,13 contro 1,5-2,5 dei test non e piu rumore tranquillo. Nessuna decisione su taglie: decide Claudio.
