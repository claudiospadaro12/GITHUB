# UBS R23: prova nel tester dei 18 set NOSTRI (PROP/MEDIO/ALTO) dei 6 finalisti R20 (criteri e previsioni scritti PRIMA, 04/12/2026)
Set: `forward_demo/R20_SET_NOSTRI/` (18 file, lotti nostri, magic 981011-981063). Zip per il PC: `UBS_R23_SET.zip` (non nel repo, mandato a Claudio). Jobs: `UBS_NOTTE/JOBS_R23.csv` (36 passate = 18 set x 2 finestre). XAUUSD, 1 minuto (Modello 1), **deposito 80.000**, motore UBS 9.5, nessun override di lotto (si usa lo StartLots del set). Finestra A 2013-01-01 -> 2016-01-01 (ribasso/laterale), finestra B 2020-01-01 -> 2026-11-01 (volatilita e rialzo), continue (il DD e quello vero in sequenza, non per anno).
## Cosa si controlla
1. **Lotti**: il volume della prima operazione del report = StartLots del set (+-0,01). Se no, il lotto scala col saldo (AdjustLotsizeToVariableValues) e i profili non valgono.
2. **DD equity massimo (% di 80.000) in B** contro l'obiettivo 3% / 6% / 10%: accettabile fra 0,5x e 1,6x dell'obiettivo; sopra 1,6x = lotti da ridurre.
3. **Ordine**: DD PROP < MEDIO < ALTO per ogni set (finestra B).
4. **PF >= 1,15** in A e in B per ogni set e profilo; confronto col PF R20 dello stesso set (entro +-20%).
5. **Peggior giorno** (da chiusure) <= 4% di 80.000 per PROP e MEDIO (informativo per ALTO).
## Previsioni
- P1: i lotti coincidono con StartLots in 16/18 set o piu: 80%.
- P2: DD in B supera l'obiettivo (> 1,0x) in almeno 12/18 set (il DD continuo e piu profondo di quello del singolo anno): 65%.
- P3: almeno 3 dei 6 set ALTO superano il 10% di DD in B: 60%.
- P4: PF di B entro +-20% del PF R20 per almeno 14/18 set: 70%.
- P5: l'ordine PROP < MEDIO < ALTO regge in almeno 5/6 famiglie: 85%.
## Limiti
1 minuto, non tick; i set sono di terzi (hard SL = 0, stop virtuali); weekend/venerdi non toccati; il DD flottante insieme di piu set non e misurato (set provati uno alla volta). Stima 4-6 ore, serve il principale BCM chiuso e `UBS_R23_SET.zip` sul Desktop.
