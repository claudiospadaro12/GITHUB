# Midas "V6 collega fedele" - risultati (23/12/2026)
Criteri e previsioni: `MIDA_COLLEGA_V6_CRITERI_2026-12-23.md`. Script `backtest_runner/simulatore/mida_collega_v6.py`, dati `MIDA_COLLEGA_V6_RISULTATI_2026-12-23.txt`. Oro FTMO M1 2017.07-2026.11, UTC, costo 0,35 USD/oncia a giro, **ciclo RICOSTRUITO** (non il Ciclo_HTF_V08_8 vero).

## Esito: 0 candidate (G2 fallito)
| Variante | PF netto IS 2017-22 | OOS 2023-24 | HO 2025-26 | n IS/OOS/HO | lordo IS/OOS/HO |
|---|---|---|---|---|---|
| V6a fedele (ciclo M3 girato <= 2 barre) | 0,81 | 0,55 | 0,86 | 395/179/48 | 1,08 / 0,75 / 1,14 |
| V6b ciclo girato <= 3 barre | 0,86 | 0,50 | 0,94 | 502/217/55 | 1,15 / 0,69 / 1,24 |
| V6c senza pila EMA 9/21/50 | 0,80 | 0,55 | 0,78 | 406/187/50 | 1,07 / 0,76 / 1,04 |

- **Replica della sua finestra (11/02-17/12/2026, 3 luglio escluso):** V6a 8 operazioni, PF netto 0,70, lordo 1,05 (lei: 18 ingressi, PF 1,72); V6b 11 operazioni, netto 0,97, lordo 1,34. Non riproduco ne il numero di operazioni ne il PF.
- Anni positivi V6a: 1 su 10 (solo 2017 1,15); 2019 0,98, 2023 0,41. Il filtro EMA 9/21/50 e quasi ridondante (V6c quasi identico: Supertrend + cicli la contengono).
- Costi: costo/R mediano 0,13; a costo 0,20 USD ancora < 1 in IS e OOS; x2 PF 0,60 / 0,39. Con USD fissi (non scalati) peggio (0,58 / 0,53).
- Controllo ingressi casuali (200 estrazioni valide): IS rango 100 (reale 0,81 contro mediana casuale 0,67: il flip SAR batte l'ingresso casuale a stato uguale), OOS rango 0 (0,55 contro 0,70). Nessun cancello superato.

## Previsioni: 6 su 7 giuste
P1 giusta (8 operazioni), P2 giusta, P3 giusta, P4 SBAGLIATA (n IS+OOS 574, non < 200), P5 giusta (HO 0,86 > IS 0,81), P6 giusta, P7 giusta (V6a IS 0,81 > V5 0,77).

## Limiti
Il ciclo e la ricostruzione (80-92% di concordanza sul segno): la differenza di 8 contro 18 operazioni nella sua finestra puo venire dal suo ciclo vero. Soglie "spread e distanza stop" non note (tetto 4 USD mio). Nessuno slippage. Il ciclo vero esportato (CICLOLUNGO) copre solo M15/M5/M1 e ore 04-11 BCM: non serve per 00-04 UTC e M3. Contatore prove Midas 103.

## Lettura
Con le regole vere dette dalla collega, sul mio storico il vantaggio non c'e: 2018-2024 perde ogni anno, solo 2025-26 si avvicina a 1 (oro in rialzo). Per un test su dati veri servirebbe il suo indicatore nel tester (EA MQL5 con iCustom su `PL_CICLO_HTF_V08_8`): non fatto.
