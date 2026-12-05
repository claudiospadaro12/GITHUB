# UBS R24: prova nel tester dei 18 set NOSTRI v2 con lotti corretti (criteri e previsioni scritti PRIMA, 05/12/2026)
Set: `forward_demo/R20_SET_NOSTRI_V2/` (18 file; StartLots = lotti v1 x fattore: K014 0,78, K015 0,89, K030 0,53, K033 0,86, K035 0,96, K064 0,88; magic 982011-982063; il resto identico ai v1). Zip `UBS_R24_SET.zip` (non nel repo come file di lavoro: copia in `report/`). Jobs `UBS_NOTTE/JOBS_R24.csv`, 36 passate, stesse finestre di R23 (A 2013-2016, B 2020-2026), XAUUSD 1 minuto, deposito 80.000, nessun override. Confronto diretto con R23 (`UBS_R23_RISULTATI_2026-12-05.md`).
## Cosa si controlla
1. DD equity USD / 80.000 (max fra A e B) fra 0,8x e 1,3x dell'obiettivo 3/6/10%.
2. Linearita: il DD in USD cambia come il fattore del lotto (+-15%) per ogni profilo/finestra.
3. Peggior giorno (chiusure) <= 4% di 80.000 per PROP e MEDIO; per ALTO riportato (limite FTMO 5%).
4. PF per set entro +-10% di R23; ordine PROP < MEDIO < ALTO.
## Previsioni
- P1: almeno 14/18 con DD (max A/B) fra 0,8x e 1,3x dell'obiettivo: 55%.
- P2: linearita entro +-15% in almeno 28/36 coppie profilo-finestra: 70%.
- P3: ALTO supera ancora il 5% giornaliero in K033 e K035 (finestra B): 85%.
- P4: PF entro +-10% di R23 in almeno 30/36 passate: 85% (con lotti auto-scalanti il percorso dei trade puo cambiare).
- P5: ordine DD PROP < MEDIO < ALTO in 6/6 famiglie: 90%.
## Limiti
Come R23: 1 minuto, set di terzi, hard SL = 0, venerdi non toccato, oro, DD flottante insieme di piu set non misurato. Stima 4-6 ore, principale BCM chiuso, `UBS_R24_SET.zip` sul Desktop.
