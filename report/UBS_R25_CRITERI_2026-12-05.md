# UBS R25: hard SL + chiusura del venerdi sui 6 set nostri (criteri e previsioni scritti PRIMA, 05/12/2026)
**Set:** `forward_demo/R20_SET_NOSTRI_V3/` (18 file, magic/commento/lotti identici ai V2 di R24; cambiano 4 righe: `VirtualSL_Safety_Hardstop_dist` = 0,5 x `Exit_stop` (minimo 500 punti: Cla 1250, Max 1400, Tommy 500, Lory 1550, Niky 2500, Emily 2250), `UseTradingTimeZones=true`, `KillOpen=true`, `FridayEnd=20:30` server BCM; sottocartella `FTMO/` con `FridayEnd=21:30`, non provata). Script `backtest_pipeline/gen_set_v3.py`.
**Passate (14, XAUUSD 1 minuto, deposito 80000, finestre A 2013-2015 e B 2020-2026, come R24):** i 6 set MEDIO versione `_F` (hard SL + venerdi) = 12; GoldenMax MEDIO `_H` (solo hard SL) = 2. Confronto con le righe MEDIO di R24 (`RISULTATI_R24_2026-12-05.csv`). Riga `report/RIGA_UBS_R25.txt`, zip `UBS_R25_SET.zip` (sul Desktop).
## Rischio da misurare (non e' scontato)
`KillOpen=true` chiude le posizioni quando "una finestra si chiude": le finestre di lunedi-giovedi finiscono alle 23:59, quindi potrebbe chiudere TUTTO ogni sera. Questo e' il test principale. Il manuale (sez. 33) non lo esclude. Se succede, la via nativa non va bene e serve un gestore esterno (EA che chiude per magic il venerdi).
## Cancelli (set promosso a "Friday-safe" se tutti veri, in entrambe le finestre)
1. Operazioni aperte attraverso il weekend (ven sera -> lun): 0 (si misura con la durata delle operazioni, script `ubs_r20_weekend.py`).
2. Nessuna chiusura di massa a fine giornata: operazioni chiuse fra le 23:50 e le 23:59 <= 2% del totale (nelle passate R24 sono ~0).
3. PF >= 1,15 e numero di operazioni >= 70% del MEDIO di R24; PF >= 0,80 x PF di R24.
4. DD (USD / 80.000) <= 1,25 x quello di R24 MEDIO.
Controllo `_H` (solo hard SL): deve coincidere con R24 MEDIO (PF e operazioni entro +-2%).
## Previsioni
- P1: `_H` identico a R24 (nel tester virtuale e broker coincidono, come R12): 90%.
- P2: in almeno 5 set su 6 nessuna operazione attraversa il weekend: 70%.
- P3: `KillOpen` chiude in modo anomalo a fine giornata (> 2% delle operazioni alle 23:5x) in almeno 1 set: 35%.
- P4: PF >= 0,80 x R24 in almeno 5 set su 6 (finestra B): 60%. Per GoldenTommy (10,6% di weekend) mi aspetto il calo maggiore.
- P5: DD entro 1,25 x in 6/6: 75%.
## Limiti
Un solo profilo (MEDIO) provato: PROP e ALTO hanno la stessa logica, solo lotto diverso. Il tester 1 minuto non prova latenza, gap di apertura del lunedi ne il conversione stop-reale dopo 99 secondi (`SetVSL_to_hardSL_sec_delay=99`: dopo 99 s lo stop protettivo diventa lo stop vero). Gli orari FTMO (21:30) non sono provati nel tester BCM. Nessun consiglio su taglie.
