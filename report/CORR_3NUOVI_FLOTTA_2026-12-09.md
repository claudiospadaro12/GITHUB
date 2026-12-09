# Correlazione di StefyGold, ClauOro e NasLory con la flotta (09/12/2026)

Misura descrittiva (nessun cancello nuovo). Profitti **realizzati a chiusura**, aggregati per mese e per settimana, set MEDIO (gambe UBS) e R realizzato (Zoe, Artu, ClauBigben, GoldichiClau); correlazione di Pearson con intervallo di Fisher al 95%. Script `backtest_runner/simulatore/corr_3nuovi.py`, dati `CORR_3NUOVI_FLOTTA_DATI_2026-12-09.csv`.
Finestre: StefyGold e ClauOro 2020-01..2026-07 (79 mesi); NasLory 2024-10..2026-07 (22 mesi, intervalli molto larghi: ±0,4).

| Coppia | mensile | settimanale |
|---|---|---|
| StefyGold - GoldenEmily | 0,48 | 0,46 |
| ClauOro - GoldenEmily | 0,46 | 0,42 |
| StefyGold - ClauOro | 0,26 | 0,25 |
| ClauOro - DowCla | 0,24 | 0,06 |
| ClauOro - Artu | 0,07 | 0,23 |
| StefyGold - GoldichiClau | 0,17 | 0,02 |
| StefyGold / ClauOro - Zoe, ClauBigben, YenZoe, DowCla (Stefy) | -0,06..0,09 | -0,10..0,05 |
| NasLory - DowCla | 0,33 | 0,14 |
| NasLory - Zoe | 0,36 | -0,09 |
| NasLory - GoldichiClau | 0,28 | 0,07 |
| NasLory - StefyGold | -0,50 | -0,05 |
| NasLory - ClauOro | -0,18 | -0,34 |
| NasLory - GoldenEmily | -0,20 | 0,02 |
| NasLory - YenZoe / Artu / ClauBigben | 0,09 / -0,01 / -0,17 | 0,09 / 0,00 / -0,12 |

Lettura:
- StefyGold e ClauOro sono oro come GoldenEmily: correlazione 0,42-0,48 con quella gamba (sotto 0,5, ma non scorrelate); con le altre gambe e con Zoe/Artu/Goldichi quasi zero. Fra loro 0,25.
- NasLory: tutti i valori poggiano su 22 mesi (IC circa ±0,4): i -0,50 e +0,36 non sono distinguibili dal caso; il settimanale (96 settimane) e piu affidabile e resta sotto 0,35 in valore assoluto. In una misura precedente (R31, varianti) NasLory-DowCla mensile arrivava a 0,64: indici USA in rialzo nel 2025.
- Limiti: profitti a chiusura, non flottante; oro in rialzo; set di terzi; nessun consiglio su taglie.
