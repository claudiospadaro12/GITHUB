# Kill-Switch (STEP 2): SCARTA

nessuna leva porta il PF OOS a >= 1.05 con almeno 100 trade OOS; movimento lordo medio (+0.000R) inferiore ai costi (0.342R)

Baseline PF 0.59 (OOS 0.66). Leve testate: 5 (scelte su IS fino al 2018-04-04, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 11813 | 0.56 | 7915 | 0.70 | no |
| solo Short [NON scelta su IS: solo informativa] | 11270 | 0.54 | 7474 | 0.61 | no |
| togliere ore [4, 5, 6, 7] (server, scelta su IS) | 19457 | 0.58 | 12935 | 0.65 | no |
| togliere il terzile di volatilita 0 (0=bassa,2=alta), scelto su IS | 15504 | 0.65 | 10144 | 0.77 | no |
| take profit a 3R da MAE/MFE (scelto su IS, stima prudente) | 23083 | 0.53 | 15389 | 0.66 | no |

Nota: con 5 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
