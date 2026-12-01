# Kill-Switch (STEP 2): SCARTA

nessuna leva porta il PF OOS a >= 1.05 con almeno 100 trade OOS; movimento lordo medio (+0.005R) inferiore ai costi (0.022R)

Baseline PF 0.95 (OOS 0.89). Leve testate: 16 (scelte su IS fino al 2018-04-19, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 3433 | 1.05 | 2341 | 0.87 | no |
| solo Short [NON scelta su IS: solo informativa] | 3396 | 0.94 | 2209 | 0.91 | no |
| solo segmento L1_FX_EURUSD_DON20_H4 [NON scelta su IS: solo informativa] | 715 | 0.97 | 458 | 0.87 | no |
| solo segmento L1_FX_USDCHF_DON20_H4 [NON scelta su IS: solo informativa] | 681 | 1.02 | 442 | 0.91 | no |
| solo segmento L1_FX_GBPUSD_DON20_H4 [NON scelta su IS: solo informativa] | 716 | 1.01 | 463 | 0.81 | no |
| solo segmento L1_FX_USDCAD_DON20_H4 [NON scelta su IS: solo informativa] | 671 | 0.98 | 449 | 0.92 | no |
| solo segmento L1_FX_AUDUSD_DON20_H4 [NON scelta su IS: solo informativa] | 699 | 0.90 | 479 | 0.73 | no |
| solo segmento L1_FX_USDJPY_DON20_H4 [NON scelta su IS: solo informativa] | 690 | 0.99 | 453 | 1.22 | no |
| solo segmento L1_FX_EURGBP_DON20_H4 [NON scelta su IS: solo informativa] | 674 | 0.90 | 446 | 0.62 | no |
| solo segmento L1_FX_NZDUSD_DON20_H4 [NON scelta su IS: solo informativa] | 627 | 0.93 | 462 | 0.86 | no |
| solo segmento L1_FX_GBPJPY_DON20_H4 | 665 | 1.24 | 452 | 1.04 | no |
| solo segmento L1_FX_EURJPY_DON20_H4 [NON scelta su IS: solo informativa] | 691 | 1.02 | 446 | 1.02 | no |
| togliere ore [0] (server, scelta su IS) | 6243 | 1.01 | 4212 | 0.88 | no |
| solo simboli con PF IS>=1: ['FX_USDCHF', 'FX_GBPUSD', 'FX_GBPJPY', 'FX_EURJPY'] | 2753 | 1.07 | 1803 | 0.95 | no |
| togliere il terzile di volatilita 2 (0=bassa,2=alta), scelto su IS | 3806 | 1.09 | 3781 | 0.92 | no |
| take profit a 0.5R da MAE/MFE (scelto su IS, stima prudente) | 6829 | 0.99 | 4550 | 0.89 | no |

Nota: con 16 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
