# UBS R28 - YenZoe versione FTMO (chiusura del venerdi) e festivi: criteri e previsioni scritti PRIMA (06/12/2026)

**Cosa e' e cosa non e'.** Il server FTMO e' NY+7 ore; il BCM e' GMT+1 fisso. FTMO - BCM = **1 h con ora solare USA, 2 h con ora legale USA**. Quindi `FridayEnd 21:30` del set FTMO = **20:30 BCM d'inverno (gia provato in R27: PF 1,83 / 2,10, 0 weekend)** e = **19:30 BCM d'estate (da provare)**. Il tester BCM non e' il feed FTMO (il Free Trial e scaduto, il feed FTMO nel tester non e' utilizzabile): R28 prova gli ORARI EQUIVALENTI sul feed BCM, non il feed FTMO. Non prova la licenza dell'EA UBS sul terminale FTMO ne' il simbolo USDJPY di FTMO.

## Passate (4, 1 minuto, deposito 80000, USDJPY D1, YenZoe MEDIO 0,09 lotti, magic 983012)
| job | FridayEnd (ora BCM) | finestra |
|---|---|---|
| F19W1 / F19W2 | 19:30 (equivalente FTMO 21:30 estate USA) | 2013-19 / 2020-26 |
| F21W1 / F21W2 | 21:30 (il file `FTMO/YenZoe_MEDIO.set` letto cosi come e dal BCM = FTMO 22:30-23:30: limite alto, NON l'uso reale) | 2013-19 / 2020-26 |
Riferimento 20:30: R27 MEDIO_F, 124 op PF 1,83 netto +18.871 (W1) e 131 op PF 2,10 +23.410 (W2). Altro identico al set (verificato: F21 = file FTMO del repo byte per byte).

## Cancelli (soglie non toccate)
1. PF >= 1,20 in ogni finestra, operazioni >= 90% di MEDIO_H (>= 117 in W1, >= 120 in W2).
2. Posizioni nel weekend: 0, tranne i casi di festa documentati (24/12/2015 e simili) e l'ingresso della domenica sera.
3. DD su 80.000 fra 0,5x e 1,6x dell'obiettivo 6% (MEDIO).
4. Qualita dello storico >= 90%.

## Previsioni (prima dei numeri)
- P1: F19 e F21 passano tutti i cancelli: 80%.
- P2: PF di ogni passata entro +-0,15 da R27 F (W1 1,68-1,98, W2 1,95-2,25): 75%.
- P3: operazioni entro +-4 da R27 (124 / 131) in tutte e 4: 70%.
- P4: netto entro +-5% da R27 (18.871 / 23.410) in tutte e 4: 60%.
- P5: 0 posizioni nel weekend (fuori dalle feste) in F19: 80%; in F21: 65% (piu vicino alla chiusura dell'USDJPY, il KillOpen potrebbe arrivare tardi in giorni di mercato corto).

## Festivi (misura fatta in cloud, nessun tester)
`backtest_pipeline/yenzoe_festivi_esposizione.py` sui report R27 MEDIO_F: su 255 operazioni, **3 aperte** al momento dell'azione di ABTG_FestiviGuard in un giorno di festa (2014-09-01 Labor Day, 2015-12-24 Vigilia di Natale, 2018-12-31 Capodanno), nessuna nel 2020-26. Dei 3, **2 cadono in giorni dell'ambito TUTTI (che tocca anche il forex)**; il Labor Day e' dell'ambito ORO e il guardiano non tocca il forex quel giorno. La guardia vale quindi come rete di sicurezza (rara, non nulla), non come filtro strutturale. Il guardiano non e' provabile nel tester insieme a un set UBS: si prova dal vivo con `InpSoloLog=true` e con la prima festa reale (24/12/2026 19:00 ora server).
