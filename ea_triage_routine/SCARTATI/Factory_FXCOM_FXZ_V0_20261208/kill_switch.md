# Kill-Switch (STEP 2): SCARTA

nessuna leva porta il PF OOS a >= 1.05 con almeno 100 trade OOS; movimento lordo medio (+0.009R) inferiore ai costi (0.027R)

Baseline PF 0.94 (OOS 0.97). Leve testate: 16 (scelte su IS fino al 2018-01-25, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 1012 | 0.94 | 668 | 1.01 | no |
| solo Short [NON scelta su IS: solo informativa] | 1027 | 0.89 | 685 | 0.93 | no |
| solo segmento FXZ_NZDUSD_V0 [NON scelta su IS: solo informativa] | 209 | 0.93 | 114 | 0.93 | no |
| solo segmento FXZ_EURGBP_V0 [NON scelta su IS: solo informativa] | 205 | 0.97 | 130 | 1.29 | no |
| solo segmento FXZ_GBPJPY_V0 [NON scelta su IS: solo informativa] | 227 | 0.87 | 143 | 0.91 | no |
| solo segmento FXZ_GBPUSD_V0 [NON scelta su IS: solo informativa] | 208 | 0.89 | 148 | 1.23 | no |
| solo segmento FXZ_EURUSD_V0 [NON scelta su IS: solo informativa] | 195 | 0.80 | 140 | 0.86 | no |
| solo segmento FXZ_AUDUSD_V0 [NON scelta su IS: solo informativa] | 204 | 0.92 | 132 | 1.03 | no |
| solo segmento FXZ_USDJPY_V0 [NON scelta su IS: solo informativa] | 202 | 0.94 | 144 | 1.00 | no |
| solo segmento FXZ_USDCHF_V0 [NON scelta su IS: solo informativa] | 193 | 0.96 | 131 | 0.80 | no |
| solo segmento FXZ_EURJPY_V0 | 211 | 1.16 | 140 | 1.02 | no |
| solo segmento FXZ_USDCAD_V0 [NON scelta su IS: solo informativa] | 185 | 0.75 | 131 | 0.69 | no |
| togliere ore [1] (server, scelta su IS) | 2039 | 0.92 | 1353 | 0.97 | no |
| solo simboli con PF IS>=1: ['FXD_EURJPY'] | 211 | 1.16 | 140 | 1.02 | no |
| togliere il terzile di volatilita 1 (0=bassa,2=alta), scelto su IS | 1346 | 0.97 | 919 | 0.94 | no |
| take profit a 0.5R da MAE/MFE (scelto su IS, stima prudente) | 2039 | 0.92 | 1353 | 0.97 | no |

Nota: con 16 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
