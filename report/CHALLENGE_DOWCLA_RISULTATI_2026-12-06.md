# Challenge FTMO 80k con DowCla (il Dow nostro, V5 di `g`) (06/12/2026)

**Nome (Claudio, 06/12): DowCla.** Set rilasciati `forward_demo/DOWCLA_SET/DowCla_{PROP,MEDIO,ALTO}.set` (commento `DowCla PROP/MEDIO/ALTO`, magic 984011/12/13; identici ai set provati in R29 a parte il commento; `FTMO/` con `US30.cash` e venerdi 21:30 NON provato). Nei dati e negli script la gamba si chiama ancora `DowNostro` (nome di lavoro).

**Cosa:** Fase 1 (+10% = 88.000 da 80.000, limite giornaliero 5%, perdita totale 10% statica), partenza dal saldo reale 77.755,5, 92 partenze 2020-26, come per YenZoe. Serie giornaliere di DowCla dalle operazioni vere di R29 (PROP/MEDIO/ALTO con venerdi + hard SL; netto = report: +16.509 / +26.510 / +33.379) con flottante a barre M1 di US30.cash FTMO (minimo/massimo di barra x lotti x fattore di conversione per operazione, 0,905). Script `backtest_runner/simulatore/dow_serie.py`, `challenge_dow.py`, dati `CHALLENGE_DOW_DATI_2026-12-06.csv`. Regola (la stessa di sempre): 0 fallite, peggior giorno <= 3,5%, poi tempo minimo. Base = Zoe 0,5 + Artu 0,9 + ClauBigben 0,5 + GoldichiClau 0,15 (venerdi-safe). Guardian 4,7% simulato come per YenZoe (chiude tutto a -4,7%, stop 9,5%).

## Risultati (passa % / fallite per 5% giornaliero / stop 10% / non finite; mediana giorni; peggior giorno)
| combinazione | senza guardiano | con guardiano 4,7% |
|---|---|---|
| base 4 EA | 85 / 0 / 2 / 12 - 423,5 gg - 1,63% | 84 / 0 / 3 / 12 - 421 |
| DowCla da solo PROP / MEDIO / ALTO | 51 (45 non finite) - 1.227 / **82 (17 non finite) - 697** / 84 (1 stop, 14 non finite) - 579 gg; 1,71 / 2,83 / 3,50% | uguale / uguale / 82 (3 stop) - 562 |
| base + DowCla PROP / MEDIO / ALTO | 87 / 85 / 83 con **12 / 14 / 16 fallite** (stop 10%) - 281 / 256 / 245 gg | 87 / 84 / 80 (12 / 15 / 18) |
| base + YenZoe MEDIO + DowCla PROP / MEDIO | 98 / 98, 2 fallite - 258 / 238,5 gg - 3,12 / 3,15% | 98 / 96 (2 / 4 fallite) |
| base + Emily + DowCla PROP / MEDIO / ALTO | 100 / 100 / 100, 0 fallite - **206,5 / 197 / 186 gg** - 3,59 / 4,05 / 4,21% | invariato |
| base + Max + DowCla PROP / MEDIO / ALTO | 100, 0 fallite - 197,5 / 192,5 / 182 gg - 3,56 / 3,56 / 3,74% | invariato |
| base + Emily + YenZoe MEDIO + DowCla PROP / MEDIO | 100, 0 fallite - **187,5 / 172 gg** - 3,60 / 4,04% | invariato |
| YenZoe MEDIO + DowCla PROP / MEDIO (senza base) | 85 (14 non finite) 664,5 gg / **100 - 486 gg** - 2,85 / 2,89% | invariato |
Per confronto: base + Emily 236 gg (2,88%), base + Emily + YenZoe MEDIO 209 gg (3,32%), base + Max 214 gg (3,56%).

## Letture
- **Con la regola scritta (peggior giorno <= 3,5%) DowCla non entra nelle combinazioni vincenti:** tutte le combinazioni con un Golden e DowCla hanno peggior giorno 3,56-4,21% (la gamba oro piu DowCla nello stesso giorno), appena sopra. La migliore con la regola resta `base + Emily + YenZoe MEDIO` (209 gg, 3,32%). Se Claudio accetta fino a ~3,6%: `base + Emily + YenZoe MEDIO + DowCla PROP` fa 187,5 gg (-10%), con DowCla MEDIO 172 gg (-18%) ma 4,04%.
- **DowCla e YenZoe insieme (senza oro) sono la coppia piu solida fuori dall'oro: YenZoe MEDIO + DowCla MEDIO passano 92 partenze su 92, 0 fallite, 486 giorni (~16 mesi), peggior giorno 2,89%.** Da sola DowCla MEDIO fa 82% / 0 fallite / 697 gg.
- **Attenzione alla base in perdita:** `base + DowCla` ha 12-16 fallite su 92 contro 2 della sola base. Non e un errore di serie: le partenze 2020-09..2021-09 vedono la base scendere a ~73.200 (1,6% sopra i 72.000) per mesi (oro in calo 2021-22); un solo stop del Dow (28/06/2022: -628 punti, -1.372 PROP) porta l'equity sotto 72.000. Senza il Dow la stessa base resta li e si riprende dopo un anno. Cioe: DowCla accelera quando la base va bene ma, a cuscinetto quasi esaurito, un suo stop (-1.372 / -2.267 / -2.803 per PROP / MEDIO / ALTO) puo essere fatale. Con YenZoe nella miscela le fallite scendono a 2.
- Il guardiano 4,7% non scatta mai e costa 1-4 partenze per lo stop 9,5%.

## Limiti
Flottante a M1 di US30.cash FTMO (il tester era US30F_T = stesso dato convertito); lotti fissi (reale 0,8 x StartLots, scalano col prezzo); una sola finestra 2020-26 con oro in rialzo e indici in rialzo; set di Wim ottimizzato nel 2020-23; PF del 2021 negativo con il venerdi. Il venerdi costa -19% di PF (R29). Nessun consiglio su taglie.
