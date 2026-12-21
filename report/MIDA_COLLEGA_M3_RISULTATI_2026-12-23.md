# Midas "V5 collega" M3 (00:00-04:00 UTC) - risultati (23/12/2026)
Criteri e previsioni: `MIDA_COLLEGA_M3_CRITERI_2026-12-23.md`. Script `backtest_runner/simulatore/mida_collega_m3.py`, dati completi `MIDA_COLLEGA_M3_RISULTATI_2026-12-23.txt`. Oro FTMO M1 2017.07-2026.11, orologio UTC, costo 0,35 USD/oncia a giro, ciclo RICOSTRUITO (approssimato).

## Esito: 0 candidate (G2 fallito)
| Variante | PF netto IS 2017-22 | OOS 2023-24 | HO 2025-26 | n IS/OOS/HO | lordo IS/OOS/HO |
|---|---|---|---|---|---|
| V5a cicli M3+M15+H1 (segno) | 0,77 | 0,54 | 1,08 | 651/283/72 | 1,04 / 0,74 / 1,40 |
| V5b cicli M1+M5+M15 | 0,70 | 0,76 | 0,95 | 463/192/54 | 0,94 / 1,02 / 1,23 |
| V5c nessun ciclo | 0,73 | 0,70 | 0,80 | 1783/754/242 | 1,02 / 0,96 / 1,08 |

- Anni positivi (V5a) 3 su 10; solo 2017 (1,05), 2025 (1,05) e 2026 (1,26 su 14 operazioni) sopra 1; 2019-2024 sempre 0,53-0,84.
- **Replica della finestra della collega (11/02-17/12/2026), V5a: 13 operazioni, 69% vincenti, PF netto 1,18, lordo 1,66** (lei: 18 ingressi, 61% reali, PF 1,72). Il suo PF e vicino al mio LORDO: coerente con un costo piu basso del mio e con lo stesso regime favorevole (oro 2026). Non e un campione che dimostri un vantaggio.
- Il ciclo non aggiunge nulla: senza ciclo il lordo e uguale (1,02/0,96/1,08) e in OOS peggio con il ciclo (0,54 contro 0,70).
- Costi: costo/R mediano 0,13 (stop piccoli); costo 0,20 USD ancora PF IS 0,88; x2 0,57.
- Controllo ingressi casuali: non informativo (solo 2 e 31 estrazioni valide su 150 per il filtro troppo restrittivo; IS rango 100 su 2 estrazioni, OOS rango 3). Non usato per nessuna decisione.

## Previsioni: 5 su 7 giuste
P1 (10-30 operazioni nella finestra) giusta (13); P2 (PF replicato >= 1,3, 40%) non avvenuta, giusta; P3 (passa G2, 10%) non avvenuta, giusta; P4 (n < 200, 75%) SBAGLIATA (n IS+OOS 934); P5 (costo mangia >= 0,3 di PF, 60%) SBAGLIATA (0,2-0,27); P6 (ciclo non aggiunge) giusta; P7 (HO migliore di IS) giusta.

## Limiti
Ciclo ricostruito (concordanza 80-92% sul segno), "max barre ciclo" non implementato, "margine" letto come 0,10 USD, chiusura forzata 20:00 UTC scelta da me, orologio FTMO->UTC con regola dell'ora legale USA, entrata all'apertura M1 successiva, nessuno slippage, M3 ricavata da M1 bid. Ricerca fatta su 3 celle (contatore prove Midas 97 + 3 = 100). Il suo +1% in 10 mesi sta dentro il rumore di 13-18 operazioni.

## Lettura
La strategia della collega, tradotta cosi, non ha vantaggio fuori dal 2025-26 (oro in rialzo): 2019-2024 perde in tutti gli anni. Midas resta routine manuale con diario. Nessun EA, nessun set.
