# Combinazione piu robusta per la 1 Step 80k (26/12/2026)

Criteri e previsioni scritti prima: `CHALLENGE_1STEP_80K_ROBUSTA_CRITERI_2026-12-26.md`. Script `backtest_runner/simulatore/c1s_robusta1.py`, `c1s_robusta2.py`; dati `CHALLENGE_1STEP_80K_ROBUSTA_DATI_2026-12-26.csv`.

## Filtri e quante combinazioni restano
464.090 varianti -> ammesse in A, B e C (senza slippage, media, stress) con max 6 EA, giorno peggiore flottante in C <= 2,0% e DD chiuso in C <= 5,0%: **7.290** -> tenuta se una gamba UBS si rompe (togliendone una qualsiasi, 0 fallite e >= 90% delle partenze passate): **3.751** -> prime 300 per mediana in C provate con slippage D = 2 x C e con le partenze divise in due meta: **tutte e 300 senza fallite in D, 294 stabili nel tempo (le mediane delle due meta non differiscono di oltre il 50%)**.

## Le piu robuste (giorni mediani per +10%, p90 tra parentesi; Zoe/Artu = rischio % di GoldenZoe e GoldenArtu nostri)
| Combinazione | Zoe / Artu | C (stress) | D (2 x stress) | Giorno peggiore C / D | DD chiuso max C / D |
|---|---|---|---|---|---|
| **Prima per regola:** LoryDaq PROP + DowCla PROP + DowMax MEDIO + ScalpTommy ALTO | 1,3 / 0,9 | 82 (116) | 107 (146) | 1,96 / 2,10% | 4,9 / 5,3% |
| LoryDaq PROP + DowCla PROP + ScalpTommy ALTO + JackTsla PROP | 1,3 / 0,9 | 85 (111) | 107 (143) | 1,91 / 2,01% | 4,9 / 5,3% |
| **Piu prudente (senza ALTO), un solo EA nostro:** LoryDaq PROP + DowCla PROP + ScalpTommy MEDIO + JackTsla MEDIO + ArtuTsla PROP | 0,9 / 0 | 88 (125) | 110 (146) | 1,92 / 1,96% | 3,8 / 4,9% |
| **Piu prudente con due EA nostri:** LoryDaq PROP + DowCla PROP + ScalpTommy MEDIO + JackTsla MEDIO | 0,9 / 0,9 | 93 (122) | 128 (162) | 1,99 / 2,05% | 3,3 / 3,6% |

Valori senza slippage / con slippage medio delle stesse combinazioni sono nei dati e nel file precedente (per la prima: 66-73 giorni senza stress). Tutte e quattro: 0 fallite su 57 partenze in A, B, C e D; Guardian a 2,8% mai scattato.

## Previsioni (scritte prima)
- P1 (esistono sopravvissute, 85%): giusta. P2 (migliore sotto 100 giorni in C, 45%): SBAGLIATA (e successo: 82). P3 (la migliore senza Emily ne Stefy, 80%): giusta. P4 (la migliore contiene ScalpTommy, 75%): giusta. P5 (almeno una fallisce il filtro 2 x C, 60%): SBAGLIATA (0 fallite su 300). P6 (la migliore ha Zoe e Artu insieme, 45%): SBAGLIATA (e successo). Totale 3 giuste, 3 sbagliate.

## Cosa significa "robusta" qui, e cosa NO
- **E robusta allo slippage, alla perdita di una gamba e al tempo dentro questa finestra.** Non e robusta al regime di mercato: tutte contengono LoryDaq (nei test sui regimi nel 2013-16 perdeva: PF 0,84-0,99 con barre scalate, cancello ostili non passato; limite gia noto) e gambe su Dow e Nasdaq, che in questa finestra sono in rialzo; DowCla nel ribasso lungo del 2022 aveva PF 0,82.
- Le combinazioni sono tutte concentrate su Nasdaq, Dow, oro (via Zoe/Artu) e Tesla. Niente USDJPY (YenZoe) fra le prime: dopo i filtri 2 x C non era piu fra le piu veloci.
- ScalpTommy ALTO porta DD chiuso vicino al 5%: con 2 x C supera il 5% (5,3%), restando lontano dal 10%.
- Stessi limiti di prima: 25 mesi in rialzo, slippage dell'oro da 8 fill, Tesla assunto, Zoe/Artu a livello giorno (minimi sommati), GoldichiClau e ClauBigben assenti, 10% statico e minimo giorni non verificati. Nessun consiglio su taglie.
