# Correlazione dei 3 Dow di Sander (R60) con DowCla (R29) e NasLory (R33) — 14/12/2026

**Cosa:** profitti realizzati al giorno di chiusura, dai report veri del tester. Scalp_A / Scalp_D / Daily_H = R60 (W1 + W2 a 1 minuto 2020-26 su `US30F_T`; tick 2025-26 su `U30USD_T`), DowCla = R29 MEDIO_F60 (1 minuto 2020-26 e tick 2025-26), NasLory = R33 MEDIO (1 minuto 2024-26 e tick 2025-26). Script `backtest_runner/simulatore/corr_dow_sander.py`, dati `CORR_DOW_SANDER_DATI_2026-12-14.csv`. Nessun criterio di promozione: e una misura (la soglia di lavoro e |rho| <= 0,5).

## Risultato (rho; IC 95% fra parentesi solo per i casi piu larghi)
| Set | vs DowCla 1 min 2020-26 (mens. / sett.) | vs DowCla tick 2025-26 (mens. / sett.) | vs NasLory 1 min 2024-26 (mens. / sett.) | vs NasLory tick 2025-26 (mens. / sett.) |
|---|---|---|---|---|
| Scalp_A | 0,05 / 0,04 | 0,20 / 0,05 | -0,09 / 0,12 | 0,09 / 0,15 |
| Scalp_D | 0,15 / 0,01 | 0,21 / 0,13 | -0,13 / -0,01 | 0,00 / 0,03 |
| Daily_H | 0,04 / 0,03 | -0,05 / 0,02 | -0,04 / 0,15 | -0,23 / 0,08 |

- **Tutti i valori sono sotto 0,25: scorrelati sia da DowCla sia da NasLory.** Sul 1 minuto 2020-26 (83 mesi, 359 settimane) l'IC mensile e circa +-0,2: rho 0,04-0,15. Sui tick (23 mesi) gli IC arrivano a +-0,4: nessun valore e significativo.
- **Fra i 3 Dow di Sander (2020-26): Scalp_A-Scalp_D 0,60 mensile / 0,50 settimanale** (quasi lo stesso edge: non tenerli insieme a pieno rischio); Daily_H con Scalp_A 0,39 / 0,34 e con Scalp_D 0,36 / 0,30.
- Riferimento: DowCla-NasLory 0,32 mensile / 0,13 settimanale (26 mesi).

## Lettura e limiti
- **Previsione sbagliata:** avevo scritto "stesso mercato di DowCla, probabile correlazione alta": non e cosi. I set di Sander operano H1 con altra logica e altre ore: i profitti realizzati non si muovono insieme.
- Sono profitti **realizzati**: il flottante e il giorno peggiore insieme non sono misurati (stesso mercato = i drawdown possono coincidere anche con profitti non correlati). Per quello serve la serie equity al minuto, come per DowCla+NasLory (`WORSTDAY_NASLORY_DOWCLA`).
- Lotti non scalati (0,1 e lotti dei set): la correlazione non dipende dalla scala. Set di terzi, in campione per W1 (periodo di costruzione ignoto).
- Nessun consiglio su taglie. R61 (varianti nostre) e in corso sul PC.
