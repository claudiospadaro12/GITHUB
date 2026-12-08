# Triage STEP 1 - trades.csv

| cella | n | PF | win | R medio |
|---|---|---|---|---|
| baseline tutti | 4353 | 0.85 | 46% | -0.056 |
| baseline IS | 2613 | 0.84 | 45% | -0.057 |
| baseline OOS | 1740 | 0.85 | 47% | -0.055 |
| lordo PF 0.95, costo medio 0.038R, lordo medio -0.019R | | | | |
| long tutti / IS / OOS | 2049 | 0.89 | 48% | -0.038 / 1207 | 0.87 | 46% | -0.046 / 842 | 0.92 | 50% | -0.027 |
| short tutti / IS / OOS | 2304 | 0.81 | 44% | -0.073 / 1406 | 0.83 | 43% | -0.068 / 898 | 0.80 | 44% | -0.080 |
| tag CMT_Mais_FADE tutti / IS / OOS | 478 | 0.87 | 45% | -0.050 / 298 | 0.88 | 44% | -0.045 / 180 | 0.83 | 47% | -0.058 |
| tag CMT_Rame_FADE tutti / IS / OOS | 684 | 0.94 | 46% | -0.025 / 399 | 0.90 | 45% | -0.040 / 285 | 0.99 | 49% | -0.005 |
| tag CMT_Petrolio_WTI_FADE tutti / IS / OOS | 357 | 0.91 | 47% | -0.030 / 208 | 0.87 | 46% | -0.041 / 149 | 0.96 | 48% | -0.015 |
| tag CMT_Gasolio_riscaldamento_FADE tutti / IS / OOS | 401 | 0.92 | 46% | -0.026 / 249 | 0.98 | 47% | -0.007 / 152 | 0.84 | 46% | -0.059 |
| tag CMT_Soia_FADE tutti / IS / OOS | 523 | 0.86 | 46% | -0.056 / 329 | 0.80 | 43% | -0.083 / 194 | 0.97 | 49% | -0.009 |
| tag CMT_Zucchero_FADE tutti / IS / OOS | 418 | 0.68 | 41% | -0.123 / 269 | 0.69 | 41% | -0.120 / 149 | 0.68 | 41% | -0.127 |
| tag CMT_Gas_naturale_FADE tutti / IS / OOS | 401 | 0.79 | 45% | -0.073 / 242 | 0.83 | 45% | -0.054 / 159 | 0.73 | 45% | -0.102 |
| tag CMT_Grano_FADE tutti / IS / OOS | 385 | 0.79 | 47% | -0.078 / 221 | 0.78 | 46% | -0.081 / 164 | 0.81 | 48% | -0.074 |
| tag CMT_Benzina_FADE tutti / IS / OOS | 343 | 0.82 | 47% | -0.062 / 183 | 0.91 | 45% | -0.030 / 160 | 0.72 | 49% | -0.098 |
| tag CMT_Petrolio_Brent_FADE tutti / IS / OOS | 363 | 0.83 | 46% | -0.061 / 215 | 0.82 | 46% | -0.068 / 148 | 0.86 | 47% | -0.050 |

Ore tossiche (PF < soglia, n sufficiente): nessuna

Costi: {"lordo_medio_R": -0.01868757663141496, "costo_medio_R": 0.03763785833180174, "incidenza": 2.0140577386866845, "pf_lordo": 0.9462132552375014, "pf_netto": 0.8465545651849118, "pf_invertito_netto": 0.945472469830417, "test_inversione_indicato": false, "inversione_sospetta": false}

MAE/MFE: {"mfe_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mfe_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "perdenti_con_mfe_ge_1R": 0.0, "vincenti_con_mae_ge_0.7R": 0.0}

Volatilita (terzili ATR): bassa: 1455 | 0.76 | 44% | -0.098; media: 1448 | 0.96 | 47% | -0.015; alta: 1450 | 0.84 | 46% | -0.056
