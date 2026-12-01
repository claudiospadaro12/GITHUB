# Kill-Switch (STEP 2): PROCEDI

Leve che reggono sull'OOS: segmento:L1_FX_GBPJPY_DON55_H4

Baseline PF 0.93 (OOS 0.86). Leve testate: 16 (scelte su IS fino al 2018-03-28, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 2164 | 1.02 | 1467 | 0.84 | no |
| solo Short [NON scelta su IS: solo informativa] | 2062 | 0.95 | 1351 | 0.90 | no |
| solo segmento L1_FX_EURJPY_DON55_H4 [NON scelta su IS: solo informativa] | 438 | 0.92 | 271 | 0.96 | no |
| solo segmento L1_FX_GBPUSD_DON55_H4 [NON scelta su IS: solo informativa] | 435 | 1.15 | 298 | 0.81 | no |
| solo segmento L1_FX_USDCHF_DON55_H4 [NON scelta su IS: solo informativa] | 424 | 1.04 | 267 | 1.01 | no |
| solo segmento L1_FX_EURUSD_DON55_H4 [NON scelta su IS: solo informativa] | 447 | 0.89 | 283 | 0.75 | no |
| solo segmento L1_FX_USDJPY_DON55_H4 [NON scelta su IS: solo informativa] | 416 | 1.03 | 278 | 1.09 | no |
| solo segmento L1_FX_AUDUSD_DON55_H4 [NON scelta su IS: solo informativa] | 434 | 0.91 | 294 | 0.74 | no |
| solo segmento L1_FX_USDCAD_DON55_H4 [NON scelta su IS: solo informativa] | 412 | 0.98 | 288 | 0.86 | no |
| solo segmento L1_FX_EURGBP_DON55_H4 [NON scelta su IS: solo informativa] | 423 | 0.79 | 279 | 0.55 | no |
| solo segmento L1_FX_NZDUSD_DON55_H4 [NON scelta su IS: solo informativa] | 387 | 0.85 | 296 | 0.81 | no |
| solo segmento L1_FX_GBPJPY_DON55_H4 | 410 | 1.33 | 264 | 1.24 | SI |
| togliere ore [0] (server, scelta su IS) | 3903 | 1.03 | 2655 | 0.86 | no |
| solo simboli con PF IS>=1: ['FX_GBPUSD', 'FX_USDCHF', 'FX_USDJPY', 'FX_GBPJPY'] | 1685 | 1.13 | 1107 | 1.02 | no |
| togliere il terzile di volatilita 2 (0=bassa,2=alta), scelto su IS | 2356 | 1.09 | 2341 | 0.89 | no |
| take profit a 0.5R da MAE/MFE (scelto su IS, stima prudente) | 4226 | 0.98 | 2818 | 0.86 | no |

Nota: con 16 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
