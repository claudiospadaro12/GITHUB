# Dukascopy indici M1: scarico, controlli e previsioni (scritti PRIMA di vedere i dati) - 26/12/2026

Obiettivo: avere DAX, Dow, Nasdaq 100 e S&P 500 a 1 minuto su un secondo feed con storico lungo, per (1) DAX 2014-2023 (ORB Master con orologio corretto, R75 era solo 2024-26), (2) Dow 2014-2019 (laterale per DowCla, ScalpTommy, DowMax), (3) controllo incrociato di NasLory/LoryDaq (HistData).

Strumenti Dukascopy (dukascopy-node 1.52, elenco ufficiale): deuidxeur (barre M1 dal 30/09/2013), usa30idxusd (dal 30/09/2013), usatechidxusd (dal 18/09/2011), usa500idxusd (dal 18/09/2011). Prezzi bid, orari UTC (BCM = UTC+1 fisso). CFD del broker, non l'indice cash.

Riga: `report/RIGA_DUKA_INDICI_COMPLETO.txt` (script `backtest_pipeline/righe/DUKA_INDICI_COMPLETO.ps1`). Solo scarico: nessun MT5, nessun ordine. Dati in `Common\Files\IDX_<TAG>_<anno>.csv`; zip leggero `DUKA_INDICI_COMPLETO_<data>.zip` con `ANNI.csv`, `RIEPILOGO.txt`, `LOG.txt`. NON collaudata su Windows (nessun pwsh in cloud; la parte C# non compilata da me).

## Cancelli di validita (letti da ANNI.csv, soglie fissate adesso)
- V1 copertura: anno pieno (non il primo e non il 2026) con righe >= 85% della mediana degli anni pieni dello stesso strumento.
- V2 giorni: feriali senza barre <= 20 per anno pieno (festivi attesi 8-12).
- V3 buchi: pause fra 3 e 30 ore (esclusi weekend e festivi lunghi) <= 30 per anno pieno; se l'indice ha una chiusura giornaliera fissa questo conteggio e solo descrittivo e lo dichiaro.
- V4 orologio: fra i 3 minuti di picco di ampiezza (UTC) di ogni anno pieno ce n'e almeno uno nell'insieme {07:00, 08:00, 12:30, 13:30, 14:30} (apertura DAX, dati USA delle 8:30 NY, apertura USA), in >= 70% degli anni pieni.
- V5 rendimenti: il rendimento annuo (primo open -> ultimo close) ha il segno e l'ordine di grandezza dei dati daily gia in mano (33 mercati D1); un'incoerenza forte = feed non valido per quell'anno.
- Un anno che fallisce V1-V3 non entra nei test; lo strumento e utilizzabile solo per gli anni che passano. Passo successivo (import come simbolo personalizzato) con confronto sulla sovrapposizione (Dow vs US30F_T FTMO 2020-26, Nasdaq vs NASUSD_T BCM 2024-26): correlazione dei rendimenti giornalieri >= 0,98; scritto adesso, misurato all'import.

## Previsioni (probabilita che si verifichino)
- P1 tutti e 4 gli strumenti scaricano senza errori fermi: 75%.
- P2 almeno un anno pieno di DAX o Dow fallisce V1-V3: 45%.
- P3 almeno un anno di S&P o Nasdaq fallisce V1-V3: 40%.
- P4 V4 (orologio) passa per tutti gli strumenti: 60%.
- P5 dimensione totale dei CSV fra 0,8 e 1,8 GB: 70%.
- P6 durata dello scarico fra 2 e 8 ore: 55% (non misurata prima).

Regola: predizione <50% non avvenuta = giusta; <50% avvenuta = sbagliata; a esattamente 50% un mancato = sbagliata.
Nessuna soglia viene cambiata dopo aver visto i dati. Nessun consiglio su taglie.
