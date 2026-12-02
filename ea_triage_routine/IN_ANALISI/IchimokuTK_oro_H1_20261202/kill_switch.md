# Kill-Switch (STEP 2): BASELINE_OK

PF IS 1.26 >= 1.25 e PF OOS 1.30 >= 1.15 con 2008 trade: l'EA non ha bisogno di recupero. Va al verdetto (plateau, anni positivi, DD prop), non si ottimizza.

Baseline PF 1.28 (OOS 1.30). Leve testate: 5 (scelte su IS fino al 2018-07-16, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 1205 | 1.26 | 803 | 1.30 | no |
| solo Short [NON scelta su IS: solo informativa] | 0 | nan | 0 | nan | no |
| togliere ore [15, 16, 17, 18] (server, scelta su IS) | 963 | 1.42 | 629 | 1.23 | no |
| togliere il terzile di volatilita 2 (0=bassa,2=alta), scelto su IS | 762 | 1.31 | 577 | 1.30 | no |
| take profit a 3R da MAE/MFE (scelto su IS, stima prudente) | 1205 | 1.14 | 803 | 1.14 | no |

Nota: con 5 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
