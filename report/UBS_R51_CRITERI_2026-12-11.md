# R51: i 3 set petrolio del pacchetto TMGM su USOIL (WTI di BCM), criteri e previsioni scritti PRIMA (11/12/2026)

Richiesta di Claudio (11/12): importare il petrolio dalla FTMO per misurarlo. **La scansione del VPS (`OIL_BTC_CHECK_VMI3047753_20261211_1714.txt`) mostra che BCM ha gia `USOIL` (WTI) e `UKOIL` (Brent)**, con M1 2024-2026 e tick da 2024-09: i 3 set `XTIUSD` di R34B (falliti per 'cannot select symbol') si rieseguono con `ForceSymbol=USOIL`, senza import e senza FTMO.

**Set (cosi come consegnati, 0,1 lotti, `Risk=0`):** `Oil14_UBS91_RESEARCH_V04_CB223_NOBE` (stop 353 / limite 382 punti, magic 891814), `youknowho_strat04` (900 / 900, magic 91030004), `youknowho_strat05` (429 / 464, magic 91030005): tutti H1, breakout S/R (Run_Strategy 1), `UseTradingTimeZones=true`, `FridayEnd=22:00` ma **`KillOpen=false`** (le posizioni possono attraversare il weekend), hard SL 0, `RNG_CheckHour=9` (ora TMGM).

**Disegno:** 3 set x 2 finestre = **6 passate** (W 1 minuto 2024.01-2026.11.13, T tick reali 2025.01-2026.11.13, simbolo `USOIL`, deposito 100.000). Storico BCM del petrolio dal 2024-09: nessun blocco storico (2004-2023) e nessuna finestra di calo/regime diversa.

**Cancelli (come R34/R30, storico corto):** set UTILIZZABILE se T tick PF >= 1,15 con >= 50 operazioni E 1 minuto PF >= 1,20 con >= 50 operazioni; rapporto tick/1 minuto >= 0,75; DD equity <= 10%. Weekend: si misurano le posizioni a cavallo del sabato (nessun cancello: informativo, la chiusura del venerdi si costruisce dopo, R35-style).

**Previsioni:** P1 USOIL risponde e ogni set apre >= 1 operazione 85%; P2 almeno 1 dei 3 set utilizzabile 25%; P3 almeno un set con 0 operazioni o 'Invalid stops/price' (tick size del petrolio BCM, come il Dow nativo) 25%; P4 piu del 10% delle operazioni attraversa il weekend in almeno un set 60%; P5 tick/1 minuto >= 0,75 per i set con operazioni 60%; P6 meno di 50 operazioni a tick in almeno un set 45% (storico corto + H1).

**Limiti:** storico solo 2024-26 (un regime), orari dei set in ora TMGM (RNG_CheckHour 9) con BCM GMT+1 fisso, set di terzi (IS non noto, finestra scelta da chi li condivide), niente varianti ne correlazione, petrolio non e il WTI di TMGM (stesso sottostante, feed diverso). Se passa: R35-style (6 varianti +-20%), set PROP/MEDIO/ALTO con venerdi e hard SL, nome tuo PRIMA dell'uso.
