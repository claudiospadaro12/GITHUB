# Kill-Switch (STEP 2): SCARTA

nessuna leva porta il PF OOS a >= 1.05 con almeno 100 trade OOS; movimento lordo medio (-0.019R) inferiore ai costi (0.038R)

Baseline PF 0.85 (OOS 0.85). Leve testate: 15 (scelte su IS fino al 2017-09-26, valutate su OOS).

| leva | n IS | PF IS | n OOS | PF OOS | passa |
|---|---|---|---|---|---|
| solo Long | 1207 | 0.87 | 842 | 0.92 | no |
| solo Short [NON scelta su IS: solo informativa] | 1406 | 0.83 | 898 | 0.80 | no |
| solo segmento CMT_Mais_FADE [NON scelta su IS: solo informativa] | 298 | 0.88 | 180 | 0.83 | no |
| solo segmento CMT_Rame_FADE [NON scelta su IS: solo informativa] | 399 | 0.90 | 285 | 0.99 | no |
| solo segmento CMT_Petrolio_WTI_FADE [NON scelta su IS: solo informativa] | 208 | 0.87 | 149 | 0.96 | no |
| solo segmento CMT_Gasolio_riscaldamento_FADE | 249 | 0.98 | 152 | 0.84 | no |
| solo segmento CMT_Soia_FADE [NON scelta su IS: solo informativa] | 329 | 0.80 | 194 | 0.97 | no |
| solo segmento CMT_Zucchero_FADE [NON scelta su IS: solo informativa] | 269 | 0.69 | 149 | 0.68 | no |
| solo segmento CMT_Gas_naturale_FADE [NON scelta su IS: solo informativa] | 242 | 0.83 | 159 | 0.73 | no |
| solo segmento CMT_Grano_FADE [NON scelta su IS: solo informativa] | 221 | 0.78 | 164 | 0.81 | no |
| solo segmento CMT_Benzina_FADE [NON scelta su IS: solo informativa] | 183 | 0.91 | 160 | 0.72 | no |
| solo segmento CMT_Petrolio_Brent_FADE [NON scelta su IS: solo informativa] | 215 | 0.82 | 148 | 0.86 | no |
| togliere ore [1] (server, scelta su IS) | 2613 | 0.84 | 1740 | 0.85 | no |
| togliere il terzile di volatilita 0 (0=bassa,2=alta), scelto su IS | 1775 | 0.92 | 1123 | 0.87 | no |
| take profit a 0.5R da MAE/MFE (scelto su IS, stima prudente) | 2613 | 0.84 | 1740 | 0.85 | no |

Nota: con 15 leve testate un passaggio isolato puo essere caso; in tal caso lo STEP 3 deve confermarlo con IS/OOS e plateau.
