# Triage STEP 1 - trades.csv

| cella | n | PF | win | R medio |
|---|---|---|---|---|
| baseline tutti | 2008 | 1.28 | 35% | +0.174 |
| baseline IS | 1205 | 1.26 | 35% | +0.160 |
| baseline OOS | 803 | 1.30 | 33% | +0.195 |
| lordo PF 1.54, costo medio 0.127R, lordo medio +0.301R | | | | |
| long tutti / IS / OOS | 2008 | 1.28 | 35% | +0.174 / 1205 | 1.26 | 35% | +0.160 / 803 | 1.30 | 33% | +0.195 |
| short tutti / IS / OOS | 0 | - | - | - / 0 | - | - | - / 0 | - | - | - |
| tag IchimokuTK tutti / IS / OOS | 2008 | 1.28 | 35% | +0.174 / 1205 | 1.26 | 35% | +0.160 / 803 | 1.30 | 33% | +0.195 |

Ore tossiche (PF < soglia, n sufficiente): [8, 19, 20]

Costi: {"lordo_medio_R": 0.3012278080642211, "costo_medio_R": 0.12708903370966315, "incidenza": 0.42190339107924607, "pf_lordo": 1.5358439830715334, "pf_netto": 1.2769217246085405, "pf_invertito_netto": 0.538328914695436, "test_inversione_indicato": false, "inversione_sospetta": false}

MAE/MFE: {"mfe_vincenti": {"p25": 2.1096383111250088, "p50": 3.4101195199725187, "p75": 5.325147444556398, "p90": 7.974299451581417}, "mfe_perdenti": {"p25": 0.14083753230654994, "p50": 0.46205383696859736, "p75": 1.0536897992215528, "p90": 1.853946680552014}, "mae_vincenti": {"p25": 0.16721520076961838, "p50": 0.3663424413522579, "p75": 0.6219123505976176, "p90": 0.8207830596834349}, "mae_perdenti": {"p25": 0.48538695767530116, "p50": 0.7165424761763182, "p75": 0.8752580383033075, "p90": 0.9510917133995047}, "perdenti_con_mfe_ge_1R": 0.2595129375951294, "vincenti_con_mae_ge_0.7R": 0.18155619596541786}

Volatilita (terzili ATR): bassa: 670 | 1.36 | 30% | +0.257; media: 669 | 1.24 | 36% | +0.145; alta: 669 | 1.22 | 38% | +0.120
