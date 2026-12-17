# UBS R75 - ORB Master con l'orologio corretto: risultati (17/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR75_20261217_1102`, 16/16 passate valide (qualita 97-100%, tick 99%). Parser `backtest_pipeline/ubs_r75_parse.py`, dati `UBS_NOTTE/RISULTATI_R75_2026-12-17.csv` e `TRADES_R75_2026-12-17.csv`. Versione A (-1 h) con ora solare USA, B (-2 h) con ora legale USA, scelta per data d'ingresso. Criteri e previsioni: `UBS_R75_CRITERI_2026-12-17.md` (scritti prima, soglie invariate).

## Cancelli
| set | clock (ingressi nella finestra IC) | op 1 min / PF | op tick / PF | PF tick 2025-26 / PF 1 min stessa finestra | esito |
|---|---|---|---|---|---|
| DAX_M15_a | 97% | 191 / 1,16 | 173 / 1,07 | 1,07 / 1,06 = 1,01 | NO (PF 1 min < 1,20, tick < 1,15) |
| DAX_M15_c | 97-98% | 186 / 0,98 | 168 / 0,81 | 0,81 / 0,89 = 0,91 | NO |
| US500_M15_c | 100% | 85 / 1,09 | 74 / 0,90 | 0,90 / 0,93 = 0,97 | NO (anche < 100 op) |
| USTEC_M15_a | 100% | 96 / 1,03 | 81 / 0,92 | 0,92 / 1,05 = 0,87 | NO (anche < 100 op) |

**0 candidati.** Il controllo dell'orologio passa per tutti e 4 (97-100% degli ingressi dentro la finestra di IC): ora le finestre sono quelle giuste, e il risultato della chiusura di R30 ("ORB Master senza vantaggio") si conferma per questi 4 set, ma per una ragione piu precisa.

## La scoperta: l'effetto di IC c'e, e poi decade
Con l'orologio giusto DAX_a replica IC: tick 2025-01..09 **PF 2,02 su 72 operazioni** (IC 2,59 su 73). Poi si spegne, trimestre per trimestre (tick, op/PF): 2025Q1 25/1,91, Q2 21/2,69, Q3 26/1,73, **Q4 23/1,19, 2026Q1 20/1,23, Q2 20/0,95, Q3 27/0,32, Q4 (fino al 13/11) 11/0,53**. Dal 2025-10 in poi PF 0,71 su 101 operazioni. DAX_c: 2025Q2 5,87 ma Q3 0,38, Q4 0,60, 2026Q3 0,38. Quindi R30 sbagliava l'orologio, ma la conclusione non cambia: nei 26 mesi misurati l'edge sta nei primi 9 mesi del 2025 e non nel resto.

## Previsioni (6/9)
P1 giusta (passa 4/4). P2 sbagliata (PF 2,02 >= 2,0: occorsa con 45%). P3 giusta (1,07 < 1,15). P4 giusta (0,81). P5 giusta (0 candidati). P6 giusta (0,71). P7 sbagliata (US500_c 0,90 e USTEC_a 0,92: nessuno >= 1,0). P8 sbagliata (1,07 = R30, non maggiore). P9 giusta (1,01 e 0,91).

## Limiti
26 mesi (clone BCM dal 26/09/2024, spread BCM, set di Wim ottimizzato su IC), il tick 2025-26 contiene il periodo di decadimento. Non e fuori campione per i set di Wim. La finestra 3 settimane in cui il fuso IC non coincide con il nostro (US DST senza EU DST) e trattata come US DST. Contatore prove ORB Master +16.

## Da qui
- ORB Master chiuso per DAX_a/c, US500_c, USTEC_a anche con l'orologio giusto. Gli altri set (DAX_f, US30 c/h/f, US500 a/d, USTEC g/e) restano non rifatti col fuso giusto: priorita bassa dato che i 4 piu promettenti sono decaduti nello stesso periodo.
- Non e un edge adatto alla flotta (nessun candidato), nessuna modifica ai set vivi.
