# R12: Daytrade Pro con useVirtualStops=0 (stop sul broker), risultati (02/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR12_20261202_0717`, 4 passate a tick reali BCM 2025-01..2026-11 (qualita 100%), 0,1 lotti. Input confermato dal report: `useVirtualStops=0` (R11: 1). Manuale UBS (`Use Virtual SL`: OFF / STANDARD / ALL EXCEPT BE): 0 = OFF = stop tenuti dal broker.
| Variante | PF R12 | PF R11 | Operazioni | Netto EUR | DD |
|---|---|---|---|---|---|
| EURUSD V2 (QEJ2H) | 12,67 | 12,67 | 141 / 141 | 3.327 / 3.327 | 1,28% |
| EURUSD V3 (QEJ3H) | 38,89 | 38,89 | 183 / 183 | 4.443 / 4.443 | 1,28% |
| USDJPY V3 (QUJ3H) | 1,34 | 1,34 | 80 / 80 | 377 / 377 | 0,87% |
| USDJPY V5 (QUJ5H) | 1,38 | 1,38 | 64 / 64 | 414 / 414 | 0,80% |
**Identici al centesimo a R11** (stesso numero di operazioni, stesso PF, stesso netto, stesse stringhe di uscita `sl <prezzo>` / `tp <prezzo>`). Cancelli scritti prima: tutti e 4 passano (rapporto 1,00) e famiglia 4/4, ma **il risultato NON dimostra niente di nuovo**: P1 giusta, P2 sbagliata (il PF non cala), P4 sbagliata (le operazioni non cambiano).
**Lettura:** nel tester a tick con esecuzione ideale (ExecutionMode=0, nessun ritardo) stop virtuali e stop sul broker producono lo STESSO risultato: una chiusura virtuale all'istante del tick coincide con uno stop del server. Non e' una prova che gli stop reali siano sicuri dal vivo (latenza, slippage, gap del lunedi, disconnessione non sono simulati), ne' una prova che l'interruttore abbia cambiato il meccanismo (il campo e' nel report, ma i commenti di uscita non sono distinguibili). **Prova ancora non fatta:** demo forward con `useVirtualStops=0` o con virtual + hard SL.
**Conseguenza pratica (dal manuale):** con stop virtuali "imposta sempre una distanza di hard SL sul conto live". I nostri set hanno `VirtualSL_Safety_Hardstop_dist=0`: **non vanno usati dal vivo cosi'**; o OFF (stop sul broker, piu richieste modify da contare per il limite prop) o virtual con hard SL > 0. Resta il limite del weekend (26-39% delle operazioni) per FTMO Standard.
