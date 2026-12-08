# Triage STEP 1 - trades.csv

| cella | n | PF | win | R medio |
|---|---|---|---|---|
| baseline tutti | 2044 | 0.87 | 48% | -0.038 |
| baseline IS | 1226 | 0.86 | 47% | -0.042 |
| baseline OOS | 818 | 0.89 | 50% | -0.033 |
| lordo PF 0.96, costo medio 0.028R, lordo medio -0.010R | | | | |
| long tutti / IS / OOS | 1017 | 0.89 | 49% | -0.034 / 623 | 0.84 | 47% | -0.047 / 394 | 0.96 | 53% | -0.013 |
| short tutti / IS / OOS | 1027 | 0.86 | 47% | -0.043 / 603 | 0.87 | 46% | -0.037 / 424 | 0.84 | 47% | -0.051 |
| tag FXZ_NZDUSD_V1 tutti / IS / OOS | 203 | 0.80 | 48% | -0.063 / 136 | 0.75 | 46% | -0.084 / 67 | 0.93 | 52% | -0.020 |
| tag FXZ_GBPJPY_V1 tutti / IS / OOS | 206 | 0.59 | 43% | -0.151 / 122 | 0.54 | 43% | -0.176 / 84 | 0.66 | 43% | -0.114 |
| tag FXZ_GBPUSD_V1 tutti / IS / OOS | 209 | 1.01 | 51% | +0.002 / 121 | 0.84 | 46% | -0.044 / 88 | 1.25 | 57% | +0.064 |
| tag FXZ_EURUSD_V1 tutti / IS / OOS | 199 | 0.79 | 48% | -0.065 / 122 | 0.84 | 48% | -0.041 / 77 | 0.73 | 48% | -0.103 |
| tag FXZ_AUDUSD_V1 tutti / IS / OOS | 207 | 0.91 | 46% | -0.026 / 124 | 1.01 | 48% | +0.002 / 83 | 0.80 | 43% | -0.068 |
| tag FXZ_USDJPY_V1 tutti / IS / OOS | 201 | 0.92 | 50% | -0.023 / 119 | 0.93 | 48% | -0.019 / 82 | 0.91 | 54% | -0.028 |
| tag FXZ_USDCHF_V1 tutti / IS / OOS | 198 | 1.03 | 52% | +0.009 / 117 | 1.00 | 49% | -0.000 / 81 | 1.09 | 57% | +0.021 |
| tag FXZ_EURJPY_V1 tutti / IS / OOS | 215 | 0.90 | 50% | -0.031 / 127 | 0.90 | 49% | -0.031 / 88 | 0.90 | 51% | -0.032 |
| tag FXZ_EURGBP_V1 tutti / IS / OOS | 203 | 1.07 | 50% | +0.017 / 121 | 1.01 | 47% | +0.002 / 82 | 1.16 | 54% | +0.039 |
| tag FXZ_USDCAD_V1 tutti / IS / OOS | 203 | 0.84 | 43% | -0.050 / 117 | 0.93 | 45% | -0.019 / 86 | 0.73 | 41% | -0.093 |

Ore tossiche (PF < soglia, n sufficiente): nessuna

Costi: {"lordo_medio_R": -0.010481312637701311, "costo_medio_R": 0.027786608097077718, "incidenza": 2.6510618524181035, "pf_lordo": 0.9630841887319747, "pf_netto": 0.8715724575349983, "pf_invertito_netto": 0.9398424830090879, "test_inversione_indicato": false, "inversione_sospetta": false}

MAE/MFE: {"mfe_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mfe_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "perdenti_con_mfe_ge_1R": 0.0, "vincenti_con_mae_ge_0.7R": 0.0}

Volatilita (terzili ATR): bassa: 684 | 0.84 | 49% | -0.053; media: 677 | 0.95 | 48% | -0.013; alta: 683 | 0.83 | 47% | -0.048
