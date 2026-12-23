# UBS R96 - risultato: portafoglio base da 37 set (6 Bitcoin esclusi), tick reali 01/07-13/11/2026, deposito 10.000 per set
Fonte: zip `ANNO_ORO_GRADINI_UBSR96_20261223_0016` (37 passate, tutte valide, qualita 100%), parser `backtest_pipeline/ubs_r96_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R96_2026-12-23.csv`. Criteri e previsioni scritti prima: `UBS_R96_CRITERI_2026-12-23.md`.

## Portafoglio (somma dei profitti giornalieri dei set, senza composizione)
- Netto **+641 = +6,4%**, DD sul chiuso **15,8%**, peggior giorno -4,3% (06/10/2026), 824 operazioni.
- Mensile: lug -7,4 / ago +12,7 / set +9,2 / ott -11,5 / nov +3,4 (percentuali del deposito).
- Gruppi: oro 14 set **+1.506 (+15,1%)**, DD 9,2%; indici 13 set +229 (+2,3%); forex 10 set **-1.093 (-10,9%)**, DD 11,2%.
- 15 set su 37 in perdita; 12 "vivi" (PF >= 1,15 con >= 15 op, G3): oro 10 su 14, indici 7 su 13, forex 2 su 10. Primi 5 per netto: strategy4H4 +551, Goldc +223, dailyK +187, GOLDTRADEPROE +171, Golda +150.

## Cancelli
- G0 passa (37/37 valide). **G1 NON passa: ritorno +6,4% (banda +25/+45%, "non riprodotto" sotto +15%) e DD 15,8% (banda 18-40%).**
- Lettura: nelle nostre condizioni il portafoglio e positivo ma lontano dal +35% dichiarato dall'utente.

## Previsioni (9 su 10 giuste)
P1 si (85%), P2 si (75%), P3 no (25%), P4 no (15%), P5 no (30%), P6 si (55%: oro oltre meta del netto), P7 SI (45%: 15 set in perdita, sbagliata), P8 no (40%), P9 no (10%), P10 no (35%: 12 vivi).

## Limiti (dichiarati prima, confermati)
- **Lotti al pavimento:** lotto mediano 0,01 in 11 set (oro 0,01-0,02): con deposito 10.000 e `MaxRiskPerStrategy` 3% il dimensionamento sul DD storico da' lotti minimi; il rendimento e il DD cambiano se l'utente aveva un deposito piu piccolo, rischio piu alto o lotti diversi (non noti).
- Finestra 4,5 mesi con ottobre a -11,5%; nessuno slippage reale sugli stop dell'oro (nostra misura ~2 USD/oncia), tick dei cloni `_T`, Daytrade Pro/GTP con stop virtuali e senza chiusura del venerdi, nessuna composizione del saldo, Bitcoin escluso (6 set su 43: l'utente li aveva), versione del motore e MainEA possono non coincidere.
- "Quota dei 5 migliori" nel parser (200%) non e significativa (netto totale piccolo rispetto alla somma dei positivi 2.439).
- Non verifica cio che l'utente ha ottenuto: broker, deposito, rischio e date ignoti.
Contatore prove campagna UBS +37.
