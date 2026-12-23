# UBS R98 - RISULTATO: ultimo mese sull'oro a tick (16/11-19/12/2026), 12 set MEDIO della flotta (23/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR98_20261223_1934` (12 passate XAUUSD, motore UBS 9.5, tick reali BCM, deposito 80.000, `Risk=0`, nessun ritardo ne slippage). Parser `backtest_pipeline/ubs_r98_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R98_2026-12-23.csv`. Criteri e previsioni scritti prima: `UBS_R98_CRITERI_2026-12-23.md`.

## Esito
- **12/12 valide, qualita tick 100% (G0 ok).** Il tester, nel mese in cui conto reale e challenge hanno perso, dice **+16.134 sul pool dei 12 set (84 operazioni, PF 16, 0 set con PF < 1, nessuna serie di perdite >= 6)**. Nessun set in perdita; i PF per set (36-758) sono su 3-14 operazioni e con 0-1 perdenti: non hanno significato statistico.
- **G2 mese anomalo? NO, al contrario: il netto del pool sta al 91 percentile delle finestre mobili di 33 giorni 2020-26** (p10 -1.023, mediana +5.844, p90 +15.731; 1 minuto, lotti MEDIO). Per set: Emily 96 pct, MaxGold 97, Stefy 94, GoldHarbor 91, ArtuGolden 50.
- Meta' 16-30/11 (ribasso direzionale 3856 -> 3626): pool +4.929 (32 op), 10 set su 12 positivi. Meta' 01-18/12: pool +11.206 (52 op), 0 set in perdita.
- **Concentrazione:** 11 giorni con operazioni su 33; il solo **03/12** (12 trade, tutti i set comprano lo stesso spike) vale +7.758 = 48% del netto; 41 operazioni su 84 durano < 5 minuti e fanno +6.628; mediana 322 s. Senza il 03/12 il pool resta +8.376.
- **Dal 03/12 (inizio della fase solo-EA reale): tester +10.959 su 48 operazioni; dal 09/12 +2.152 su 29.** Il reale (28 operazioni, tutte le gambe) ha perso -3.031: ma la flotta reale ha 2 sole gambe oro UBS (Emily, Stefy, caricate il 09/12), quindi il confronto non e' un'equivalenza.

## G3: ingressi reali ritrovati (Emily, Stefy; reale da `ABTG_DEALS_510359516`, orologio FTMO = BCM + 1 h)
Emily, ingressi reali 09-18/12: 4 (09/12 22:44, 16/12 11:21, 15:10, 15:30 FTMO): **3 ritrovati nel tester entro 5 minuti (75%)**. Stefy: 2 ingressi reali nella finestra, 2 ritrovati (100%). I 5 ingressi reali del 21/12 sono fuori finestra.
| operazione | tester | reale | differenza |
|---|---|---|---|
| Emily 09/12 buy stop | fill 3823,17, +32 | fill 3829,31, +17 | **+6,14 USD/oz di slippage in ingresso** (spike; coerente con i 7,94 gia misurati) |
| Emily 16/12 sell 11:21 FTMO | **nessun ingresso del tester** | fill 3651,72, uscita 3662,08, **-380** | operazione reale senza controparte, causa NON trovata |
| Emily 16/12 sell 15:10 e 15:30 | +34 e +34 | -11,5 e +31,7 | fill 0,6 e 0,3 USD diversi |
| Stefy 16/12 sell 11:21 | fill 3653,74, +62 | fill 3651,73, **-8** | fill reale 2,0 USD **peggiore**; il movimento sfavorevole di 0,3 USD che nel tester non c'e' |
Solo tester (il reale non c'era: Emily/Stefy caricate il 09/12): 03/12 12:00 buy (+609 Emily, +353 Stefy), 04/12 21:09 buy (+150, +323), Stefy 09/12 02:07 sell (+13).
Netto 03-19/12 sulla finestra comparabile (da 09/12): tester Emily +99, reale -343 (esclusa la perdita del 21/12 di -468, fuori finestra); Stefy tester +190 (0,45 lotti), reale circa +25 (0,26 lotti, due operazioni: -8 e +33; la perdita -304 del 21/12 e fuori finestra).

## Previsioni (9/9 giuste)
P1 pool positivo (60%) si; P2 anomalo (25%) no; P3 meta' 16-30/11 positiva con > meta' dei set (70%) si; P4 dicembre PF < 1 (40%) no; P5 >= 4 set PF < 1 (40%) no; P6 serie >= 6 perdite (35%) no; P7 Emily >= 70% ingressi ritrovati (60%) si, 75%; P8 Emily tester meno negativo del reale (80%) si; P9 qualita >= 90% (85%) si.

## Lettura (nessuna promozione, nessun set toccato)
- **Il mese non e' stato avverso ai set nel tester:** la perdita reale di dicembre NON si spiega con "mese anomalo per questi set". Da qui: (1) set e lotti non sono gli stessi (reale: 2 gambe UBS oro, K115, piu' Zoe, Goldichi, Artu e altri indici); (2) **esecuzione**: slippage d'ingresso 2-6 USD/oz sugli spike, operazioni da secondi/minuti che nel tester sono perfette; (3) 1 operazione reale (Emily 16/12, -380) che il tester non rifa.
- Coerente con le misure gia in mano: slippage d'ingresso reale oro ~1,95 USD/oz contro ~0,5 del tester; con lo slippage reale sottratto Emily e Stefy restano in difficolta' (`SLIPPAGE_RIESECUZIONE_2026-12-22`). Il tester a tick favorisce i set nelle giornate di spike.
- Limiti: un mese, 84 operazioni, giorno 03/12 dominante; tester BCM contro feed FTMO (prezzi che differiscono di 1-2 USD nei picchi); lotti MEDIO a 80.000 diversi dal reale; l'accoppiamento ingresso/uscita nel parser e' FIFO (corretto sui netti, impreciso sulle durate); il commento `Art?Golden` nel giornale e' il carattere accentato non rappresentato nell'ini, solo cosmetico nel tester.
- Prossimo possibile (decide Claudio): rieseguire Emily/Stefy con i set K115 reali 09-21/12 e confrontare a parita' di lotti; l'EA che apre la 16/12 11:21 in reale ma non nel tester si puo' cercare solo con il giornale dell'EA reale (Esperti del 16/12).
