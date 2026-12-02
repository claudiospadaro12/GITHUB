# Correlazione varianti Daytrade Pro R11 con la flotta (02/12/2026)
Script `backtest_runner/simulatore/corr_dtp_flotta.py`. Profitti a chiusura 2025-01..2026-10 (22 mesi, ~95 settimane). Soglia |rho| <= 0,5.

Operazioni per serie: DTP_EURUSD_V1 123, DTP_EURUSD_V2 141, DTP_EURUSD_V3 183, DTP_EURUSD_V4 134, DTP_EURUSD_V5 113, DTP_EURUSD_V6 149, DTP_USDJPY_V1 84, DTP_USDJPY_V2 92, DTP_USDJPY_V3 80, DTP_USDJPY_V4 77, DTP_USDJPY_V5 64, Artu 27, GoldJack 28, Dow_a 92, Dow_b 70, Dow_g 110, GBPUSD_H 31, Zoe_Ven 48

## mensile (22 periodi)
- Fra varianti EURUSD: media 0.67, min 0.36, max 0.96; fra USDJPY: media 0.64, min 0.35, max 0.93; EURUSD-USDJPY: media 0.25.
- Varianti vs flotta (min..max sulle varianti):
| flotta | EURUSD V1-V6 | USDJPY V1-V5 |
|---|---|---|
| Artu | 0.01..0.28 | 0.16..0.29 |
| GoldJack | -0.08..-0.01 | -0.66..-0.01 |
| Dow_a | -0.20..0.10 | -0.23..0.38 |
| Dow_b | 0.02..0.12 | -0.35..0.01 |
| Dow_g | 0.21..0.28 | -0.38..0.39 |
| GBPUSD_H | -0.14..0.16 | 0.08..0.40 |
| Zoe_Ven | -0.02..0.38 | -0.01..0.21 |
- Massimo |rho| varianti-flotta: **0.66**

## settimanale (95 periodi)
- Fra varianti EURUSD: media 0.74, min 0.57, max 0.97; fra USDJPY: media 0.79, min 0.66, max 0.93; EURUSD-USDJPY: media 0.08.
- Varianti vs flotta (min..max sulle varianti):
| flotta | EURUSD V1-V6 | USDJPY V1-V5 |
|---|---|---|
| Artu | -0.05..0.12 | -0.00..0.03 |
| GoldJack | -0.11..-0.02 | -0.01..0.01 |
| Dow_a | -0.06..0.06 | 0.02..0.11 |
| Dow_b | 0.02..0.10 | -0.00..0.05 |
| Dow_g | 0.00..0.09 | -0.06..-0.01 |
| GBPUSD_H | -0.14..-0.01 | -0.01..0.15 |
| Zoe_Ven | -0.06..0.02 | 0.09..0.23 |
- Massimo |rho| varianti-flotta: **0.23**

## Lettura
- **Fra varianti:** correlazione alta (EURUSD media 0,67 mensile / 0,74 settimanale; USDJPY 0,64 / 0,79): sono lo stesso vantaggio in versioni diverse, NON strategie indipendenti. Metterne 6 insieme non diversifica; cambia la firma dei trade (utile per la regola 'strategia unica' delle prop), non il rischio.
- **EURUSD vs USDJPY:** 0,25 mensile / 0,08 settimanale: due famiglie quasi indipendenti.
- **Con la flotta:** settimanale al massimo 0,23; mensile al massimo 0,39 con un solo valore fuori soglia (USDJPY vs GoldJack fino a -0,66, NEGATIVO: non e' un rischio comune, e con 22 punti mensili l'errore e' di circa 0,2). Nessuna correlazione positiva sopra 0,5.
- Limiti: 22 mesi, serie Zoe e GBPUSD_H dal simulatore Factory (R), le altre dal tester a tick (EUR a 0,1 lotti); flottante e giorni di stress non misurati; stop virtuali (vedi R11).
