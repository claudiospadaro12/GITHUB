# Giorno peggiore insieme LoryDaq + NasLory + DowCla, FASE 2 (flottante) - CRITERI E PREVISIONI (24/12/2026)

Scritti PRIMA di avere i dati M1 di NASUSD_T. Nessuna soglia cambiata.

## Cosa si misura
Fase 1 (profitti chiusi) ha dato MEDIO -2,11% (21/05/2025). La fase 2 ricostruisce l'equity AL MINUTO:
profitto chiuso + flottante delle posizioni aperte (prezzi M1), per LoryDaq e NasLory (NASUSD_T, esportato dal tester BCM)
e DowCla (US30F_T, gia esportato il 21/12), sulla finestra comune 2024-09-26..2026-07-31 e conto 80.000.
Operazioni = quelle dei report R103 (LoryDaq con venerdi), R33 (NasLory), R29 (DowCla F60).
Stessa conversione USD->EUR e stesso metodo di `worstday_flottante.py` / `worstday_nas_dow.py`.

## Cancelli
- G0 validita: >= 95% degli ingressi dei report ritrovati nelle barre M1 (prezzo di ingresso dentro [low, high] della barra del minuto).
- G1 MEDIO insieme (3 EA) peggior giorno flottante <= 3,5% di 80.000.
- G2 ALTO insieme <= 4,7% (Guardian); PROP <= 2%.
- G3 la differenza flottante - chiuso e riportata (non e un cancello).

## Previsioni (scritte prima)
- P1 G0 passa: 85%.
- P2 MEDIO flottante peggiore del chiuso (< -2,11%): 80%; ma entro -3,0%: 70%.
- P3 il giorno peggiore flottante cade nello stesso giorno 21/05/2025: 40%.
- P4 ALTO flottante entro 4,7%: 55%.
- P5 il flottante non cambia la classifica PROP < MEDIO < ALTO: 95%.

## Limiti dichiarati
Prezzi del tester BCM (non FTMO), 1 minuto (gli spike dentro il minuto non si vedono), nessuno slippage ne gap, 22 mesi con indici in rialzo, lotto reale dei report (scala col prezzo).
