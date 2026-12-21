# Midas 5 Asia (EA della collega v5.10) nel tester BCM con i suoi indicatori - CRITERI E PREVISIONI (scritti PRIMA)
Richiesta di Claudio: provare l'EA della collega con i suoi indicatori nel tester BCM. L'EA e i due indicatori (ciclo, supertrend) sono file di terzi: restano FUORI dal repo, vanno nello zip `MIDAS_PACCHETTO.zip` inviato a Claudio (solo gli SHA256 sono nella riga). Riga: `backtest_pipeline/righe/TESTER_MIDAS5.ps1`, sonda `mql5/Experts/ABTG_IndProbeMidas.mq5` (sola lettura).

## Cosa si fa (6 corse, un tester alla volta, terminale PRINCIPALE BCM chiuso, conto del tester impostato a USD 10.000 leva 1:100 perche l'EA lo richiede)
1. PROBE_M3: sonda degli indicatori, XAUUSD M3, giugno 2026, 1 minuto. Scrive buffer 0-9 del supertrend (10, 3,5), buffer 0-1 di `Ciclo_HTF_V08_8` e di `PL_CICLO_HTF_V08_8` sulle barre chiuse.
2. REPLICA_TICK: EA + suo preset, M3, tick reali 11/02-17/12/2026. 3. REPLICA_M1: stessa finestra, 1 minuto.
4. IS 2018-2022, 5. OOS 2023-24, 6. HO 2025-01..2026-02-11 (prima della sua finestra), tutti 1 minuto, suo preset invariato.

## Cosa NON e verificato
Il file "supertrend" e quello trovato nella cartella dei file della chat dei corsi (`SUPERTREND MT5 EMILIANO MONZA.ex5`), rinominato `ABTG\Senza Licenza\supertrend.ex5`: non e certo che sia il suo; l'EA legge il buffer 6 (trend) e 0 (linea). `Ciclo_HTF_V08_8.ex5` (61.429 byte) e diverso da `PL_CICLO_HTF_V08_8.ex5` (63.782 byte) che avevo usato per l'export: due versioni.

## Cancelli (soglie invariate)
G0 (indicatori): direzione supertrend della sonda (buffer 6) concorde con il mio supertrend 10/3,5 su >= 97% delle barre M3 con dati, linea (buffer 0) con scarto mediano <= 0,5 USD; `Ciclo_HTF_V08_8` contro `PL_CICLO_HTF_V08_8`: segno uguale su >= 99% delle barre. Se G0 fallisce sul supertrend, la replica non vale (indicatore diverso).
G1 (replica, se G0 ok): REPLICA_TICK con 14-22 operazioni e almeno 10 dei suoi 18 ingressi (`Confronto_orari.csv`, ora server, stessa direzione, entro 3 minuti) ritrovati; PF netto >= 1,30 e profitto > 0.
G2 (storico): IS 2018-22 PF >= 1,25 e OOS 2023-24 PF >= 1,15; n IS+OOS >= 200, altrimenti NON GIUDICABILE; >= meta degli anni positivi (dal report). Costi x2 e ingressi casuali non disponibili nel tester: dichiarato. HO solo riportato.
Se tutto fallisce non si prova a migliorare l'EA senza dati nuovi; regola 'si puo migliorare?': eventuale triage (STEP 1-2) sulle operazioni dell'IS+OOS.

## Previsioni (probabilita che sia vero)
P1 G0 supertrend passa: 55%. P2 i due cicli coincidono (segno >= 99%): 60%. P3 compilano 0 errori entrambi: 75%. P4 REPLICA_TICK da 14-22 operazioni: 65%. P5 >= 10/18 ingressi ritrovati: 50%. P6 PF replica tick >= 1,30: 30%. P7 IS 2018-22 passa G2: 8%. P8 n IS+OOS < 200: 70%. P9 REPLICA_M1 e REPLICA_TICK differiscono di > 0,3 di PF: 40%.

## Limiti dichiarati
Spread/commissione del tester BCM (il suo costo dichiarato 0,04 USD/oncia); 1 minuto non tick sulle corse storiche; il suo EA gira solo in tester (non nel mercato); le sue esclusioni (3 luglio) nel preset; contatore prove Midas 112 -> 118 (6 corse). Passare non e una promozione.
