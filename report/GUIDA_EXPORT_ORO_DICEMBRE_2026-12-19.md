# Export oro M1 FTMO dal 16/11 al 19/12 (per rigiocare gli EA sul prezzo di dicembre)

Script: `ABTG_ExportM1_Multi.mq5` (SOLA LETTURA: nessuna funzione di trading, non tocca EA ne set; gia usato per il petrolio sul VPS).
Terminale: `C:\FTMO_P4` (e' quello con il feed FTMO vero; lo script va su un grafico NUOVO e VUOTO, il terminale NON si chiude e NON si riavvia).

Perche dal 16/11: i dati che ho arrivano al 18/11; i 3 giorni di sovrapposizione servono a controllare che orologio e prezzi coincidano.

## Passi
1. File > Apri cartella dei dati > `MQL5\Scripts`: incolla `ABTG_ExportM1_Multi.mq5`. Doppio clic > MetaEditor > Compila (F7): 0 errori.
2. (Prima) se in `Common\Files` esiste gia `ABTG_M1_XAUUSD_2026.csv`, rinominalo: lo script lo sovrascrive.
3. Apri un grafico NUOVO (es. EURUSD H1, senza EA). Navigatore > Script > `ABTG_ExportM1_Multi` > trascinalo sul grafico.
4. Scheda Input: `InpSimboli` = `XAUUSD`; `InpFinestre` = `2026.11.16-2026.12.20`; `InpChiudiTerminale` = **false**. Ok.
5. Aspetta 1-3 minuti: compare `ABTG_M1_MULTI_FINE.txt` in `C:\Users\<utente>\AppData\Roaming\MetaQuotes\Terminal\Common\Files`.
6. Incolla la riga `RIGA_ZIP_EXPORT_ORO_DICEMBRE.txt` in PowerShell: controlla il file, crea lo zip e lo mostra in giallo.

## Limite da sapere
Il terminale ha un massimo di barre per grafico. Il periodo vale circa 45.000 barre M1: se il massimo fosse sotto, il file parte piu tardi del 16/11 (la riga stampa la prima riga dati). In quel caso NON si cambia l'opzione sul terminale della challenge (servirebbe il riavvio): mi dici la prima data e decidiamo.

## Poi (lo faccio io)
Allineo l'orologio, rigioco GoldenZoe, GoldenArtu, GoldichiClau, GoldenEmily e StefyGold sul prezzo vero, e confronto operazione per operazione con lo storico della challenge: stessi ingressi? ingressi mancati? uscite migliori possibili? Criteri scritti prima.
