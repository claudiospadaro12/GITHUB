# Triage STEP 1 - trades.csv

| cella | n | PF | win | R medio |
|---|---|---|---|---|
| baseline tutti | 619 | 0.98 | 57% | -0.008 |
| baseline IS | 371 | 1.01 | 57% | +0.005 |
| baseline OOS | 248 | 0.94 | 57% | -0.028 |
| lordo PF 1.24, costo medio 0.110R, lordo medio +0.102R | | | | |
| long tutti / IS / OOS | 314 | 0.79 | 54% | -0.106 / 184 | 0.84 | 54% | -0.078 / 130 | 0.73 | 54% | -0.146 |
| short tutti / IS / OOS | 305 | 1.22 | 59% | +0.093 / 187 | 1.21 | 59% | +0.087 / 118 | 1.23 | 60% | +0.102 |
| tag RATIO_Rame_Oro tutti / IS / OOS | 138 | 1.19 | 61% | +0.086 / 83 | 0.94 | 59% | -0.030 / 55 | 1.70 | 64% | +0.261 |
| tag RATIO_Mais_Grano tutti / IS / OOS | 126 | 1.38 | 61% | +0.155 / 78 | 1.29 | 63% | +0.126 / 48 | 1.54 | 58% | +0.202 |
| tag RATIO_Argento_Oro tutti / IS / OOS | 119 | 0.72 | 52% | -0.152 / 69 | 0.84 | 49% | -0.081 / 50 | 0.59 | 56% | -0.249 |
| tag RATIO_Soia_Mais tutti / IS / OOS | 126 | 1.00 | 61% | -0.001 / 80 | 1.41 | 66% | +0.137 / 46 | 0.61 | 52% | -0.239 |
| tag RATIO_Platino_Palladio tutti / IS / OOS | 110 | 0.68 | 46% | -0.166 / 61 | 0.65 | 41% | -0.177 / 49 | 0.71 | 53% | -0.153 |

Ore tossiche (PF < soglia, n sufficiente): nessuna

Costi: {"lordo_medio_R": 0.10185758686725255, "costo_medio_R": 0.11009820380916069, "incidenza": 1.0809033199721083, "pf_lordo": 1.2437027592527437, "pf_netto": 0.9824525812982394, "pf_invertito_netto": 0.6361008748991268, "test_inversione_indicato": false, "inversione_sospetta": false}

MAE/MFE: {"mfe_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mfe_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "perdenti_con_mfe_ge_1R": 0.0, "vincenti_con_mae_ge_0.7R": 0.0}

Volatilita (terzili ATR): bassa: 207 | 1.15 | 60% | +0.080; media: 205 | 0.80 | 53% | -0.110; alta: 207 | 1.01 | 57% | +0.004
