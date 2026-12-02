# Triage STEP 1 - trades.csv

| cella | n | PF | win | R medio |
|---|---|---|---|---|
| baseline tutti | 383 | 0.66 | 35% | -0.297 |
| baseline IS | 230 | 0.68 | 37% | -0.279 |
| baseline OOS | 153 | 0.62 | 31% | -0.323 |
| lordo PF 1.14, costo medio 0.386R, lordo medio +0.090R | | | | |
| long tutti / IS / OOS | 168 | 0.75 | 37% | -0.204 / 106 | 0.82 | 41% | -0.149 / 62 | 0.64 | 31% | -0.297 |
| short tutti / IS / OOS | 215 | 0.59 | 33% | -0.369 / 124 | 0.57 | 35% | -0.390 / 91 | 0.61 | 32% | -0.341 |
| tag HARSI tutti / IS / OOS | 383 | 0.66 | 35% | -0.297 / 230 | 0.68 | 37% | -0.279 / 153 | 0.62 | 31% | -0.323 |

Ore tossiche (PF < soglia, n sufficiente): [15, 16, 17]

Costi: {"lordo_medio_R": 0.08956670031634055, "costo_medio_R": 0.38634812110598665, "incidenza": 4.31352410819472, "pf_lordo": 1.1396199070174209, "pf_netto": 0.6570525976009465, "pf_invertito_netto": 0.4857564538316255, "test_inversione_indicato": true, "inversione_sospetta": false}

MAE/MFE: {"mfe_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mfe_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_vincenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "mae_perdenti": {"p25": NaN, "p50": NaN, "p75": NaN, "p90": NaN}, "perdenti_con_mfe_ge_1R": 0.0, "vincenti_con_mae_ge_0.7R": 0.0}

Volatilita (terzili ATR): bassa: 128 | 0.46 | 36% | -0.564; media: 127 | 0.86 | 39% | -0.109; alta: 128 | 0.73 | 30% | -0.215
