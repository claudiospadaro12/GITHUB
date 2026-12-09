# Challenge 80k e 160k con NasLory, StefyGold, ClauOro (09/12/2026)
Criteri e previsioni scritti prima: `CHALLENGE_3NUOVI_80K_160K_CRITERI_2026-12-09.md`. Script `backtest_runner/simulatore/challenge_3nuovi.py`, serie StefyGold/ClauOro `r37_serie_stefy_clauoro.py` (dai report R37, finestra B 2020-26), dati `CHALLENGE_3NUOVI_80K_160K_DATI_2026-12-09.csv`. Fase 1 (+10%) da conto pieno, Guardian 4,7% + stop totale 9,5%.

| Combinazione (riga 4 = Zoe 0,5, Artu 0,9, ClauBigben 0,5, Goldichi 0,15 + Emily, YenZoe, DowCla MEDIO) | Passate | Fallite | Giorni mediani (p25-p75) | Giorno peggiore* | Scatti Guardian |
|---|---|---|---|---|---|
| riga 4 (92 partenze 2020-25) | 92/92 | 0 | 142 (91-182) | 4,0% | 0 |
| + StefyGold MEDIO | 92/92 | 0 | 109 (78-171) | 4,7% | 8 |
| + ClauOro MEDIO | 92/92 | 0 | 134 (86-178) | 5,3% | 10 |
| + StefyGold + ClauOro MEDIO | 88/92 | 4 (stop totale) | 104 (66-148) | 5,4% | 41 |
| + StefyGold + ClauOro PROP | 92/92 | 0 | 124 (76-168) | 4,6% | 0 |
| [finestra NasLory, 39 partenze ott 2024-giu 2025] riga 4 | 39/39 | 0 | 95 (72-146) | 2,2% | 0 |
| + NasLory MEDIO | 39/39 | 0 | 59 (41-112) | 3,2% | 0 |
| + NasLory + StefyGold + ClauOro MEDIO | 39/39 | 0 | 57 (38-98) | 3,9% | 0 |
| + NasLory + StefyGold + ClauOro PROP | 39/39 | 0 | 71 (56-112) | 2,9% | 0 |

*perdita intragiornaliera prima dell'intervento del Guardian: sopra il 5% la challenge si salva solo se il Guardian chiude. **160k = lotti x2, stesse percentuali: tutte le righe sono IDENTICHE a 80k** (passate, fallite, mediane, giorno peggiore, scatti): e' la prova del codice, non una simulazione indipendente; restano da verificare lotti massimi/margine a 160k e il tetto di capitale FTMO per EA di terzi. Con 160k la flotta e a lotti doppi, ma l'obiettivo +10% e doppio in euro.
Previsioni: P1 giusta (StefyGold 142 -> 109 giorni, 0 fallite; ClauOro solo -6%), P2 giusta (5,4% con entrambi MEDIO), P3 giusta, P4 giusta (95 -> 59), P5 giusta alla lettera (0 fallite per il giornaliero) ma 3 combinazioni superano il 5% PRIMA del Guardian: reggono solo se il Guardian chiude davvero.
Lettura: StefyGold MEDIO accorcia di piu; con entrambi i set oro MEDIO il rischio sale (4 fallite per stop totale 10%, 41 scatti del Guardian): la versione PROP di entrambi tiene 0 fallite e 0 scatti. NasLory accorcia molto (95 -> 59) ma vale solo sul rialzo del Nasdaq 2024-25. Limiti: una finestra con oro e indici in rialzo, set di terzi in campione, 1 minuto, nessun slippage, set non provati sul feed FTMO, solo Fase 1. Nessun consiglio su taglie.
