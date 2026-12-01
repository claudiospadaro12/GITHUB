# GoldenArtu v1.01 a tick reali BCM, XAUUSD 10/07/2024-01/11/2026 (01/12/2026)
Zip `GOLDENARTU_20261201_112748.zip` (EA v1.01 compila 0 errori; preset `GoldenArtu_XAUUSD_ref.set`, 0,10 lotti). Criteri: `BREAKOUT_COMP_EA_CRITERI_2026-11-30.md`.
| Modello | Operazioni | PF netto | Netto | DD | Qualita storico |
|---|---|---|---|---|---|
| **Tick reali** | **30** | **2,20** | +3.065 | 2.007 | 100% |
| 1 minuto | 30 | 2,23 | +3.113 | 2.006 | 99% |
Rapporto tick/minuto **0,99**. **Cancelli: >= 25 operazioni SI (30); PF tick >= 1,20 SI (2,20); rapporto >= 0,75 SI; anni positivi 3/3 (2024: 3 op +363, 2025: 15 op +2.238, 2026: 12 op +464).** Simulatore (dati FTMO): 34 operazioni PF 2,28; 19 su 34 giorni coincidono (feed e quindi pivot/ATR diversi: BCM contro FTMO).
**Limiti:** 30 operazioni; **senza i 3 migliori trade PF 1,15** (967, 927, 777); 2025 pesa il 73% del netto; 18 long / 12 short; 57% vincenti; swap -73, commissioni -11. **Anomalia: 1 trade su 30 ha attraversato il weekend** (long aperto venerdi 11/07/2025 16:15, chiuso domenica 23:05 server, -54): la chiusura di fine sessione non e scattata quel venerdi: da correggere (v1.02) per FTMO Standard; nessun errore "market closed" nel journal. Durata mediana 15 h.
**Stato:** passa i cancelli a tick scritti prima; resta un campione piccolo di un solo mercato (oro), da confermare con forward demo. Nessun consiglio su taglie.

## v1.02 (corsa 01/12 11:49, zip `GOLDENARTU_20261201_114931` in due parti)
Tick reali: 30 operazioni, PF 2,21, +3.078, DD 1.996 (qualita 100%); 1 minuto: 30 op PF 2,24 (+3.126). Rapporto 0,99. Senza i 3 migliori PF 1,16. Per anno: 2024 3 op +363, 2025 15 op +2.240, 2026 12 op +475. **Cancelli ancora passati.**
**Venerdi:** il journal mostra l'orario di chiusura calcolato 21:30 in 119 venerdi; 3 trade aperti di venerdi hanno chiuso esattamente alle 21:30:00 (21/02/2025, 17/04/2026, 26/06/2026). **Resta il caso del 11/07/2025** (long aperto 16:15, chiuso domenica 23:05 server, -54): nel journal non c'e nessun errore e nessun tick dopo le 21:30 prima di domenica, sia a tick sia a 1 minuto: i dati del tester BCM di quel venerdi non hanno barre/tick dopo l'ora di chiusura (chiusura anticipata del mercato o buco di storico). Nessun difetto del codice trovato; in live, una chiusura anticipata del mercato potrebbe lasciare la posizione aperta. Mitigazione possibile (v1.03, non fatta): chiusura del venerdi piu presto (es. 20:30) e niente nuovi ingressi dopo le 19:30 del venerdi.
