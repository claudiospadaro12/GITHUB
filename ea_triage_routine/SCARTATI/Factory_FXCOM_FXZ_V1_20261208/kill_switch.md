# Kill-Switch (STEP 2): SCARTA

nessuna leva porta il PF OOS a >= 1.05 con almeno 100 trade OOS; movimento lordo medio (-0.010R) inferiore ai costi (0.028R)

Baseline PF 0.87 (OOS 0.89). Leve testate: 16 (scelte su IS fino al 2017-11-22, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long [NON scelta su IS: solo informativa] | 623 | 0.84 | 394 | 0.96 | no |
| solo Short | 603 | 0.87 | 424 | 0.84 | no |
| solo segmento FXZ_NZDUSD_V1 [NON scelta su IS: solo informativa] | 136 | 0.75 | 67 | 0.93 | no |
| solo segmento FXZ_GBPJPY_V1 [NON scelta su IS: solo informativa] | 122 | 0.54 | 84 | 0.66 | no |
| solo segmento FXZ_GBPUSD_V1 [NON scelta su IS: solo informativa] | 121 | 0.84 | 88 | 1.25 | no |
| solo segmento FXZ_EURUSD_V1 [NON scelta su IS: solo informativa] | 122 | 0.84 | 77 | 0.73 | no |
| solo segmento FXZ_AUDUSD_V1 | 124 | 1.01 | 83 | 0.80 | no |
| solo segmento FXZ_USDJPY_V1 [NON scelta su IS: solo informativa] | 119 | 0.93 | 82 | 0.91 | no |
| solo segmento FXZ_USDCHF_V1 [NON scelta su IS: solo informativa] | 117 | 1.00 | 81 | 1.09 | no |
| solo segmento FXZ_EURJPY_V1 [NON scelta su IS: solo informativa] | 127 | 0.90 | 88 | 0.90 | no |
| solo segmento FXZ_EURGBP_V1 [NON scelta su IS: solo informativa] | 121 | 1.01 | 82 | 1.16 | no |
| solo segmento FXZ_USDCAD_V1 [NON scelta su IS: solo informativa] | 117 | 0.93 | 86 | 0.73 | no |
| togliere ore [1] (server, scelta su IS) | 1226 | 0.86 | 818 | 0.89 | no |
| solo simboli con PF IS>=1: ['FXD_AUDUSD', 'FXD_EURGBP'] | 245 | 1.01 | 165 | 0.95 | no |
| togliere il terzile di volatilita 2 (0=bassa,2=alta), scelto su IS | 671 | 0.91 | 690 | 0.88 | no |
| take profit a 0.5R da MAE/MFE (scelto su IS, stima prudente) | 1226 | 0.86 | 818 | 0.89 | no |

Nota: con 16 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
