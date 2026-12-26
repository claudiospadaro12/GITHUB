# iFunds, fase 1: migliori combinazioni dei nostri EA per DD massimo 6/7/8/10% (26/12/2026)

Criteri e previsioni scritti prima: `IFUNDS_SIMULAZIONI_CRITERI_2026-12-26.md` (addendum 1). Script `backtest_runner/simulatore/ifunds_*`, dati `IFUNDS_FASE1_ROBUSTE_DATI_2026-12-26.csv` (migliori per DD che reggono anche il calo) e `IFUNDS_FASE1_REGOLA_DATI_2026-12-26.csv` (migliori per la regola scritta).
Gambe: LoryDaq, NasLory, DowCla, DowMax, ScalpTommy, YenZoe, Emily, Stefy (UBS) piu Zoe e Artu nostri; Tesla escluso (su iFunds non esiste); 121.473 varianti x 6 moltiplicatori di lotti k (0,5-3) x 4 DD. Conto 80.000, DD statico dal saldo iniziale sull'equity (flottante incluso), nessun daily loss, prelievo mensile di tutto il profitto (politica W), incasso = split x prelievi (80% a 6%, 70% a 7%, 60% a 8%, 50% a 10%), in % di 80.000. Rialzo: 13 partenze mensili 10/2024-10/2025, 12 mesi; calo (senza Nasdaq): 6 partenze 10/2021-03/2022, orizzonte fino a dicembre 2022 (6-12 mesi). Slippage B (media) e C (stress). Il prezzo del conto (circa 6% della taglia) e lo stesso a ogni DD.

## Esito in una riga
**Con la regola scritta prima (violazioni <= 10% in B e <= 25% in C nel rialzo) vince l'aggressivita (incasso mediano 12 mesi circa 56% di 80.000 a ogni DD), ma nel calo 2021-22 le prime violano il limite in TUTTE le partenze (6 su 6): la regola da sola premia combinazioni che sopravvivono solo se il mercato sale.** Aggiungendo la condizione "al massimo 2 violazioni su 6 nel calo (B e C)" restano da 4.000 a 11.000 combinazioni per DD, con incassi minori e piu realistici.

## Migliori per DD che reggono rialzo E calo (incasso mediano a 12 mesi in % di 80.000, dopo lo split; B = slippage medio / C = stress)
| DD (split) | Combinazione (Zoe / Artu = rischio % di GoldenZoe e GoldenArtu) | k | Rialzo B / C | Violazioni rialzo B/C | Calo B / C | Violazioni calo B/C |
|---|---|---|---|---|---|---|
| 6% (80%) | DowCla MEDIO + DowMax PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9% | 1,0 | 29,8 / 26,4% | 0 / 0 | 13,4 / 8,1% | 0 / 0 |
| 7% (70%) | DowCla ALTO + ScalpTommy ALTO + YenZoe PROP + Zoe 0,5% + Artu 0,5% | 1,0 | 28,2 / 25,7% | 0 / 0 | 9,4 / 5,1% | 0 / 0 |
| 8% (60%) | DowCla PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9% | 1,5 | 30,7 / 26,1% | 0 / 0 | 15,5 / 9,7% | 0 / 0 |
| 10% (50%) | DowCla PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9% | 2,0 | 34,1 / 29,0% | 0 / 0 | 17,2 / 10,7% | 0 / 0 |
Lo scheletro e sempre lo stesso: **DowCla + ScalpTommy (ALTO) + YenZoe + GoldenArtu**, con il moltiplicatore dei lotti che sale con il DD concesso (1,0 a 6-7%, 1,5 a 8%, 2,0 a 10%). A 6% lo split dell'80% compensa i lotti piu piccoli: l'incasso del rialzo e quasi uguale (29,8% a 6% contro 34,1% a 10%).

## Migliori per la regola scritta (aggressive; per riferimento)
| DD | Combinazione | k | Rialzo B / C | Violazioni rialzo | Calo |
|---|---|---|---|---|---|
| 6% | DowCla PROP + DowMax MEDIO + ScalpTommy MEDIO + Emily PROP + YenZoe MEDIO + Zoe 0,9% + Artu 0,9% | 2,0 | 55,8 / 43,1% | 8% / 23% | 100% violazioni |
| 7% | DowCla PROP + DowMax MEDIO + ScalpTommy MEDIO + Emily MEDIO + YenZoe MEDIO + Zoe 1,3% + Artu 0,5% | 2,0 | 56,1 / 39,1% | 8% / 23% | 100% |
| 8% | DowCla PROP + DowMax ALTO + ScalpTommy MEDIO + YenZoe MEDIO + Zoe 0,5% + Artu 0,9% | 3,0 | 56,4 / 47,9% | 8% / 8% | 100% |
| 10% | DowCla MEDIO + DowMax MEDIO + ScalpTommy MEDIO + Emily PROP + YenZoe MEDIO + Zoe 0,9% + Artu 0,9% | 3,0 | 56,4 / 42,8% | 8% / 8% | 100% |
Con il Nasdaq (LoryDaq, NasLory), nel rialzo e senza oro UBS: a 6% NasLory PROP + DowCla ALTO + ScalpTommy ALTO + YenZoe ALTO + Zoe/Artu 0,5%, k 1,5: 53,8 / 45,7%, 0 violazioni; il calo con il Nasdaq non e ancora misurabile (manca l'export). A 8% e 10% il k ottimo e al bordo della griglia (3,0): l'ottimo vero e piu alto, ma gia a questi valori il calo viola il 100%.

## Previsioni (scritte prima)
P7 (k ammesso piu alto cala al diminuire di d): giusta (k 2,0 a 6-7%, 3,0 a 8-10%, 3,0 e il bordo). P8 (incasso piu alto a 8-10% che a 6%): giusta ma di poco (56,4 contro 55,8% per la regola; 34,1 contro 29,8% fra le robuste). P9 (migliore a 6% con al massimo 3 gambe): SBAGLIATA (ne ha 5 per la regola, 4+1 fra le robuste). P10 (nel calo almeno meta delle ammesse a 6% viola in piu del 25% delle partenze): giusta (62% in B, 92% in C). P11 (ScalpTommy fra le prime 3 a ogni DD): giusta. Totale 4 giuste, 1 sbagliata.

## Limiti
- **Una finestra in rialzo con 13 partenze e una in calo con 6: sono dati molto scarsi.** Gli incassi (28-34% di 80.000 in 12 mesi, circa 22.000-27.000 dollari) sono quelli di 12 mesi con oro, indici e USDJPY favorevoli e dentro lo stesso campione da cui sono stati scelti i profili.
- Gli EA di Wim (Gold Reaper, Gold Phantom, MaxBotOro/Goldbot, Daytrade Pro, Gold Bundle) NON sono ancora inclusi: serve una corsa continua 2020-2026 nel tester per ciascuno.
- Ipotesi non verificate: DD statico anche dopo i prelievi (il livello dopo un prelievo non e scritto), prelievo mensile possibile con posizioni chiuse (richiesto dalle regole), assenza di limiti su lotti e weekend (non scritti), T&C 5.3 (limite "durante il giorno") non simulato. Il costo del conto (circa 6% della taglia) non cambia fra DD.
- k oltre 1 significa lotti maggiori dei profili gia provati (DD per profilo provato sul tester): nessun consiglio su taglie, sono misure.
