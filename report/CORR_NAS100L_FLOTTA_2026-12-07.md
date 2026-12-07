# Correlazione di nas100_H1_L (USTEC H1) con la flotta (07/12/2026)

Script `backtest_runner/simulatore/corr_nas100l_flotta.py`, dati `CORR_NAS100L_FLOTTA_2026-12-07.csv`. Profitti a chiusura (controllo V0 e varianti V1-V6 di R31, 0,1 lotti), finestre W = 1 minuto 26/09/2024-13/11/2026 e T = tick 2025-26; correlazione sui periodi in cui entrambe le serie sono attive. Soglia |rho| <= 0,5.

## Mensile, finestra W
| flotta | n | V0 | V2 | V4 | V6 | min..max (V0-V6) |
|---|---|---|---|---|---|---|
| Zoe_Ven | 26 | 0.47 | 0.32 | 0.26 | 0.37 | 0.26..0.47 |
| GBPUSD_H | 26 | -0.22 | -0.06 | -0.17 | -0.19 | -0.24..-0.06 |
| Ichimoku | 26 | 0.20 | 0.21 | 0.24 | 0.19 | 0.18..0.24 |
| GoldenArtu | 22 | -0.23 | -0.17 | -0.14 | -0.27 | -0.36..-0.14 |
| GoldJack | 22 | 0.38 | 0.32 | 0.25 | 0.48 | 0.25..0.48 |
| Dow_g | 22 | -0.04 | 0.07 | 0.09 | -0.13 | -0.13..0.09 |
| DTP_EURUSD_V2 | 22 | 0.21 | 0.15 | 0.15 | 0.14 | 0.14..0.22 |
| DTP_USDJPY_V3 | 22 | -0.10 | -0.18 | -0.13 | -0.12 | -0.18..0.01 |
| GoldenEmily | 26 | -0.10 | -0.16 | -0.22 | -0.06 | -0.22..-0.03 |
| GoldenNiky | 26 | 0.10 | 0.08 | 0.03 | 0.05 | 0.03..0.10 |
| GoldenLory | 26 | -0.14 | -0.07 | -0.16 | -0.26 | -0.26..-0.06 |
| GoldenMax | 26 | -0.26 | -0.11 | -0.22 | -0.27 | -0.36..-0.04 |
| GoldenCla | 26 | -0.18 | 0.05 | -0.12 | -0.18 | -0.18..0.05 |
| GoldenTommy | 26 | -0.10 | -0.10 | -0.21 | -0.09 | -0.21..-0.08 |
| YenZoe | 26 | 0.14 | 0.03 | 0.16 | 0.29 | 0.03..0.29 |
| DowCla | 26 | 0.35 | 0.46 | 0.46 | 0.38 | 0.35..0.46 |
Massimo |rho| (tutte le varianti): **0.48**

## Mensile, finestra T
| flotta | n | V0 | V2 | V4 | V6 | min..max (V0-V6) |
|---|---|---|---|---|---|---|
| Zoe_Ven | 22 | 0.57 | 0.42 | 0.34 | 0.42 | 0.34..0.57 |
| GBPUSD_H | 22 | -0.12 | -0.01 | -0.08 | -0.08 | -0.14..-0.01 |
| Ichimoku | 22 | 0.27 | 0.38 | 0.40 | 0.32 | 0.27..0.40 |
| GoldenArtu | 22 | -0.14 | -0.12 | -0.05 | -0.17 | -0.31..-0.05 |
| GoldJack | 22 | 0.41 | 0.36 | 0.30 | 0.48 | 0.30..0.48 |
| Dow_g | 22 | -0.05 | 0.07 | 0.14 | -0.11 | -0.11..0.14 |
| DTP_EURUSD_V2 | 22 | 0.16 | 0.08 | 0.14 | 0.13 | 0.08..0.21 |
| DTP_USDJPY_V3 | 22 | -0.08 | -0.16 | -0.13 | -0.10 | -0.16..0.05 |
| GoldenEmily | 22 | -0.10 | -0.21 | -0.18 | -0.01 | -0.21..0.02 |
| GoldenNiky | 22 | 0.05 | 0.06 | 0.09 | 0.05 | 0.04..0.12 |
| GoldenLory | 22 | -0.14 | -0.04 | -0.11 | -0.18 | -0.22..-0.04 |
| GoldenMax | 22 | -0.38 | -0.30 | -0.34 | -0.37 | -0.39..-0.22 |
| GoldenCla | 22 | -0.29 | -0.14 | -0.28 | -0.28 | -0.29..-0.13 |
| GoldenTommy | 22 | -0.02 | -0.07 | -0.13 | 0.00 | -0.13..0.00 |
| YenZoe | 22 | 0.26 | 0.09 | 0.22 | 0.34 | 0.09..0.34 |
| DowCla | 22 | 0.44 | 0.53 | 0.64 | 0.48 | 0.44..0.64 |
Massimo |rho| (tutte le varianti): **0.64**

## Settimanale, finestra W
| flotta | n | V0 | V2 | V4 | V6 | min..max (V0-V6) |
|---|---|---|---|---|---|---|
| Zoe_Ven | 110 | -0.06 | -0.10 | -0.12 | -0.11 | -0.13..0.01 |
| GBPUSD_H | 110 | -0.09 | -0.08 | -0.06 | -0.06 | -0.13..-0.06 |
| Ichimoku | 110 | 0.01 | -0.03 | -0.03 | 0.03 | -0.03..0.04 |
| GoldenArtu | 96 | -0.22 | -0.15 | -0.21 | -0.14 | -0.22..-0.14 |
| GoldJack | 96 | 0.04 | 0.00 | 0.03 | 0.05 | 0.00..0.05 |
| Dow_g | 96 | -0.07 | 0.01 | 0.02 | -0.15 | -0.15..0.02 |
| DTP_EURUSD_V2 | 96 | 0.04 | -0.01 | 0.01 | -0.01 | -0.01..0.04 |
| DTP_USDJPY_V3 | 96 | 0.03 | 0.04 | 0.08 | 0.07 | 0.03..0.08 |
| GoldenEmily | 110 | 0.02 | -0.03 | 0.02 | 0.02 | -0.03..0.04 |
| GoldenNiky | 110 | 0.09 | 0.04 | 0.07 | 0.10 | 0.04..0.15 |
| GoldenLory | 110 | -0.02 | -0.07 | 0.02 | -0.08 | -0.09..0.02 |
| GoldenMax | 110 | 0.08 | 0.06 | 0.12 | 0.10 | -0.02..0.12 |
| GoldenCla | 110 | -0.05 | -0.03 | -0.10 | -0.11 | -0.11..-0.03 |
| GoldenTommy | 110 | -0.03 | -0.13 | -0.08 | -0.01 | -0.13..0.02 |
| YenZoe | 110 | 0.12 | 0.14 | 0.15 | 0.15 | 0.07..0.18 |
| DowCla | 110 | 0.15 | 0.12 | 0.18 | 0.16 | 0.12..0.20 |
Massimo |rho| (tutte le varianti): **0.22**

## Settimanale, finestra T
| flotta | n | V0 | V2 | V4 | V6 | min..max (V0-V6) |
|---|---|---|---|---|---|---|
| Zoe_Ven | 96 | 0.00 | -0.07 | -0.06 | -0.05 | -0.09..0.04 |
| GBPUSD_H | 96 | -0.09 | -0.06 | -0.04 | -0.05 | -0.15..-0.04 |
| Ichimoku | 96 | 0.06 | 0.01 | 0.03 | 0.09 | 0.01..0.09 |
| GoldenArtu | 96 | -0.21 | -0.14 | -0.20 | -0.13 | -0.21..-0.13 |
| GoldJack | 96 | 0.04 | 0.01 | 0.04 | 0.04 | 0.01..0.04 |
| Dow_g | 96 | -0.07 | 0.01 | 0.03 | -0.15 | -0.15..0.03 |
| DTP_EURUSD_V2 | 96 | 0.04 | 0.00 | 0.01 | 0.00 | -0.01..0.04 |
| DTP_USDJPY_V3 | 96 | 0.06 | 0.09 | 0.11 | 0.11 | 0.06..0.11 |
| GoldenEmily | 96 | -0.01 | -0.06 | -0.02 | -0.03 | -0.06..-0.00 |
| GoldenNiky | 96 | 0.08 | 0.02 | 0.07 | 0.10 | 0.02..0.13 |
| GoldenLory | 96 | -0.01 | -0.07 | 0.04 | -0.07 | -0.08..0.04 |
| GoldenMax | 96 | 0.03 | 0.00 | 0.07 | 0.06 | -0.06..0.07 |
| GoldenCla | 96 | -0.04 | -0.05 | -0.12 | -0.13 | -0.13..-0.04 |
| GoldenTommy | 96 | -0.00 | -0.11 | -0.06 | 0.01 | -0.11..0.04 |
| YenZoe | 96 | 0.14 | 0.18 | 0.15 | 0.17 | 0.12..0.21 |
| DowCla | 96 | 0.20 | 0.14 | 0.26 | 0.19 | 0.14..0.26 |
Massimo |rho| (tutte le varianti): **0.26**

## Fra le varianti nas100 (mensile, W, n=27)
minimo 0.69, mediana 0.83
## Lettura (07/12/2026)
- **Settimanale: tutto sotto soglia** (massimo |rho| 0,22 sulla finestra W, 0,26 sulla T; la piu alta con DowCla, 0,12-0,26, poi YenZoe 0,07-0,21). 110 settimane.
- **Mensile (22-26 mesi, intervalli larghi): quasi tutto sotto 0,5, con due eccezioni di cui tenere conto.** GoldenZoe 0,26-0,47 (V0 0,47) e GoldJack 0,25-0,48 sulla finestra W; **DowCla 0,35-0,46 su W e 0,44-0,64 su T (V2 0,53, V4 0,64): sopra soglia in alcune varianti.** Spiegazione plausibile, non provata: due strategie su indici USA che nel 2025 sono saliti insieme; con 22 mesi l'intervallo al 95% e' da circa 0 a 0,8.
- Con le gambe oro correlazione bassa o negativa (GoldenMax -0,04..-0,36, Cla/Lory/Emily negative), con YenZoe 0,03-0,29, con Daytrade EURUSD 0,14-0,22.
- Le 7 varianti fra loro: mensile 0,69-0,98, mediana 0,83 = un solo edge.
- Limiti: finestra di 22-26 mesi con indici in rialzo, profitti a chiusura (flottante insieme non misurato), serie DowCla/YenZoe/Golden dal tester a 1 minuto sul 2020-26 (solo il tratto 2024-26 entra qui), set di Wim, soglia 0,5 non rispettata da DowCla in 2 varianti su 7 al mensile.
- Conseguenza: nas100_H1_L e abbastanza scorrelato dalla flotta sul settimanale; sul mensile il vero rischio di sovrapposizione e con il Dow (stesso mercato USA). In challenge non sommare Dow e nas100 senza simulare il giorno peggiore insieme.
