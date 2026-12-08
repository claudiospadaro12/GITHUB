# Kill-Switch (STEP 2): PROCEDI

Leve che reggono sull'OOS: segmento:CMT_Zucchero_CONT

Baseline PF 0.96 (OOS 0.95). Leve testate: 16 (scelte su IS fino al 2017-09-14, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 1346 | 1.00 | 875 | 0.99 | no |
| solo Short [NON scelta su IS: solo informativa] | 1220 | 0.94 | 835 | 0.89 | no |
| solo segmento CMT_Mais_CONT [NON scelta su IS: solo informativa] | 298 | 1.03 | 183 | 0.98 | no |
| solo segmento CMT_Gasolio_riscaldamento_CONT [NON scelta su IS: solo informativa] | 248 | 0.80 | 143 | 0.92 | no |
| solo segmento CMT_Petrolio_WTI_CONT [NON scelta su IS: solo informativa] | 202 | 0.97 | 143 | 0.87 | no |
| solo segmento CMT_Rame_CONT [NON scelta su IS: solo informativa] | 393 | 1.01 | 287 | 0.88 | no |
| solo segmento CMT_Soia_CONT [NON scelta su IS: solo informativa] | 312 | 1.04 | 189 | 0.79 | no |
| solo segmento CMT_Zucchero_CONT | 266 | 1.10 | 150 | 1.09 | SI |
| solo segmento CMT_Gas_naturale_CONT [NON scelta su IS: solo informativa] | 235 | 0.92 | 166 | 0.95 | no |
| solo segmento CMT_Grano_CONT [NON scelta su IS: solo informativa] | 218 | 0.92 | 154 | 1.03 | no |
| solo segmento CMT_Benzina_CONT [NON scelta su IS: solo informativa] | 183 | 0.80 | 151 | 1.15 | no |
| solo segmento CMT_Petrolio_Brent_CONT [NON scelta su IS: solo informativa] | 211 | 1.04 | 144 | 0.98 | no |
| togliere ore [1] (server, scelta su IS) | 2566 | 0.97 | 1710 | 0.95 | no |
| solo simboli con PF IS>=1: ['CMD_Mais', 'CMD_Rame', 'CMD_Soia', 'CMD_Zucchero', 'CMD_Petrolio_Brent'] | 1480 | 1.04 | 953 | 0.92 | no |
| togliere il terzile di volatilita 1 (0=bassa,2=alta), scelto su IS | 1718 | 1.00 | 1136 | 0.99 | no |
| take profit a 0.5R da MAE/MFE (scelto su IS, stima prudente) | 2566 | 0.97 | 1710 | 0.95 | no |

Nota: con 16 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
