# Collaudo dello Shield nel tester (01/12/2026)

Zip `EAF_COLLAUDO_SHIELD_20261201_0001.zip`, EA di collaudo `EAF_ShieldSmoke` (alterna long/short ogni 6 barre H1, SL 1,5 ATR, TP 3 ATR), XAUUSD H1, 2024, modello 1 minuto, deposito 80.000, chiusura del venerdi alle 20:00. Compilazione: 0 errori, 0 avvisi.

| Passata | Parametri | Risultato | Cosa dimostra |
|---|---|---|---|
| A normale | rischio 1%, giorno 4%, totale 8% | 37 operazioni, -5.838 (-7,3%), equity minima 74.162 (floor 73.600) | Nessuna violazione. Con meno margine del rischio per operazione (562 contro 800) lo Shield **rifiuta gli ingressi** (882 volte) e resta fermo: comportamento voluto. |
| B giornaliero | rischio 2%, giorno 3%, totale 50% | 281 operazioni, -40.007; **16 volte** "MAX DAILY DD" con chiusura e stop fino al giorno dopo; **1 volta** "MAX TOTAL DD" quando l'equity tocca il 50% | Stop giornaliero e totale funzionano; il totale e **statico dal capitale iniziale**. |
| C totale | rischio 2%, giorno 50%, totale 5% | 2 operazioni, -3.182, equity minima 76.818 (floor 76.000) | Il margine residuo (818) e inferiore al rischio (1.600): niente ingressi (953 rifiuti), nessun halt perche l'equity non ha toccato il floor. |

**Chiusura del venerdi:** in tutte le passate **0 posizioni attraversano il weekend**; le uscite del venerdi avvengono alle 20:00:00 (A 4, B 16).
**Limiti emersi:** (1) lo stop giornaliero scatta alla prima tick oltre la soglia: perdite registrate 2.411-2.906 contro limite 2.400 (fino a +21%): il margine fra limite interno (4%) e limite della prop (5%) deve restare almeno pari al rischio per operazione; (2) il messaggio "ingresso saltato" viene stampato a ogni barra (circa 900 righe all'anno): da limitare a una volta al giorno (v1.02); (3) cose NON provate: riavvio a meta giornata (stato su variabili globali), cambio giorno con `InpShDayResetHour` diverso da 0, spread e sessione, conto reale.
**Nota sul giornale:** il filtro dello script prende l'intero log del tester, quindi i file `_shield_log.txt` di B e C contengono anche le righe delle passate precedenti (segmentare con la riga "Shield attivo").
