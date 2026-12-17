# UBS R77 - criteri e previsioni (17/12/2026), scritti PRIMA di vedere i risultati

**Cosa si misura.** I 17 set del profilo P3 per il conto reale BCM 10105439 (1.409,28 EUR), nella versione REALE (`forward_demo/CONTO_REALE_P3/*_REALE.set`: Risk=0, StartLots = lotto fisso, AdjustLotsizeToVariableValues=false; il resto identico ai set MEDIO provati), nel tester BCM con **deposito 1409**, XAUUSD (YenZoe USDJPY; DowCla US30F_T nel 2020 e U30USD_T nel 2025), anni interi 2020 e 2025 a 1 minuto = 34 passate. Serve a controllare che nel tester con quel deposito il lotto sia davvero quello scritto nel set e che il rischio sia quello simulato (somma proporzionale dei report a 80.000, `report/CONTO_REALE_1409_COMBINAZIONI_2026-12-17.md`).

Lotti attesi: GoldenCla/Tommy/Lory/Niky 0,01; GoldenMax/Emily 0,02; ArtuGolden/ZoeGoldie/StefyGold/GoldHarbor/MaxGold/ClauOro 0,01; YenZoe 0,14; DowCla 0,2; GinoLeoPro 0,02; ReapKiraGold 0,02; MaxBotOro 0,01.

## Cancelli (per ogni set)
- **G1 lotto:** >= 95% delle operazioni in ingresso ha volume = lotto del set (margine di arrotondamento 0,01). Se il lotto non e quello: il set NON e pronto (si corregge il parametro e si riprova).
- **G2 operazioni:** numero di operazioni entro +-25% di quello del test a 80.000 della stessa finestra (2020 da R25/R27/R29/R37/R38/R45, 2025 idem dove esiste).
- **G3 nessun rifiuto per margine:** nessuna riga "not enough money" / "no money" nel giornale.
- **G4 PF:** PF >= 1,15 nei due anni (informativo per i set che nel test a 80.000 avevano gia PF < 1,15 in quell'anno).

## Cancello di insieme (somma giornaliera dei profitti chiusi dei 17 set, calcolata io dai report)
- **G5:** DD chiuso del 2020 e del 2025 entro 0,7-1,4x quello simulato (2020: 382 EUR; 2025: 855 EUR) e comunque <= 986 EUR.
- **G6:** giorno peggiore chiuso <= 400 EUR (circa 28% del conto) in entrambi gli anni.

## Previsioni (probabilita che si verifichino)
- P1 almeno 15 set su 17 con lotto = quello del set (G1): 55%.
- P2 ReapKiraGold apre 0,02 (non 0,01 ne 0,00): 40%.
- P3 MaxBotOro apre 0,01: 60%.
- P4 DowCla apre 0,2 fissi su US30F_T e U30USD_T: 60%.
- P5 YenZoe apre 0,14: 70%.
- P6 tutti i 34 report hanno operazioni entro +-25% (G2): 55%.
- P7 DD insieme 2025 fra 600 e 1.100 EUR (G5): 50%.
- P8 nessun rifiuto per margine (G3): 80%.

Nota: nessuna soglia viene cambiata dopo i risultati. Se G1 fallisce per alcuni set, si corregge il set e si rifa solo quel set.
