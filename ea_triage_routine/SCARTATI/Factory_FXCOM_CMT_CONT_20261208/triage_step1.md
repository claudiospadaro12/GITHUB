# Triage STEP 1 - trades.csv

| cella | n | PF | win | R medio |
|---|---|---|---|---|
| baseline tutti | 4276 | 0.96 | 48% | -0.014 |
| baseline IS | 2566 | 0.97 | 49% | -0.010 |
| baseline OOS | 1710 | 0.95 | 46% | -0.019 |
| lordo PF 1.08, costo medio 0.039R, lordo medio +0.025R | | | | |
| long tutti / IS / OOS | 2221 | 1.00 | 50% | -0.001 / 1346 | 1.00 | 50% | -0.001 / 875 | 0.99 | 49% | -0.002 |
| short tutti / IS / OOS | 2055 | 0.92 | 46% | -0.027 / 1220 | 0.94 | 48% | -0.020 / 835 | 0.89 | 42% | -0.037 |
| tag CMT_Mais_CONT tutti / IS / OOS | 481 | 1.01 | 49% | +0.004 / 298 | 1.03 | 49% | +0.011 / 183 | 0.98 | 50% | -0.008 |
| tag CMT_Gasolio_riscaldamento_CONT tutti / IS / OOS | 391 | 0.84 | 47% | -0.056 / 248 | 0.80 | 49% | -0.073 / 143 | 0.92 | 45% | -0.028 |
| tag CMT_Petrolio_WTI_CONT tutti / IS / OOS | 345 | 0.93 | 48% | -0.023 / 202 | 0.97 | 51% | -0.008 / 143 | 0.87 | 43% | -0.044 |
| tag CMT_Rame_CONT tutti / IS / OOS | 680 | 0.95 | 46% | -0.019 / 393 | 1.01 | 48% | +0.003 / 287 | 0.88 | 43% | -0.048 |
| tag CMT_Soia_CONT tutti / IS / OOS | 501 | 0.94 | 48% | -0.023 / 312 | 1.04 | 50% | +0.013 / 189 | 0.79 | 44% | -0.081 |
| tag CMT_Zucchero_CONT tutti / IS / OOS | 416 | 1.09 | 53% | +0.029 / 266 | 1.10 | 53% | +0.028 / 150 | 1.09 | 52% | +0.030 |
| tag CMT_Gas_naturale_CONT tutti / IS / OOS | 401 | 0.93 | 49% | -0.022 / 235 | 0.92 | 49% | -0.024 / 166 | 0.95 | 51% | -0.019 |
| tag CMT_Grano_CONT tutti / IS / OOS | 372 | 0.97 | 46% | -0.013 / 218 | 0.92 | 47% | -0.029 / 154 | 1.03 | 44% | +0.011 |
| tag CMT_Benzina_CONT tutti / IS / OOS | 334 | 0.94 | 46% | -0.019 / 183 | 0.80 | 46% | -0.067 / 151 | 1.15 | 45% | +0.040 |
| tag CMT_Petrolio_Brent_CONT tutti / IS / OOS | 355 | 1.02 | 48% | +0.005 / 211 | 1.04 | 50% | +0.014 / 144 | 0.98 | 47% | -0.008 |

Ore tossiche (PF < soglia, n sufficiente): nessuna

Costi: {"lordo_medio_R": 0.02514151787820133, "costo_medio_R": 0.03864729004555078, "incidenza": 1.5371900070941809, "pf_lordo": 1.0769440368157308, "pf_netto": 0.9609041588842929, "pf_invertito_netto": 0.8288572794003269, "test_inversione_indicato": false, "inversione_sospetta": false}

MAE/MFE: {"mfe_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mfe_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "perdenti_con_mfe_ge_1R": 0.0, "vincenti_con_mae_ge_0.7R": 0.0}

Volatilita (terzili ATR): bassa: 1429 | 1.01 | 48% | +0.004; media: 1422 | 0.89 | 47% | -0.040; alta: 1425 | 0.99 | 49% | -0.004
