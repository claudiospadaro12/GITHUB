# Scheda del mattino, conto FTMO 510359516 (riga 4) - 09/12/2026

Natura: promemoria operativo, non un consiglio di taglia. Orari: PC = ora italiana, server FTMO = ora italiana + 1.

## Quando e come (5 minuti, ogni mattina, dopo le 08:30 italiane)
1. MT5: trascina `ABTG_DumpCharts` (Navigatore > Script > ABTG) su un grafico. Esperti: "salvati 9 grafici".
2. PowerShell sul VPS: riga `report/RIGA_CONTROLLA_FTMO_TUTTO.txt` (stampa in giallo il file `FTMO_TUTTO_<data_ora>.txt`).

## Cosa deve dire il file (verde) e cosa fare se no
| Voce | Verde | Se non lo e |
|---|---|---|
| Fotografia | meno di 15 minuti fa | rilancia ABTG_DumpCharts |
| GRAFICI LETTI | 9 (Zoe H4, Artu H1, ClauBigben H4, Goldichi H1, Guardian EURUSD H1, FestiviGuard, Emily XAUUSD H1, YenZoe USDJPY D1, DowCla US30.cash M15) | manca un EA: riattacca su grafico nuovo e Carica il suo set |
| Input | "diversi 0" per tutti (DowCla StartLots 1 solo finche in prova) | F7 > Input > Carica il set giusto (magic mai cambiato a EA con posizioni aperte) |
| Guardian | VIVO (ultima riga < 10 minuti) | FERMO: riattacca su grafico libero con `5_Guardian_v118_FTMO.set` (capitale 80000, 4,7, 9,5) |
| FestiviGuard | tutti i 7 magic "coperto" | rimetti le liste negli Input |
| Licenze | "License found" su 3 grafici UBS | not found: dashboard Wim > Licenses (conto 510359516), IPv6 sul VPS |
| Opzioni | MaxBars 1000, Enabled 1, WebRequest 1 | Strumenti > Opzioni |

## Occhio nel terminale (1 minuto)
- Operazioni: saldo ed equity; posizioni e pendenti con commento e volume attesi (Emily 0,33, YenZoe ~3,7, Artu per 0,9%, Zoe/Goldichi); nessuna posizione con magic vecchio (250604).
- Margine libero ampio (con DowCla a 40 lotti circa 30.000 EUR di margine).
- Esperti: nessuna riga rossa ("invalid", "error", "unsupported filling mode", "License not found").

## Soglie da ricordare (conto 80.000)
- Perdita giornaliera: Guardian 4,7% = 3.760 EUR; FTMO 5% = 4.000 EUR.
- Perdita totale: Guardian pavimento 72.400; FTMO 72.000.
- Se l'equity scende sotto 74.000: fermati e chiedi.
- Se il Guardian ha chiuso tutto (stato BLOCCA): non riattivare a mano; il giorno dopo riparte dopo il reset 01:00 server.

## Calendario
- Venerdi: dopo le 21:50 server tutto chiuso (EA 21:30, Guardian 21:50): verifica 0 posizioni. Weekend: nulla.
- 24/12 alle 19:00 server e 31/12 alle 21:30: FestiviGuard chiude la flotta (InpSoloLog = false).
- Lunedi: guarda il gap di apertura; i pendenti di Artu nascono dopo le 01:05.
- News forti (NFP, FOMC, IPC): non filtriamo le news; possibili slippage e spread larghi.

## Una riga di diario al giorno
data; saldo; equity; operazioni aperte/chiuse; anomalie; esito del controllo.

Limiti: righe non collaudate su Windows; simulazione 92/92 passate (mediana 174 giorni) su una sola finestra con oro in rialzo, non e una promessa.
