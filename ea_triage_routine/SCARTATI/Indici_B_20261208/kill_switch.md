# Kill-Switch (STEP 2): PROCEDI

Leve che reggono sull'OOS: solo_simboli_pf_is_ge_1

Baseline PF 0.94 (OOS 0.92). Leve testate: 4 (scelte su IS fino al 2016-05-23, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 1916 | 1.01 | 1400 | 0.99 | no |
| solo Short [NON scelta su IS: solo informativa] | 1002 | 0.84 | 544 | 0.76 | no |
| togliere ore [1] (server, scelta su IS) | 2918 | 0.95 | 1944 | 0.92 | no |
| solo simboli con PF IS>=1: ['Nikkei225', 'Nasdaq100', 'HangSeng'] | 1398 | 1.04 | 912 | 1.08 | SI |

Nota: con 4 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
