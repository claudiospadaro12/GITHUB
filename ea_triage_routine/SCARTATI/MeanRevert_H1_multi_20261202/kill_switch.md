# Kill-Switch (STEP 2): PROCEDI

Leve che reggono sull'OOS: solo_simboli_pf_is_ge_1

Baseline PF 0.92 (OOS 0.93). Leve testate: 6 (scelte su IS fino al 2018-01-12, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 2958 | 0.94 | 1938 | 0.97 | no |
| solo Short [NON scelta su IS: solo informativa] | 2986 | 0.87 | 2024 | 0.90 | no |
| togliere ore [16, 17, 18, 19] (server, scelta su IS) | 4796 | 0.92 | 2973 | 0.93 | no |
| solo simboli con PF IS>=1: ['FX_USDCAD'] | 566 | 1.07 | 390 | 1.05 | SI |
| togliere il terzile di volatilita 0 (0=bassa,2=alta), scelto su IS | 4405 | 0.94 | 2194 | 0.95 | no |
| take profit a 0.75R da MAE/MFE (scelto su IS, stima prudente) | 5944 | 0.91 | 3962 | 0.97 | no |

Nota: con 6 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
