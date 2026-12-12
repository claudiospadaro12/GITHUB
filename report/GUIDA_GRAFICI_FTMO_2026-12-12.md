# Guida: sistemare i grafici FTMO (VPS, terminale challenge) — 12/12/2026

Assunzione: "sistemare" = mettere lo specchietto di stato su ogni grafico e verificare che gli 11 grafici (9 EA + Guardian + FestiviGuard) abbiano EA/set giusti. Set = riga 4 a rischio x1,00 (il pacchetto K115 NON si carica se non lo decidi tu).
Fallo nel WEEKEND (oro chiuso). Non cambiare MAI il magic di un EA con posizioni aperte.

## 0. Prima di toccare (2 minuti)
1. Sul VPS apri il terminale della challenge (conto 510359516), scheda Strumenti > Operazioni.
2. Guarda posizioni e ordini pendenti: devono essere ZERO per gli EA NOSTRI (Zoe, Artu, ClauBigben, GoldichiClau). Gli ordini pendenti dei set UBS (Emily, YenZoe, DowCla, StefyGold, NasLory) possono restare: NON li si tocca.
3. Se un EA nostro ha una posizione aperta: aspetta che chiuda (non riattaccarlo adesso).

## 1. Installa lo specchietto (riga di 1 incolla)
- Chiudi MetaEditor (il terminale puo restare aperto).
- PowerShell sul VPS: incolla la riga `report/RIGA_INSTALLA_STATUSPANEL.txt`, rispondi `s` quando chiede "E il terminale della challenge FTMO?".
- Atteso (verde): "TUTTO COMPILA (4 EA + indicatore)". Se rosso, allegami il log giallo.
- La riga NON ferma ne cambia nessun EA in esecuzione: i vecchi continuano col codice vecchio finche non li riattacchi.

## 2. EA NOSTRI (solo se piatti): riattacca con la nuova versione
Per ognuno: tasto destro sul grafico > Expert Advisor > Rimuovi; poi Navigatore > Expert Advisors > FTMO_COMBO > trascina l'EA sul grafico; Input > Carica > il set indicato; spunta "Consenti trading algoritmico"; OK. `InpPanel` = true (gia di default).

| Grafico | EA (cartella FTMO_COMBO) | Set (MQL5\Presets) | Magic |
|---|---|---|---|
| XAUUSD H4 | GoldenZoe_H4 (v1.15) | 1_GoldenZoe_FTMO_rischio0.5.set | 972321 |
| XAUUSD H1 | GoldenArtu (v1.04) | 2_GoldenArtu_FTMO_rischio0.9.set | 974311 |
| GBPUSD H4 | ClauBigben (v1.01) | 3_ClauBigben_FTMO_rischio0.5.set | 976302 |
| XAUUSD H1 (altro grafico) | GoldichiClau (v3.12) | 4_GoldichiClau_FTMO_rischio0.15.set | 979101 |

Controllo nel Journal: GoldichiClau deve stampare gli Input effettivi e NON dare l'Alert "chiusura venerdi spenta" (se lo da, il set non e stato caricato: rimuovilo subito). Dopo il ricaricamento sul grafico compare il riquadro di stato.

## 3. SET UBS di Wim: NON toccare l'EA, aggiungi solo l'indicatore
Su ognuno di questi grafici: Inserisci > Indicatori > Personalizzati > ABTG > ABTG_StatusPanelEA; scheda Input:

| Grafico | InpName | InpMagicSet | InpCommentSet | InpNoEntryH/M | InpCloseH/M |
|---|---|---|---|---|---|
| XAUUSD H1 (Emily) | GoldenEmily | 982062 | GoldenEmily MEDIO | -1 / 0 | 21 / 30 |
| USDJPY D1 (YenZoe) | YenZoe | 983012 | YenZoe MEDIO | -1 / 0 | 21 / 30 |
| US30.cash M15 (DowCla) | DowCla | 984012 | DowCla MEDIO | -1 / 0 | 21 / 30 |
| XAUUSD H1 (StefyGold) | StefyGold | 992031 | StefyGold PROP | -1 / 0 | 21 / 30 |
| US100.cash H1 (NasLory) | NasLory | 985012 | NasLory MEDIO | -1 / 0 | 21 / 30 |

InpRiskText: scrivi una riga libera (es. "MEDIO, lotto fisso"). I set UBS hanno FridayEnd 21:30 server FTMO. Se un commento del set e diverso, copia quello che vedi nelle Operazioni.

## 4. Guardian e FestiviGuard: non toccare
Guardian (EURUSD H1, magic 779001, set 5_Guardian_v118_FTMO) e FestiviGuard restano come sono. Non riavviarli: il Guardian riavviato a meta giornata prende come baseline il saldo di quel momento (solo dopo le 01:00 server).

## 5. Verifica finale
1. Esegui `ABTG_DumpCharts` (script, trascinalo su un grafico), poi `RIGA_CONTROLLA_FTMO_TUTTO` (sola lettura).
2. Atteso: 9 grafici EA letti, "diversi 0" sugli Input, Guardian VIVO, FestiviGuard con tutti i magic coperti, "License found" sui set UBS, MaxBars 1000.
3. Dopo venerdi sera (dopo le 22:00 server): `RIGA_CONTROLLA_VENERDI` per la prova vera della chiusura.

## 6. Se qualcosa non torna
Non provare a riparare a mano: mandami lo screenshot del grafico + del Journal (Esperti) e il file del controllo. Nessuna decisione su lotti/rischio in questa guida: il K115 resta una tua scelta.
