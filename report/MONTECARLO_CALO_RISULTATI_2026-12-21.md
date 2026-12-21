# Monte Carlo con oro NON in rialzo (21/12/2026)

Criteri e previsioni scritti prima: `MONTECARLO_CALO_CRITERI_2026-12-21.md`. Script `backtest_runner/simulatore/montecarlo_calo.py <scratch> <csv> F1|F2` (env `PROP=1` = variante con slippage dell'oro proporzionale al prezzo, DICHIARATA ASSUNZIONE aggiunta dopo i risultati). Fase 1 80k, Guardian 4,7% / 9,5%, 5.000 percorsi, blocchi da 4 settimane, report a 1 minuto (slippage tester 0, quindi x * reale pieno). Dati: `MONTECARLO_CALO_F1_DATI`, `_F2_DATI`, `_F1_PROP_DATI`, `_F2_PROP_DATI` (2026-12-21.csv).

## F1 = 2021-2022 (oro -4% e ~0%), 7 gambe (Emily, Stefy PROP, YenZoe, DowCla, ScalpTommy, Jack, Artu)
| x | slippage oro COSTANTE (criteri): passate / fallite / non finite / gg | slippage oro PROPORZIONALE al prezzo (assunzione) |
|---|---|---|
| 0 | 100% / 0% / 0% / 99 | 100% / 0% / 0% / 99 |
| 0,55 | 76,3% / 13,1% / 10,6% / 210 | 97,4% / 1,6% / 1,0% / 154 |
| 1,0 | **9,9% / 84,4% / 5,7% / 173** | **71,1% / 17,5% / 11,5% / 215** |
| 2,0 | 0% / 100% | 2,6% / 96,4% |

Netto per gamba a x1 (costante): Emily -26.762, Stefy -11.252, YenZoe +4.380, DowCla +1.070, ScalpTommy +5.922, Jack +6.338, Artu +2.564. A x0: Emily +14.343, Stefy +3.875, YenZoe +8.799, DowCla +1.694, ScalpTommy +10.910, Jack +8.801, Artu +5.256.

## F2 = 2013-2015 (oro -28%, -2%, -10%), solo Emily, Stefy PROP, YenZoe (le altre gambe non esistono in quel periodo)
| x | costante: passate / fallite / non finite | proporzionale |
|---|---|---|
| 0 | 94,4% / 0% / 5,6% / 277 gg | uguale |
| 0,55 | 0% / 97,4% / 2,6% | 28,4% / 6,0% / 65,6% / 393 gg |
| 1,0 | 0% / 100% | 0,9% / 54,7% / 44,3% |
Netto a x0: Emily +13.640, Stefy +2.938, YenZoe +11.708 (USDJPY in rally 2013-15: favorevole a YenZoe). A x1 (costante) Emily -68.757, Stefy -20.514; (proporzionale) -14.158 / -5.064.

## Letture
1. **Con l'oro che non sale lo slippage reale distrugge le due gambe oro a ingresso con stop (Emily, Stefy):** a x1 sono in perdita netta in entrambe le finestre, mentre ScalpTommy, Jack, Artu, YenZoe e DowCla restano positive (piccole). Senza slippage la flotta passerebbe quasi sempre: e' lo slippage sugli stop dell'oro che decide.
2. **Il verdetto dipende da una cosa non misurata: lo slippage dell'oro a prezzi piu' bassi.** Misurato a 3.600-4.000 (6 fill in 3 giorni, uno spike); a prezzo/volatilita' piu' bassi in USD/oz e' probabilmente minore (proporzionale al prezzo: variante qui sopra), ma NON lo abbiamo misurato: l'intervallo reale in F1 a x1 e' fra 10% e 71% di passate.
3. **Coerente col Monte Carlo del 21/12** (2021-26 x1: 39%): quadro a tre finestre a x1 (slippage oro costante): 2025-26 tick 97%, 2021-26 39%, 2021-22 10%; 2013-15 0%.
4. **Messaggio operativo per Claudio (nessun consiglio su taglie):** le gambe oro con stop d'ingresso (Emily, Stefy; Zoe/Artu/Goldichi non misurati) sono quelle che portano il rischio di slippage; le altre gambe sono piu' robuste ma piccole. Per misurare davvero serve piu' campione di fill reali (ora 6 sull'oro).

## Previsioni (verificate)
P1 (F1 x1 passate < 70%, 60%) GIUSTA (9,9% costante; 71,1% con proporzionale: non e' la variante pre-registrata); P2 (F2 x0 passate < 50%, 65%) SBAGLIATA (94,4%: YenZoe da solo +11,7k nel 2013-15); P3 (F1 x1 fallite > 5%, 70%) GIUSTA; P4 (ScalpTommy > 0 a x1 in F1, 60%) GIUSTA (+5.922); P5 (F2 x1 fallite > passate, 65%) GIUSTA. **4/5.**

## Limiti
F2 solo 3 gambe e 36 mesi (~9 blocchi); F1 24 mesi (~6 blocchi); nessun flottante; set ottimizzati dal fornitore su periodi che includono queste finestre (in campione); Zoe/Artu/ClauBigben/Goldichi/NasLory assenti; slippage da 6 fill. Nessun consiglio su taglie.
