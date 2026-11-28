# Challenge 80.000 con i 3 EA: sequenza VERA Fase 1 -> Fase 2 (28/11/2026)
Script `backtest_runner/simulatore/gz_dow_jack_sequenza.py`; dati `GOLDENZOE_DOWRAPTOR_GOLDJACK_SEQUENZA_dati.txt`. Per ogni partenza: Fase 1 (+10%) dal giorno di partenza; al giorno in cui passa, conto Verification nuovo da 80.000 il giorno dopo (+5%); giorni totali = dalla partenza al passaggio della Fase 2. Stesso simulatore, stessi dati e profili di `GOLDENZOE_DOWRAPTOR_GOLDJACK_PORTAFOGLIO_2026-11-28.md` (finestra dati 26/09/2024-13/11/2026).

**Per un confronto onesto uso le 27 partenze fino al 31/03/2025** (almeno 590 giorni di dati: le partenze piu' tarde non hanno il tempo di finire e falsano la mediana).

| Combinazione (27 partenze) | Completate | Giorni totali: mediana (10%-90%) | Fase 1 mediana | Esito |
|---|---|---|---|---|
| **PROP** oro+Dow+GoldJack | 0/27 | **> 590 (non finiscono entro i dati)** | - | tutte ancora in Fase 2 al 13/11/2026 |
| **MEDIO** oro+Dow+GoldJack | **27/27** | **328** (241-407), 11 mesi | 252 | 0 fallite |
| MEDIO oro+Dow (senza GoldJack) | 27/27 | 452 (355-513) | 288 | 0 fallite |
| **ALTO** oro+Dow+GoldJack | **0/27** | - | - | **27/27 falliscono in Fase 1 per perdita giornaliera (11/12/2025, Dow ALTO)** |
| mix oro ALTO + Dow MEDIO + GoldJack **ALTO** | **27/27** | **252** (193-324), 8 mesi | 131 | 0 fallite |
| mix oro ALTO + Dow MEDIO + GoldJack MEDIO | 27/27 | 295 (197-367) | 252 | 0 fallite |
| mix oro MEDIO + Dow MEDIO + GoldJack ALTO | 27/27 | 267 (197-343) | 132 | 0 fallite |

Su tutte le 90 partenze (con completate troncate): MEDIO 54% completate, mediana 391 giorni; ALTO 24% (42 fallite in Fase 1 + 4 in Fase 2); mix oro ALTO + Dow MEDIO + GoldJack ALTO 54% completate, mediana 238 giorni; PROP 0% completate (nessuna ha finito entro il 13/11/2026).

**Lettura:** (1) la somma delle mediane era una buona stima (MEDIO 322 contro 328 misurati; mix 220 contro 252). (2) GoldJack riduce molto il tempo totale del profilo MEDIO (452 -> 328 giorni, circa 4 mesi in meno) nelle partenze 2024-25. (3) PROP non e' misurabile: servono piu' di 590 giorni (>19 mesi) per la sola finestra e la Fase 1 mediana era gia' 420. (4) Il profilo ALTO non regge la prima settimana di dicembre 2025 con il Dow ALTO: e' un problema del Dow, non di GoldJack. (5) Con il Dow a MEDIO le 3 combinazioni "mix" passano 27/27 in 8-10 mesi.
**Limiti:** le 27 partenze sono nei primi 6 mesi della finestra e condividono quasi la stessa storia (non indipendenti); una sola finestra di 25 mesi con oro in rialzo; GoldJack ha 31 operazioni; il Dow e di Wim e non verificato su FTMO reale; nessun costo di commissioni/swap FTMO sul Dow e GoldJack (vengono dal tester BCM); giorni di calendario.
