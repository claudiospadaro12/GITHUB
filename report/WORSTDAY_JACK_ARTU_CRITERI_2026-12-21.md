# Giorno peggiore insieme di JackTsla e ArtùTsla: criteri e previsioni scritti PRIMA (21/12/2026)

## Cosa si misura (dalle operazioni vere di R68, set MEDIO e ALTO, 2021-01..2026-12, 1 minuto, 80.000, versione S/I per stagione di ingresso)
- Per ogni giorno di calendario la somma dei profitti **chiusi** (per giorno di chiusura) di Jack e Artu, in % di 80.000: giorno peggiore di ciascuno e **insieme**.
- **Sovrapposizione:** giorni in cui entrambi hanno una posizione aperta nello stesso momento; per le coppie di operazioni sovrapposte la somma dei due risultati finali.
- **Coincidenza forzata** (come per DowCla + NasLory): giorno peggiore storico di Jack + giorno peggiore storico di Artu nello stesso giorno.
- **Limite dichiarato:** il tester non salva l'equity intra-giornaliera e i prezzi M1 di TSLA non sono nel container: il flottante (minimo intraday prima della chiusura) NON si misura; si misura il realizzato e un limite superiore dalle perdite massime per operazione.

## Cancelli (invariati)
G1: giorno peggiore chiuso insieme MEDIO <= 3,5% (regola challenge). G2: coincidenza forzata MEDIO <= 4,7% (guardiano FTMO) e < 5% giornaliero. Nessuna soglia cambiata.

## Previsioni (probabilita che avvenga)
- P1: peggior giorno chiuso insieme MEDIO <= 3,0%: 70%.
- P2: peggior giorno insieme < somma dei due peggiori giorni singoli (non coincidono): 75%.
- P3: giorni con posizioni sovrapposte >= 30% dei giorni con almeno un set aperto: 55%.
- P4: coincidenza forzata MEDIO <= 4,7%: 75%.
- P5: coincidenza forzata ALTO > 4,7%: 50%.

## Limiti
Realizzato, non flottante; 1 minuto; rialzo dominante 2021-26; stessa azione (gap sul titolo non simulato oltre quanto c'e nei dati); set di terzi in campione.
