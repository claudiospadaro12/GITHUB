# Esporta lo storico M1 del petrolio (FTMO o Upcomers) — guida a mano

Script: `ABTG_ExportM1_Multi.mq5` (SOLA LETTURA: nessuna funzione di trading, nessun ordine, non tocca EA ne set).
Il terminale resta aperto, gli EA restano dove sono.

**Quale terminale:** meglio il 10K Upcomers (`C:\MT5_Upcomers_10K`) oppure un terminale FTMO che NON sia quello della challenge (`C:\FTMO_P4` non si tocca). Uno script di sola lettura non e' un EA che apre ordini, ma la conferma scritta di Upcomers su strumenti non c'e: decidi tu.

## Passi (10 minuti + il tempo del download)
1. Nel terminale scelto: File > Apri cartella dei dati > `MQL5\Scripts`, copia dentro `ABTG_ExportM1_Multi.mq5` (te lo mando in chat).
2. Doppio clic sul file: si apre MetaEditor > tasto **Compila** (F7). Deve dire 0 errori.
3. Nel terminale, Navigatore > Script > `ABTG_ExportM1_Multi`. Trascinalo su UN grafico qualsiasi (non quello di un EA se puoi: usane uno vuoto).
4. Scheda **Input**, campo `InpSimboli`, incolla:
   `USOIL.cash|XTIUSD|USOIL|WTI|USOUSD|CL-OIL,UKOIL.cash|XBRUSD|UKOIL|BRENT|UKOUSD`
   (il primo nome che il broker offre viene usato; l'altro e' il Brent)
   `InpFinestre`, incolla:
   `2016.01.01-2017.01.01,2017.01.01-2018.01.01,2018.01.01-2019.01.01,2019.01.01-2020.01.01,2020.01.01-2021.01.01,2021.01.01-2022.01.01,2022.01.01-2023.01.01,2023.01.01-2024.01.01,2024.01.01-2025.01.01,2025.01.01-2026.01.01,2026.01.01-2026.12.13`
   `InpChiudiTerminale` = **false**. Ok.
5. Aspetta la fine: appare `ABTG_M1_MULTI_FINE.txt`. Se dice NON TROVATO per il petrolio, guarda `ABTG_SIMBOLI_BCM.txt` (elenco di tutti i simboli del broker) e dimmi come si chiama.
6. I file sono in `C:\Users\<utente>\AppData\Roaming\MetaQuotes\Terminal\Common\Files` (sul VPS: la stessa cartella `Common\Files`).

## Comprimi e allega
```
$d="$env:APPDATA\MetaQuotes\Terminal\Common\Files"; $o="$([Environment]::GetFolderPath('Desktop'))\ABTG_RISULTATI"; New-Item -ItemType Directory -Force $o | Out-Null; $z="$o\EXPORT_PETROLIO_$(Get-Date -Format yyyyMMdd_HHmm).zip"; Compress-Archive -Path "$d\ABTG_M1_*","$d\ABTG_SIMBOLI_BCM.txt" -DestinationPath $z -Force; Write-Host (">>> ALLEGA QUESTO FILE: "+$z+" <<<") -ForegroundColor Black -BackgroundColor Yellow; Start-Process explorer.exe -ArgumentList ('/select,"'+$z+'"')
```
(Se `Common\Files` contiene gia' CSV dell'oro o altri `ABTG_M1_*`, vengono nello zip: va bene.)

## Poi (lo faccio io)
Orologio del server di quel broker (diagnosi sugli orari di apertura), qualita dei dati, e solo dopo import come simbolo personalizzato sul BCM + Oil14 su storico piu lungo (cancelli e criteri scritti prima). Solo 1 minuto, niente tick.
