# Challenge 80.000, accoppiate di EA: quanto tempo ci mettono (02/12/2026)
Criteri e previsioni scritti prima: `CHALLENGE_COPPIE_CRITERI_2026-12-02.md`. Script `backtest_runner/simulatore/challenge_coppie.py`. 7 EA, 21 coppie, 76 partenze settimanali 2025-01-01..2026-06-16 (Fase 1 +10% poi Fase 2 +5%, giornaliero 5%, totale 10% statico). Taglia scelta per coppia con la regola scritta prima (0 fallite, peggior giorno <= 3,5%, tempo minimo).

**Lettura corretta dei tempi:** le partenze tardive non finiscono prima della fine dei dati (13/11/2026), quindi la mediana su TUTTE le partenze completate e' troppo ottimista. La colonna affidabile e' "partenze Gen-Giu 2025" (26 partenze con almeno 16 mesi davanti).

| Coppia | Taglie (A, B) | Partenze 2025-H1 completate | Mediana giorni (mesi) | 75% giorni | Completate su tutte | Peggior giorno | DD dal picco |
|---|---|---|---|---|---|---|---|
| Zoe + DTP_EURUSD | 1.3, 4 | 26/26 | 249 (8.2) | 267 | 41/76 | 1.20% | 3.6% |
| Zoe + GoldJack | 1.3, 13.0 | 26/26 | 250 (8.2) | 279 | 35/76 | 1.81% | 6.6% |
| Zoe + Artu | 1.3, 0.9 | 26/26 | 301 (9.9) | 310 | 35/76 | 1.30% | 6.2% |
| Zoe + GBPUSD_H | 1.3, 0.9 | 25/26 | 309 (10.2) | 336 | 35/76 | 1.85% | 7.1% |
| Zoe + Dow_g | 1.3, 15.5 | 26/26 | 319 (10.5) | 411 | 35/76 | 2.38% | 4.4% |
| Zoe + DTP_USDJPY | 1.3, 4 | 25/26 | 330 (10.9) | 371 | 34/76 | 2.34% | 4.2% |
| GoldJack + DTP_EURUSD | 13.0, 4 | 20/26 | 386 (12.7) | 506 | 20/76 | 1.81% | 5.0% |
| Artu + DTP_EURUSD | 0.9, 4 | 26/26 | 477 (15.7) | 493 | 38/76 | 0.97% | 3.6% |
| Dow_g + DTP_EURUSD | 15.5, 4 | 26/26 | 477 (15.7) | 502 | 38/76 | 2.10% | 3.6% |
| DTP_EURUSD + DTP_USDJPY | 4, 4 | 26/26 | 512 (16.9) | 564 | 38/76 | 1.96% | 3.7% |
| GBPUSD_H + DTP_EURUSD | 0.9, 4 | 16/26 | 534 (17.6) | 549 | 23/76 | 1.85% | 3.6% |

**Nessuna partenza completa le due fasi senza fallire (10 coppie):** Artu + GBPUSD_H, Artu + Dow_g, Artu + GoldJack, Artu + DTP_USDJPY, GBPUSD_H + Dow_g, GBPUSD_H + GoldJack, GBPUSD_H + DTP_USDJPY, Dow_g + GoldJack, Dow_g + DTP_USDJPY, GoldJack + DTP_USDJPY. Sono coppie con una gamba debole su questa finestra (Artu, GBPUSD_H, Dow g, GoldJack o Daytrade USDJPY da soli non portano a +15% in 22 mesi alle taglie provate).

**Previsioni:** P1 (Zoe+Artu le piu veloci) SBAGLIATA: piu veloci Zoe + Daytrade EURUSD (250 giorni) e Zoe + GoldJack (250); Zoe + Artu 301. P2 (nessuna sotto 6 mesi) GIUSTA: la migliore e' circa 8 mesi (250 giorni). P3 (con Daytrade Pro piu veloci delle coppie nostre-nostre) PARZIALE: vero per EURUSD (250 contro 301-309), non per USDJPY (330).

**Limiti:** (1) tutte le scelte stanno al bordo della griglia (Zoe 1,3%, Daytrade k=4 = 0,4 lotti): la taglia ottima potrebbe essere piu alta, ma il giorno peggiore e' il limite, non lo abbiamo spinto; (2) Daytrade Pro, Dow e GoldJack hanno solo i profitti a chiusura: flottante NON misurato, stop virtuali senza hard stop; (3) una finestra, oro in rialzo; (4) taglie = livelli provati, nessun consiglio; (5) per le coppie con Daytrade solo partenze dal 2025.
## Correzione al dato di ieri (02/12, dopo la domanda di Claudio sui "6 mesi" contro gli 8 mesi)
Ieri (`CHALLENGE_5EA_80K_2026-12-01.md`) la mediana di **189 giorni (~6 mesi)** era calcolata sulle SOLE partenze che finivano entro la fine dei dati (55 su 90; le altre 35, le piu tarde, non fanno in tempo e erano escluse): misura ottimistica. Stesso set di 5 EA (Zoe 1,3% + Artu 0,9% + GBPUSD_H 0,9% + Dow g 1,55 lotti + GoldJack 1,3 lotti), stesso simulatore, per gruppo di partenze:
| Partenze | Complete / n | Mediana (giorni) | 75% |
|---|---|---|---|
| tutte (dal 26/09/2024) | 55 / 90 (35 incomplete) | 189 | 223 |
| ott-dic 2024 | 14 / 14 | 185 | 207 |
| gen-giu 2025 (tutte finiscono) | 26 / 26 | **220 (7,2 mesi)** | 244 |
Coppia Zoe 1,3% + Daytrade EURUSD (k=4): tutte 258 (54/90), gen-giu 2025 **248 (8,2 mesi)**. Quindi 5 EA contro 2 EA: ~220 contro ~250 giorni (-12%), non 6 contro 8 mesi. Misura onesta = partenze con tempo sufficiente a finire; il "6 mesi" di ieri va letto come "7-8 mesi" (e dipende dalla finestra con oro in rialzo).
