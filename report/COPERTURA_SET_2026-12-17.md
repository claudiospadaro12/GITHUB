# Copertura dei set UBS (17/12/2026)

Fonte: `report/UBS_INVENTARIO/master_inventory.csv` (1.466 file .set) raggruppati per impronta (simbolo, TF, Exit_stop, Exit_limit) = **443 gruppi di strategie distinte**; misurati (impronta presente nei set dei nostri round R in repo, o nome citato nei JOBS) = **141**. **Il numero dei misurati e un MINIMO**: molti zip di set dei round vecchi (R1b, R34, COMM, OTT...) non sono nel repo e i nomi generici non si abbinano. Le righe con `?` hanno il simbolo dedotto dal nome (non verificato).

| simbolo | gruppi | misurati | file |
|---|---:|---:|---:|
| XAUUSD | 130 | 59 | 383 |
| ? | 51 | 0 | 131 |
| BTC | 37 | 0 | 153 |
| USTEC | 26 | 7 | 80 |
| EURUSD | 24 | 15 | 71 |
| US30 | 24 | 8 | 88 |
| USDJPY | 22 | 12 | 66 |
| US500 | 19 | 4 | 51 |
| XAGUSD | 18 | 7 | 49 |
| US30? | 13 | 3 | 49 |
| TSLA | 12 | 11 | 105 |
| USTEC? | 11 | 0 | 71 |
| PETROLIO | 8 | 0 | 22 |
| DE40? | 7 | 0 | 34 |
| XAUUSD? | 7 | 1 | 34 |
| DE40 | 4 | 2 | 12 |
| PETROLIO? | 4 | 0 | 7 |
| US500? | 4 | 0 | 12 |
| BTC? | 3 | 0 | 7 |
| GBPUSD | 3 | 2 | 7 |
| EURJPY | 2 | 2 | 3 |
| GBPJPY | 2 | 2 | 3 |
| AAPL | 1 | 0 | 4 |
| AUDJPY | 1 | 1 | 2 |
| AUDUSD | 1 | 1 | 2 |
| CHFJPY | 1 | 1 | 3 |
| EURAUD | 1 | 1 | 2 |
| EURNZD | 1 | 1 | 2 |
| EURUSD? | 1 | 0 | 2 |
| F40 | 1 | 0 | 2 |
| JP225 | 1 | 0 | 3 |
| NZDUSD | 1 | 1 | 2 |
| STOXX50 | 1 | 0 | 2 |
| USDCAD | 1 | 0 | 2 |

## Non misurati, non oro (esempi per gruppo)

- AAPL H1 stop 20000.0 / limit 250000.0 (4 file): `UBS-AAPL.NAS-H1-AAPP07.set`
- BTC - stop 74000.0 / limit 30000.0 (11 file): `H1_C.set`
- BTC - stop 30000.0 / limit 56000.0 (4 file): `H1_O.set`
- BTC - stop 66000.0 / limit 98000.0 (8 file): `H1_J.set`
- BTC - stop 38000.0 / limit 20000.0 (3 file): `H1_E.set`
- BTC - stop 100000.0 / limit 100000.0 (7 file): `H1_M.set`
- BTC - stop 78000.0 / limit 30000.0 (3 file): `H1_B.set`
- BTC - stop 60000.0 / limit 94000.0 (1 file): `H1_K.set`
- BTC - stop 60000.0 / limit 100000.0 (1 file): `H1_G.set`
- BTC - stop 50000.0 / limit 56000.0 (1 file): `H1_L.set`
- BTC - stop 68000.0 / limit 30000.0 (1 file): `H1_A.set`
- BTC - stop 66000.0 / limit 56000.0 (1 file): `H1_I.set`
- BTC - stop 60000.0 / limit 64000.0 (1 file): `H1_N.set`
- BTC D1 stop 320000.0 / limit 480000.0 (2 file): `BTCUSD_D1_A.set`
- BTC D1 stop 240000.0 / limit 560000.0 (2 file): `BTCUSD_D1_C.set`
- BTC D1 stop 400000.0 / limit 480000.0 (2 file): `BTCUSD_D1_B.set`
- BTC H1 stop 20000.0 / limit 20000.0 (4 file): `BitcoinScalpPro.set`
- BTC H1 stop 96000.0 / limit 90000.0 (5 file): `BitcoinReaper1.set`
- BTC H1 stop 92000.0 / limit 72000.0 (9 file): `BitcoinReaper8.set`
- BTC H1 stop 72000.0 / limit 78000.0 (8 file): `BitcoinReaper7.set`
- BTC H1 stop 94000.0 / limit 104000.0 (8 file): `BitcoinReaper5.set`
- BTC H1 stop 15000.0 / limit 70000.0 (8 file): `BitcoinReaper2.set`
- BTC H1 stop 10000.0 / limit 51000.0 (8 file): `BitcoinReaper3.set`
- BTC H1 stop 96000.0 / limit 78000.0 (4 file): `BitcoinReaper4.set`
- BTC H1 stop 54000.0 / limit 70000.0 (4 file): `BitcoinReaper6.set`
- BTC H1 stop 76000.0 / limit 38000.0 (9 file): `BitcoinReaper9.set`
- BTC H1 stop 60000.0 / limit 150000.0 (6 file): `BTC_1H_A.set`
- BTC H1 stop 84000.0 / limit 78000.0 (2 file): `BTCUSD_H1_A.set`
- BTC H12 stop 60000.0 / limit 150000.0 (2 file): `BTC_12H_A.set`
- BTC H12 stop 320000.0 / limit 320000.0 (2 file): `BTCUSD_H12_A.set`
- BTC H2 stop 60000.0 / limit 150000.0 (2 file): `BTC_2H_A.set`
- BTC H4 stop 60000.0 / limit 150000.0 (4 file): `BTC_4H_A.set`
- BTC H4 stop 88000.0 / limit 78000.0 (2 file): `BTCUSD_H4_A.set`
- BTC H4 stop 54000.0 / limit 70000.0 (4 file): `Kef_BTCReaper6_Mod.set`
- BTC H6 stop 60000.0 / limit 150000.0 (2 file): `BTC_6H_A.set`
- BTC M15 stop 60000.0 / limit 150000.0 (2 file): `BTC_15M_A.set`
- BTC M15 stop 84000.0 / limit 78000.0 (6 file): `BTCUSD_M15_A.set`
- BTC M30 stop 60000.0 / limit 150000.0 (4 file): `BTC_30M_A.set`
- BTC? - stop 140000.0 / limit 150000.0 (1 file): `BTCUSD-Set-A-ICM.set`
- BTC? - stop 96000.0 / limit 90000.0 (4 file): `d (2).set`
- BTC? - stop 84000.0 / limit 78000.0 (2 file): `15min_btc_scalp_a.set`
- DE40 - stop 30000.0 / limit 30000.0 (6 file): `C__Users_basju_Documents_Projects_strategy_GER40_VT_GER40_S1.set`
- DE40 M15 stop 5000.0 / limit 29000.0 (2 file): `DAX_M15_f.set`
- DE40? - stop 30000.0 / limit 16500.0 (1 file): `GER40 90% WR  1h - .set`
- DE40? M15 stop 19000.0 / limit 29000.0 (12 file): `d (9).set`
- DE40? M15 stop 5000.0 / limit 23000.0 (4 file): `e (8).set`
- DE40? M15 stop 25000.0 / limit 20000.0 (3 file): `DAX_M15_a.set`
- DE40? M15 stop 18000.0 / limit 19000.0 (3 file): `DAX_M15_c.set`
- DE40? M15 stop 10000.0 / limit 21000.0 (4 file): `b (9).set`
- DE40? M15 stop 5000.0 / limit 29000.0 (7 file): `f (7).set`
- EURUSD - stop 10000.0 / limit 30000.0 (1 file): `Range_Optimization_EURUSD.set`
- EURUSD - stop 35.0 / limit 30.0 (9 file): `EURUSD_l.set`
- EURUSD - stop 85.0 / limit 140.0 (3 file): `EURUSD_i.set`
- EURUSD - stop 30.0 / limit 25.0 (6 file): `EURUSD_f.set`
- EURUSD - stop 135.0 / limit 80.0 (3 file): `EURUSD_m.set`
- EURUSD H1 stop 17.0 / limit 50.0 (2 file): `eurusd_H1_SL17.set`
- EURUSD H1 stop 18.0 / limit 50.0 (2 file): `eurusd_H1_SL18.set`
- EURUSD H1 stop 22.0 / limit 50.0 (2 file): `eurusd_H1_SL22.set`
- EURUSD H1 stop 14.0 / limit 50.0 (2 file): `eurusd_H1_SL14.set`
- EURUSD? - stop 22.0 / limit 50.0 (2 file): `2025_advscalper_eurusd_h1-tomasw-grid.set`
- F40 - stop 2000.0 / limit 3000.0 (2 file): `RANGE_F40_Optimized.set`
- GBPUSD H1 stop 22.0 / limit 50.0 (2 file): `gbpusd_H1.set`
- JP225 H1 stop 40294.0 / limit 81774.0 (3 file): `UBS-JP225-H1-SPD-20260903-01.set`
- PETROLIO - stop 95.0 / limit 185.0 (1 file): `UBS_SpotCrude_Daily_M (3% DD).set`
- PETROLIO - stop 170.0 / limit 130.0 (1 file): `UBS_SpotCrude_Daily_A (4% DD).set`
- PETROLIO - stop 185.0 / limit 200.0 (1 file): `UBS_SpotCrude_Daily_G (5% DD).set`
- PETROLIO D1 stop 170.0 / limit 130.0 (4 file): `UBS_SpotCrude_Daily_A_P006.set`
- PETROLIO D1 stop 185.0 / limit 200.0 (4 file): `UBS_SpotCrude_Daily_G_P006.set`
- PETROLIO H1 stop 175.0 / limit 115.0 (4 file): `UBS-XTIUSD-H1-XTO06.set`
- PETROLIO H2 stop 250.0 / limit 263.0 (3 file): `UBS-XTIUSD-H2-XT207.set`
- PETROLIO H4 stop 240.0 / limit 245.0 (4 file): `UBS-XTIUSD-H4-XTW07.set`
- PETROLIO? - stop 105.0 / limit 175.0 (2 file): `CrudeOil_Optimization.set`
- PETROLIO? - stop 160.0 / limit 195.0 (1 file): `CrudeOil_Optimization (2).set`
- PETROLIO? H1 stop 175.0 / limit 115.0 (2 file): `UBS-XTIUSD-H1-XTO06.set`
- PETROLIO? H4 stop 240.0 / limit 245.0 (2 file): `UBS-XTIUSD-H4-XTW07.set`
- STOXX50 - stop 2000.0 / limit 3000.0 (2 file): `RANGE_STOXX50_Optimized.set`
- TSLA - stop 63000.0 / limit 85000.0 (3 file): `9637005_TSLA_SC_B.set`
- US30 - stop 61000.0 / limit 39000.0 (2 file): `h (6).set`
- US30 - stop 37000.0 / limit 5000.0 (2 file): `d (8).set`
- US30 - stop 91000.0 / limit 13000.0 (2 file): `f (7).set`
- US30 D1 stop 11000.0 / limit 19000.0 (3 file): `US30_1.set`
- US30 D1 stop 7500.0 / limit 13000.0 (4 file): `US30_4.set`
- US30 D1 stop 39000.0 / limit 29000.0 (3 file): `US30_2.set`
- US30 D1 stop 32500.0 / limit 14000.0 (6 file): `UBS-US30-D1-IU03_Short-1.set`
- US30 H1 stop 3500.0 / limit 16000.0 (3 file): `US30_1H_Scalp_C.set`
- US30 H1 stop 3500.0 / limit 14000.0 (2 file): `9637025_BK_US30_1H_Scalp_E.set`
- US30 M15 stop 13000.0 / limit 27000.0 (2 file): `US30_M15_c.set`
- US30 M15 stop 6000.0 / limit 23000.0 (2 file): `US30_M15_h.set`
- US30 M15 stop 13000.0 / limit 30000.0 (2 file): `US30_M15_f.set`
- US30 M15 stop 138975.0 / limit 13455.0 (6 file): `UBS-US30-M15-U3V12.set`
- US30 M15 stop 108545.0 / limit 19040.0 (4 file): `UBS-US30-M15-U3V08.set`
- US30 M15 stop 6000.0 / limit 19000.0 (2 file): `US30_15MIN_B .set`
- US30 M15 stop 5000.0 / limit 10000.0 (2 file): `US30_M15_E P006.set`
- US30? D1 stop 10000.0 / limit 18000.0 (5 file): `h (1).set`
- US30? D1 stop 11000.0 / limit 19000.0 (5 file): `c (5).set`
- US30? D1 stop 39000.0 / limit 29000.0 (5 file): `d (3).set`
- US30? D1 stop 7500.0 / limit 13000.0 (5 file): `j (2).set`
- US30? H1 stop 3500.0 / limit 16000.0 (2 file): `US30_1H_Scalp_C.set`
- US30? H1 stop 3500.0 / limit 14000.0 (2 file): `US30_1H_Scalp_E.set`
- US30? M1 stop 20000.0 / limit 10000.0 (1 file): `US30_ORB_M1.set`
- US30? M15 stop 6000.0 / limit 23000.0 (6 file): `US30_M15_h.set`
- US30? M15 stop 13000.0 / limit 27000.0 (7 file): `b (7).set`
- US30? M15 stop 13000.0 / limit 30000.0 (5 file): `f (5).set`
- US500 - stop 5000.0 / limit 5000.0 (1 file): `indices_optimization_set.set`
- US500 - stop 53000.0 / limit 87000.0 (5 file): `c (15).set`
- US500 - stop 101000.0 / limit 81000.0 (2 file): `f (8).set`
- US500 - stop 101000.0 / limit 79000.0 (2 file): `e (8).set`
- US500 - stop 2000.0 / limit 3000.0 (2 file): `RANGE_US500_Optimized.set`
- US500 - stop 11000.0 / limit 9000.0 (2 file): `d (9).set`
- US500 D1 stop 34000.0 / limit 30000.0 (2 file): `US500e.set`
- US500 D1 stop 5000.0 / limit 19000.0 (2 file): `US500f.set`
- US500 H1 stop 9200.0 / limit 20000.0 (2 file): `US500a.set`
- US500 M15 stop 6000.0 / limit 17000.0 (2 file): `US500_M15_d.set`
- US500 M15 stop 6000.0 / limit 20000.0 (2 file): `US500_M15_a.set`
- US500 M15 stop 6000.0 / limit 22000.0 (2 file): `US500b.set`
- US500 M15 stop 6000.0 / limit 24000.0 (2 file): `US500c.set`
- US500 M15 stop 6498.0 / limit 13597.0 (6 file): `UBS-US500-M15-U5W10.set`
- US500 M15 stop 39000.0 / limit 27000.0 (1 file): `US500BreakRetest.set`
- US500? D1 stop 5000.0 / limit 19000.0 (3 file): `US500_Daily_f.set`
- US500? D1 stop 34000.0 / limit 30000.0 (3 file): `US500_Daily_a.set`
- US500? M15 stop 6000.0 / limit 17000.0 (3 file): `US500_M15_d.set`
- US500? M15 stop 6000.0 / limit 20000.0 (3 file): `US500_M15_a.set`
- USDCAD D1 stop 120.0 / limit 240.0 (2 file): `DaytradePro_USDCAD.set`
- USDJPY - stop 10000.0 / limit 40.0 (2 file): `RANGE_USDJPY.set`
- USDJPY - stop 17.0 / limit 100.0 (1 file): `usdjpy_H4_SL17.set`
- USDJPY - stop 30.0 / limit 50.0 (1 file): `usdjpy_H1_SL30.set`
- USDJPY - stop 10000.0 / limit 30000.0 (1 file): `RANGE_USDJPY.set`
- USDJPY H1 stop 22.0 / limit 50.0 (2 file): `usdjpy_H1_SL22.set`
- USDJPY H1 stop 30.0 / limit 50.0 (1 file): `usdjpy_H1_SL30.set`
- USDJPY H1 stop 8500.0 / limit 750.0 (2 file): `usdjpy17.set`
- USDJPY H4 stop 14.0 / limit 100.0 (2 file): `usdjpy_H4_SL14.set`
- USDJPY H4 stop 17.0 / limit 100.0 (1 file): `usdjpy_H4_SL17.set`
- USDJPY H4 stop 800.0 / limit 4900.0 (4 file): `R3_148.set`
- USTEC - stop 31000.0 / limit 99000.0 (4 file): `NAS_VOL_M15_A.set`
- USTEC - stop 17000.0 / limit 85000.0 (3 file): `NAS_VOL_M15_B.set`
- USTEC - stop 17000.0 / limit 99000.0 (4 file): `NAS_VOL_M15_C.set`
- USTEC - stop 37000.0 / limit 5000.0 (2 file): `d (7).set`
- USTEC - stop 37000.0 / limit 11000.0 (2 file): `c (8).set`
- USTEC - stop 99000.0 / limit 11000.0 (2 file): `b (7).set`
- USTEC - stop 61000.0 / limit 11000.0 (4 file): `e (9).set`
- USTEC - stop 29000.0 / limit 9000.0 (2 file): `ustec h1-basa-1-7701-minlot.set`
- USTEC - stop 6000.0 / limit 15000.0 (2 file): `ustec h1-basa-10-7703-minlot.set`
- USTEC - stop 400.0 / limit 800.0 (2 file): `RANGE_USTEC_Optimized.set`
- USTEC - stop 29000.0 / limit 19500.0 (2 file): `ustec h1-basa-2-7702-minlot.set`
- USTEC - stop 91000.0 / limit 13000.0 (2 file): `f (9).set`
- USTEC H1 stop 26000.0 / limit 43000.0 (6 file): `nas100_H1_G.set`
- USTEC H1 stop 24000.0 / limit 47000.0 (2 file): `nas100_H1_C.set`
- USTEC H1 stop 43000.0 / limit 42000.0 (6 file): `nas100_H1_A.set`
- USTEC H1 stop 46000.0 / limit 44000.0 (2 file): `nas100_H1_E.set`
- USTEC H1 stop 15000.0 / limit 20000.0 (2 file): `US100_3.set`
- USTEC H1 stop 22000.0 / limit 19000.0 (3 file): `US100_4.set`
- USTEC M15 stop 6000.0 / limit 25000.0 (2 file): `USTEC_M15_g.set`
- USTEC? - stop 22000.0 / limit 35000.0 (5 file): `f.set`
- USTEC? - stop 22000.0 / limit 42000.0 (5 file): `d.set`
- USTEC? - stop 26000.0 / limit 43000.0 (6 file): `g.set`
- USTEC? - stop 43000.0 / limit 42000.0 (7 file): `a.set`
- USTEC? - stop 24000.0 / limit 47000.0 (7 file): `c.set`
- USTEC? - stop 46000.0 / limit 44000.0 (7 file): `e.set`
- USTEC? - stop 23000.0 / limit 18000.0 (4 file): `nas100_H1_L.set`
- USTEC? - stop 6000.0 / limit 13500.0 (2 file): `NAS100_H1_q_ok.set`
- USTEC? M15 stop 6000.0 / limit 25000.0 (18 file): `a (6).set`
- USTEC? M15 stop 39000.0 / limit 27000.0 (5 file): `a (8).set`
- USTEC? M15 stop 5000.0 / limit 25000.0 (5 file): `e (6).set`
- XAGUSD D1 stop 3450.0 / limit 4600.0 (1 file): `XAUGUSD D1 G467 STORYG KillPending-Open Friday 22u50 .set`
- XAGUSD D1 stop 2350.0 / limit 3760.0 (1 file): `XAUGUSD D1 D464 STORYG KillPending-Open Friday 22u50 .set`
- XAGUSD D1 stop 4250.0 / limit 4250.0 (1 file): `XAUGUSD D1 H468 STORYG KillPending-Open Friday 22u50 .set`
- XAGUSD D1 stop 4900.0 / limit 4400.0 (1 file): `XAUGUSD D1 C463 STORYG KillPending-Open Friday 22u50 .set`
- XAGUSD D1 stop 2450.0 / limit 3400.0 (2 file): `XAG (2).set`
- XAGUSD D1 stop 350.0 / limit 1950.0 (2 file): `4d1xag.set`
- XAGUSD H1 stop 75.0 / limit 150.0 (2 file): `4h1xag.set`
- XAGUSD H4 stop 450.0 / limit 1350.0 (2 file): `10h4xag.set`
- XAGUSD H4 stop 200.0 / limit 1700.0 (2 file): `4h4xag.set`
- XAGUSD H4 stop 500.0 / limit 1600.0 (2 file): `8h4xag.set`
- XAGUSD H4 stop 500.0 / limit 1350.0 (2 file): `5h4xag.set`
