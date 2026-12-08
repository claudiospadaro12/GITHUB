# Kill-Switch (STEP 2): PROCEDI

Leve che reggono sull'OOS: lato:solo_short, senza_terzile_vol_peggiore

Baseline PF 0.98 (OOS 0.94). Leve testate: 11 (scelte su IS fino al 2017-12-26, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long [NON scelta su IS: solo informativa] | 184 | 0.84 | 130 | 0.73 | no |
| solo Short | 187 | 1.21 | 118 | 1.23 | SI |
| solo segmento RATIO_Rame_Oro [NON scelta su IS: solo informativa] | 83 | 0.94 | 55 | 1.70 | no |
| solo segmento RATIO_Mais_Grano [NON scelta su IS: solo informativa] | 78 | 1.29 | 48 | 1.54 | no |
| solo segmento RATIO_Argento_Oro [NON scelta su IS: solo informativa] | 69 | 0.84 | 50 | 0.59 | no |
| solo segmento RATIO_Soia_Mais | 80 | 1.41 | 46 | 0.61 | no |
| solo segmento RATIO_Platino_Palladio [NON scelta su IS: solo informativa] | 61 | 0.65 | 49 | 0.71 | no |
| togliere ore [1] (server, scelta su IS) | 371 | 1.01 | 248 | 0.94 | no |
| solo simboli con PF IS>=1: ['Mais/Grano', 'Soia/Mais'] | 158 | 1.34 | 94 | 0.97 | no |
| togliere il terzile di volatilita 1 (0=bassa,2=alta), scelto su IS | 237 | 1.10 | 177 | 1.09 | SI |
| take profit a 0.5R da MAE/MFE (scelto su IS, stima prudente) | 371 | 1.01 | 248 | 0.94 | no |

Nota: con 11 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
