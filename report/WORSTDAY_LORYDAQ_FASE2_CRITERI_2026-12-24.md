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

## AGGIUNTA (24/12, Claudio: "aggiungi DowMax e ScalpTommy") - criteri e previsioni scritti PRIMA di eseguire
Cinque gambe: LoryDaq (R103 FW), NasLory (R33 FW), DowCla (R29 F60), DowMax v2 (R95 FW2, venerdi 20:30, US30F_T 2024-26) e ScalpTommy v2 (R63 FW2, venerdi 20:30, US30F_T 2024-26), stesso profilo PROP/MEDIO/ALTO per tutte, stessa finestra comune 2024-09-26..2026-07-31 (e estesa al 13/11/2026), stesso metodo (equity al minuto, perdita contro la chiusura del giorno prima, giorno BCM). Calcolati anche: i tre Dow soli (DowCla + DowMax + ScalpTommy) e le cinque gambe.
Cancelli: G0 ingressi nella barra >= 95% per gamba; G1 MEDIO <= 3,5%; G2 ALTO <= 4,7%; G3 PROP <= 2%.
Previsioni: P1 G0 passa per le due gambe nuove 85%; P2 MEDIO a 5 gambe <= 3,5% 55%; P3 ALTO a 5 gambe <= 4,7% 20%; P4 PROP a 5 gambe <= 2% 50%; P5 il peggior giorno a 5 gambe MEDIO NON e il 21/05/2025 60%; P6 giorni con >= 2 gambe sotto -1% in MEDIO >= 3 60%; P7 i tre Dow soli MEDIO peggiore del singolo DowCla (-0,63 nel giorno 21/05) in valore assoluto > 1,5% 50%.
