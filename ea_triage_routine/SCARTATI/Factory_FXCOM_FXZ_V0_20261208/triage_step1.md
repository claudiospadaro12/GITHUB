# Triage STEP 1 - trades.csv

| cella | n | PF | win | R medio |
|---|---|---|---|---|
| baseline tutti | 3392 | 0.94 | 49% | -0.019 |
| baseline IS | 2039 | 0.92 | 48% | -0.025 |
| baseline OOS | 1353 | 0.97 | 51% | -0.009 |
| lordo PF 1.03, costo medio 0.027R, lordo medio +0.009R | | | | |
| long tutti / IS / OOS | 1680 | 0.97 | 51% | -0.010 / 1012 | 0.94 | 49% | -0.017 / 668 | 1.01 | 53% | +0.002 |
| short tutti / IS / OOS | 1712 | 0.91 | 48% | -0.027 / 1027 | 0.89 | 47% | -0.032 / 685 | 0.93 | 49% | -0.021 |
| tag FXZ_NZDUSD_V0 tutti / IS / OOS | 323 | 0.93 | 52% | -0.021 / 209 | 0.93 | 51% | -0.021 / 114 | 0.93 | 53% | -0.019 |
| tag FXZ_EURGBP_V0 tutti / IS / OOS | 335 | 1.08 | 51% | +0.023 / 205 | 0.97 | 49% | -0.009 / 130 | 1.29 | 54% | +0.073 |
| tag FXZ_GBPJPY_V0 tutti / IS / OOS | 370 | 0.88 | 50% | -0.038 / 227 | 0.87 | 50% | -0.044 / 143 | 0.91 | 50% | -0.029 |
| tag FXZ_GBPUSD_V0 tutti / IS / OOS | 356 | 1.03 | 51% | +0.008 / 208 | 0.89 | 49% | -0.031 / 148 | 1.23 | 55% | +0.063 |
| tag FXZ_EURUSD_V0 tutti / IS / OOS | 335 | 0.82 | 48% | -0.053 / 195 | 0.80 | 46% | -0.058 / 140 | 0.86 | 51% | -0.045 |
| tag FXZ_AUDUSD_V0 tutti / IS / OOS | 336 | 0.97 | 47% | -0.010 / 204 | 0.92 | 47% | -0.023 / 132 | 1.03 | 48% | +0.010 |
| tag FXZ_USDJPY_V0 tutti / IS / OOS | 346 | 0.97 | 51% | -0.010 / 202 | 0.94 | 49% | -0.019 / 144 | 1.00 | 55% | +0.002 |
| tag FXZ_USDCHF_V0 tutti / IS / OOS | 324 | 0.89 | 49% | -0.030 / 193 | 0.96 | 47% | -0.011 / 131 | 0.80 | 53% | -0.058 |
| tag FXZ_EURJPY_V0 tutti / IS / OOS | 351 | 1.10 | 53% | +0.030 / 211 | 1.16 | 54% | +0.045 / 140 | 1.02 | 52% | +0.006 |
| tag FXZ_USDCAD_V0 tutti / IS / OOS | 316 | 0.73 | 42% | -0.092 / 185 | 0.75 | 42% | -0.082 / 131 | 0.69 | 42% | -0.105 |

Ore tossiche (PF < soglia, n sufficiente): nessuna

Costi: {"lordo_medio_R": 0.008784451179055104, "costo_medio_R": 0.027425693688925872, "incidenza": 3.1220725267751908, "pf_lordo": 1.0307343815583199, "pf_netto": 0.9377704634880968, "pf_invertito_netto": 0.8827118382997349, "test_inversione_indicato": false, "inversione_sospetta": false}

MAE/MFE: {"mfe_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mfe_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "perdenti_con_mfe_ge_1R": 0.0, "vincenti_con_mae_ge_0.7R": 0.0}

Volatilita (terzili ATR): bassa: 1134 | 0.89 | 49% | -0.034; media: 1127 | 0.90 | 48% | -0.030; alta: 1131 | 1.03 | 51% | +0.008
