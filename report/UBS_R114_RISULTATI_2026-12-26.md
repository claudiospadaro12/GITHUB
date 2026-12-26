# UBS R114: DowCla, ScalpTommy e DowMax sul ribasso del Q4 2018 (26/12/2026)

3/3 passate valide (1 minuto, `DOWD_T` Dukascopy 2018-2019, deposito 80.000, set byte-identici ai provati). Script `backtest_pipeline/dow_q4_2018_analisi.py`, uscita completa in `UBS_R114_RISULTATI_2026-12-26.txt`. **Il cancello G0 (orologio) e fallito alla lettera nell'import (5-22% contro 70%): per regola scritta prima il verdetto e NON GIUDICABILE; numeri riportati come informativi.** Episodio = operazioni aperte dal 03/10/2018 al 03/01/2019; maggio 2018 in poi = dati pieni; gennaio-aprile 2018 (sessione di giorno) escluso.

| EA | Q4 2018 (n, PF, netto, peggior giorno) | maggio-sett. 2018 | 2019 | tutto da maggio 2018 |
|---|---|---|---|---|
| DowCla | **11 op, PF 2,45**, +394, -0,17% (3 long / 8 short) | 7 op, PF 11,1 | **36 op, PF 1,09** | 54 op, PF 1,30 |
| ScalpTommy | **38 op, PF 1,40**, +1.834, -0,39% (10 long / 28 short) | 63 op, PF 1,09 | 139 op, PF 1,21 | 240 op, PF 1,20 |
| DowMax (solo short) | **6 op, PF 0,52**, -1.024, -2,60% | 7 op, PF 0,05 | 15 op, PF 1,25 | 28 op, PF 0,49 |

## Cancelli (informativi per G0)
- G1 (>= 10 operazioni): DowCla 11 e ScalpTommy 38 passano; **DowMax 6: non giudicabile**.
- G2 (PF >= 1,10): DowCla 2,45 e ScalpTommy 1,40 passano; DowMax 0,52 su 6 operazioni, non giudicabile (e comunque negativo).
- G3 (peggior giorno <= 3,5%): tutti e tre passano.

## Lettura
- ScalpTommy regge ancora (PF 1,20 su 240 operazioni da maggio 2018; positivo in tutte e tre le finestre): e il solo con un campione che pesa.
- DowCla nel Q4 2018 fa bene, ma solo 11 operazioni; nel 2019, anno senza episodio e fuori dal periodo su cui fu costruito il set, il PF e 1,09 su 36 operazioni, molto sotto il 2,76 del 2020-26. Il feed Dukascopy e il periodo prima del 2020 pesano, non separabili.
- DowMax (solo short): PF 0,49 su 28 operazioni dal maggio 2018 (netto -4.784, di cui -4.425 in maggio-settembre 2018 con mercato in salita): conferma che e un set per ribassi veloci, non per episodi lunghi.
- Orologio: gli ingressi di ScalpTommy d'estate cadono a 14:3x BCM (apertura USA estiva) e quelli d'inverno a 15:3x: e coerente con UTC+1, ma e un campione piccolo e non sostituisce il cancello G0 fallito.
- Gennaio-aprile 2018 (sessione ridotta, escluso per regola): DowCla 7 operazioni, PF 0,20, -3.095 (giorno -2,44%): conferma che i dati a sessione ridotta non vanno usati.

## Previsioni (R114_CRITERI)
P1 SBAGLIATA (G0 non passa, 80%). P2 giusta (DowCla 11 >= 10). P3 giusta. P4 giusta (DowMax 6 < 10, previsto al 40%). P5 giusta (ScalpTommy 1,40). P6 giusta (DowCla 2,45). P7 non valutabile. P8 SBAGLIATA (DowCla 2019 PF 1,09, 55%). P9 giusta.

Nessuna soglia cambiata, nessuna promozione. Contatore prove Dow +3.
