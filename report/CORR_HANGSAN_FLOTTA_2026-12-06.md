# Correlazione di hangsan_JPYc (USDJPY D1) con la flotta (06/12/2026)

Script `backtest_runner/simulatore/corr_hangsan_flotta.py`; dati `report/CORR_HANGSAN_FLOTTA_2026-12-06.csv`. Profitti a chiusura per mese e per settimana; periodi NaN dove una delle due serie non e attiva. Soglia |rho| <= 0,5. Intervallo al 95% con Fisher (i periodi non sono tutti indipendenti: e un'indicazione).

## Mensile
### Finestra H 2005-12
| flotta | n | V0 | V1 | V3 | V6 |
|---|---|---|---|---|---|
| Zoe_Ven | 96 | 0.01 | 0.00 | 0.07 | 0.03 |
| GBPUSD_H | 96 | -0.01 | 0.09 | 0.08 | -0.04 |
| Ichimoku | 96 | 0.06 | 0.03 | 0.08 | 0.07 |
Massimo |rho| (V0, V1, V3, V6): **0.09**

### Finestra L 2013-26
| flotta | n | V0 | V1 | V3 | V6 |
|---|---|---|---|---|---|
| Zoe_Ven | 166 | -0.02 | 0.00 | -0.00 | -0.02 |
| GBPUSD_H | 166 | 0.01 | 0.04 | 0.03 | -0.00 |
| Ichimoku | 166 | -0.11 | -0.11 | -0.12 | -0.12 |
| GoldenEmily | 118 | -0.11 | -0.19 | -0.20 | -0.08 |
| GoldenNiky | 118 | -0.02 | 0.03 | -0.09 | -0.01 |
| GoldenLory | 118 | -0.06 | -0.08 | -0.17 | -0.06 |
| GoldenMax | 118 | -0.04 | -0.02 | -0.14 | -0.09 |
| GoldenCla | 118 | -0.02 | 0.01 | -0.07 | -0.02 |
| GoldenTommy | 118 | -0.12 | -0.10 | -0.16 | -0.15 |
Massimo |rho| (V0, V1, V3, V6): **0.20**

### Finestra T 2025-26
| flotta | n | V0 | V1 | V3 | V6 |
|---|---|---|---|---|---|
| Zoe_Ven | 22 | 0.00 | -0.11 | 0.06 | 0.07 |
| GBPUSD_H | 22 | -0.11 | 0.10 | 0.10 | -0.08 |
| Ichimoku | 22 | -0.37 | -0.21 | -0.23 | -0.34 |
| GoldenArtu | 22 | 0.08 | 0.20 | 0.30 | 0.10 |
| GoldJack | 22 | -0.07 | -0.10 | -0.06 | -0.12 |
| Dow_a | 22 | 0.06 | -0.09 | 0.08 | -0.10 |
| Dow_b | 22 | 0.01 | -0.07 | 0.02 | -0.27 |
| Dow_g | 22 | 0.02 | -0.10 | 0.09 | 0.00 |
| DTP_EURUSD_V2 | 22 | -0.11 | -0.18 | 0.24 | 0.09 |
| DTP_USDJPY_V3 | 22 | 0.20 | -0.03 | 0.21 | 0.29 |
| GoldenEmily | 22 | -0.38 | -0.59 | -0.42 | -0.13 |
| GoldenNiky | 22 | -0.53 | -0.47 | -0.49 | -0.44 |
| GoldenLory | 22 | -0.45 | -0.48 | -0.37 | -0.20 |
| GoldenMax | 22 | -0.26 | -0.30 | -0.37 | -0.15 |
| GoldenCla | 22 | -0.17 | -0.32 | -0.06 | -0.12 |
| GoldenTommy | 22 | -0.29 | -0.36 | -0.29 | -0.07 |
Massimo |rho| (V0, V1, V3, V6): **0.59**

## Settimanale
### Finestra H 2005-12
| flotta | n | V0 | V1 | V3 | V6 |
|---|---|---|---|---|---|
| Zoe_Ven | 419 | 0.01 | 0.02 | 0.04 | 0.02 |
| GBPUSD_H | 419 | 0.02 | 0.05 | 0.05 | 0.01 |
| Ichimoku | 419 | -0.06 | -0.04 | -0.05 | -0.04 |
Massimo |rho| (V0, V1, V3, V6): **0.06**

### Finestra L 2013-26
| flotta | n | V0 | V1 | V3 | V6 |
|---|---|---|---|---|---|
| Zoe_Ven | 722 | 0.02 | 0.05 | 0.04 | -0.00 |
| GBPUSD_H | 722 | 0.01 | 0.03 | 0.00 | -0.02 |
| Ichimoku | 722 | -0.04 | -0.01 | 0.01 | -0.00 |
| GoldenEmily | 514 | -0.02 | -0.03 | -0.02 | -0.00 |
| GoldenNiky | 514 | -0.01 | 0.02 | -0.03 | -0.01 |
| GoldenLory | 514 | -0.02 | 0.01 | -0.01 | 0.01 |
| GoldenMax | 514 | -0.01 | -0.00 | -0.06 | -0.04 |
| GoldenCla | 514 | -0.01 | 0.01 | -0.03 | -0.01 |
| GoldenTommy | 514 | 0.07 | 0.06 | 0.03 | 0.03 |
Massimo |rho| (V0, V1, V3, V6): **0.07**

### Finestra T 2025-26
| flotta | n | V0 | V1 | V3 | V6 |
|---|---|---|---|---|---|
| Zoe_Ven | 96 | -0.00 | -0.02 | -0.03 | -0.09 |
| GBPUSD_H | 96 | -0.01 | 0.10 | 0.10 | -0.09 |
| Ichimoku | 96 | -0.10 | -0.07 | -0.08 | -0.06 |
| GoldenArtu | 96 | -0.02 | -0.01 | -0.00 | -0.05 |
| GoldJack | 96 | -0.08 | -0.08 | -0.08 | -0.09 |
| Dow_a | 96 | 0.09 | 0.08 | 0.11 | 0.11 |
| Dow_b | 96 | -0.20 | -0.20 | -0.20 | -0.23 |
| Dow_g | 96 | 0.06 | 0.06 | 0.05 | 0.04 |
| DTP_EURUSD_V2 | 96 | -0.12 | -0.10 | 0.16 | 0.18 |
| DTP_USDJPY_V3 | 96 | 0.27 | 0.29 | 0.29 | 0.24 |
| GoldenEmily | 96 | -0.01 | -0.14 | 0.01 | -0.04 |
| GoldenNiky | 96 | 0.02 | 0.06 | -0.05 | -0.10 |
| GoldenLory | 96 | -0.15 | -0.04 | -0.14 | -0.17 |
| GoldenMax | 96 | -0.05 | -0.09 | -0.12 | -0.11 |
| GoldenCla | 96 | -0.21 | -0.34 | -0.17 | -0.13 |
| GoldenTommy | 96 | -0.20 | -0.21 | -0.20 | -0.24 |
Massimo |rho| (V0, V1, V3, V6): **0.34**

## Fra le varianti hangsan (2005-2026, 1 minuto)
mensile (n=262): V0-V1 0.87; V0-V3 0.85; V0-V6 0.87; V1-V3 0.80; V1-V6 0.80; V3-V6 0.87
settimanale (n=1140): V0-V1 0.88; V0-V3 0.85; V0-V6 0.85; V1-V3 0.81; V1-V6 0.79; V3-V6 0.85

## Lettura
- **Nessuna correlazione positiva oltre 0,5 in nessuna finestra, per V0, V1, V3, V6:** massimo positivo 0,30 mensile (V3 con GoldenArtu, 22 mesi) e 0,29 settimanale (con Daytrade USDJPY V3, la stessa coppia).
- **2005-2012 e 2013-2026 (166 mesi, 722 settimane):** rho tra -0,20 e +0,07 con GoldenZoe, ClauBigben (GBPUSD_H), GoldichiClau (Ichimoku) e i 6 Golden (dove attivi: 2013-15 e 2020-26): scorrelato, nessun segno stabile.
- **2025-26 a tick:** le correlazioni con le gambe oro sono NEGATIVE (mensile fino a -0,59 con GoldenEmily, -0,53 con GoldenNiky; settimanale fino a -0,34 con GoldenCla), ma con 22 mesi l'intervallo e' largo (es. -0,81..-0,22) e nel lungo periodo il legame sparisce: regime di oro in rialzo / dollaro-yen, non una proprieta' stabile. Direzione diversificante, ma non un vantaggio da contare.
- **Le varianti V0, V1, V3, V6 fra loro: 0,79-0,88** (un solo edge in quattro set). Per la regola prop di strategia unica non sono 4 strategie.
- Limiti: profitti a chiusura (il flottante non e' misurato); serie di fonti diverse (tester in USD/EUR, simulatore in R: la correlazione non dipende dalla scala); Golden6 solo MEDIO weekend e solo 2013-15 e 2020-26; 2025-26 ha poche osservazioni. Nessun consiglio su taglie.
