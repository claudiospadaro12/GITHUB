# Misura del filtro news sulle operazioni degli EA: criteri e previsioni scritti PRIMA, 09/12/2026

**Domanda (Claudio):** aggiungere un filtro news migliora o peggiora PF, netto, drawdown e giorno peggiore? Si misura sulle operazioni VERE del tester BCM (report R25/R27/R29/R33, tutte versioni venerdi-safe MEDIO) con il calendario storico MT5 `report/BB_V4_FILTRI_dati/abtg_news_hist_G8.csv.gz` (64.802 notizie 2013-2026, ora server BCM = GMT+1 fisso come i report; titoli in italiano).

## Gambe
Oro: GoldenCla, Max, Tommy, Lory, Niky, Emily (R25 `_F`, A 2013-15 e B 2020-26, 1 minuto); YenZoe (R27 W1 2013-19 e W2 2020-26); DowCla (R29 MEDIO_F60, 2020-26); NasLory (R33 MEDIO_FW, 2024-26). Valute: oro e indici USA -> USD; YenZoe -> USD e JPY. Solo notizie High (V4 aggiunge Moderate).

## Filtri (7), ognuno in due modi
- **V1** finestra 30' prima / 15' dopo, tutte le High della valuta.
- **V2** come V1 ma le 'maggiori' 60' / 30' (maggiori = Libri Paga Non Agricoli, IPC (tutte le varianti), Decisione del Tasso di Interesse della Fed, Conferenza Stampa del FOMC, Decisione di Tasso di Interesse BoJ, Discorso/Testimonianza del Presidente della Fed).
- **V3** 'come UBS': solo NFP (Libri Paga Non Agricoli) 50' prima / 30' dopo e IPC 60' prima / 120' dopo.
- **V4** V1 con anche le Moderate.
- Modo **E** (entrate): si tolgono le operazioni APERTE dentro la finestra. Modo **O** (sovrapposizione, limite superiore dell'effetto di chiudere le posizioni): si tolgono le operazioni il cui intervallo apertura-chiusura tocca la finestra. V4 solo modo E. Totale 7 filtri.

## Misure
Per gambe e per gruppo (oro = 6 set insieme; Yen, Dow, Nas): operazioni tolte (%), PF, netto (variazione %), DD massimo del netto cumulato alle chiusure, giorno peggiore, PF in prima e seconda meta del periodo.

## Controllo del caso (cancello)
Togliere operazioni cambia il PF anche a caso. Per ogni cella si tolgono a caso lo STESSO numero di operazioni 2.000 volte (seme 20261209): si riporta il percentile del PF filtrato.

## Verdetto della cella (soglie fissate ora)
- **MIGLIORATIVO REALE:** PF filtrato - PF base >= +0,10 E netto non peggiore di -15% E percentile del PF >= 95 E stesso segno in entrambe le meta.
- **PEGGIORATIVO REALE:** PF filtrato - PF base <= -0,10 (o netto < -15%) E percentile <= 5 E stesso segno in entrambe le meta.
- Altrimenti NEUTRO (rumore). Contatore prove: 7 filtri x (6 gambe oro + 3 gruppi di mercato + gruppo oro) = ~70 celle: con tante celle ci si aspetta qualche 'reale' per caso (~5%): lo dichiaro nel referto.

## Limiti dichiarati prima
Il tester riempie al prezzo ideale: slippage e gap delle news NON ci sono, quindi il beneficio principale del filtro non e misurabile in PF. Si legge solo cosa cambia nelle operazioni che toglie. Per YenZoe/Dow/Nas i report hanno i soli orari al secondo ma il calendario e il tester condividono l'orologio BCM; per l'oro il 2013-15 e il 2020-26 sono due finestre separate.

## Previsioni (prima dei numeri)
P1 la maggior parte delle celle e NEUTRA (>= 80%): 70%. P2 nessun filtro e MIGLIORATIVO REALE sul gruppo oro: 65%. P3 almeno una cella PEGGIORATIVA REALE (le news sono dove i breakout guadagnano): 40%. P4 il modo O toglie piu operazioni e cambia il netto piu del modo E in tutte le gambe: 85%. P5 V3 (NFP+IPC come UBS) toglie meno del 4% delle operazioni delle gambe oro: 80%. P6 il giorno peggiore migliora in meno della meta delle celle: 60%.

---
# AGGIUNTA 2 (09/12, richiesta di Claudio: 'NON integrare: prima prova se il filtro NFP + IPC + FOMC e piu conveniente o no' sui 4 EA nostri)

**Cosa si misura:** il filtro 'F3' = NFP (Libri Paga Non Agricoli) 50' prima / 30' dopo; IPC (tutte le varianti, stesso orario) 60' / 120' (valori UBS); FOMC (Decisione del Tasso di Interesse della Fed 60' / 30'; Conferenza Stampa del FOMC 30' / 30'). Solo USD. Variante 'F3L' leggera: le stesse notizie con 30' / 15' per tutte. Modo E (entrate bloccate: realizzabile) come risultato principale, modo O solo come limite superiore.
**EA (operazioni con orario):** GoldenZoe v1.14 venerdi (simulatore Factory `EAF_GoldenZoeF`, oro FTMO 2004-26), GoldenArtu (cella P3 del motore Python, oro M1 FTMO 2004-26, uscita a fine giornata), ClauBigben (`EAF_RSIPB_GBPUSD_H`, GBPUSD FTMO 2005-26), GoldichiClau = Ichimoku v3.10 (1.778 operazioni del tester BCM 2004-26, orologio BCM). I tre simulatori Python sono sul feed FTMO: il calendario si converte da BCM (GMT+1) all'ora FTMO (GMT+2, +3 con ora legale USA). Il tester MT5 di Zoe/Artu/ClauBigben non e disponibile con operazioni sufficienti (Artu a tick 30 operazioni): i simulatori sono approssimati (R, non euro).
**Misure in R:** n, PF, R totale, DD massimo in R (cumulo alle chiusure), giorno peggiore in R, R medio delle operazioni TOLTE contro quelle tenute, PF in due meta; controllo del caso: 2.000 rimozioni casuali dello stesso numero (PF e DD).
**Verdetto 'PIU CONVENIENTE':** PF >= +0,10 E R totale non peggiore di -15% E percentile PF >= 95 E stesso segno nelle due meta. **'CONVENIENTE SUL DD':** il DD scende E il percentile DD (quota di casi casuali con DD maggiore) >= 95 E R totale non peggiore di -15%. Altrimenti NON CONVENIENTE (costa R senza contropartita misurabile) o NEUTRO.
**Previsioni (prima dei numeri):** P1 PF cambia entro +-0,10 per almeno 3 EA su 4 con F3 modo E: 80%. P2 R totale perde tra 3% e 12% con F3-E in tutti gli EA: 65%. P3 nessun EA 'PIU CONVENIENTE' con F3-E: 80%. P4 il DD non scende oltre il caso (percentile < 95) per almeno 3 EA su 4: 70%. P5 F3L toglie piu operazioni di F3 per lo stesso EA solo in 1 caso su 4 o meno: 30%.

**Correzione di metodo (stesso giorno, prima del risultato definitivo):** il primo giro includeva anche le operazioni precedenti al 03/01/2013, quando il calendario storico non esiste: li' il filtro non poteva togliere nulla e diluiva l'effetto (ClauBigben risultava dal 1993). Il test e rifatto sulle sole operazioni dal 03/01/2013, per tutti e 4 gli EA. Nessuna soglia cambiata.

## AGGIUNTA 3 (09/12, scritta PRIMA dei risultati): GoldenArtu, piu anni, finestre diverse, piu celle

**Perche:** nella misura del 09/12 solo GoldenArtu mostra un DD dimezzato col filtro NFP+IPC+FOMC (modo E: 19 operazioni tolte su 217, DD 5,2 -> 2,6 R, percentile 100, R -13,1%). Sospetto: un solo episodio. Claudio: "allarga il test dell'Artu con piu anni e finestre diverse". Nessuna integrazione nell'EA.

**Dati:** simulatore Artu (`motore_breakout_d1_v2.py`, oro M1 FTMO 2004-06..2026-11, costo 0,35, gap realistico), orologio FTMO. Calendario storico solo dal 03/01/2013: per gli anni 2004-2012 si usa SOLO l'NFP con una REGOLA (venerdi che segue di 3 settimane la fine, sabato, della settimana che contiene il 12; ore 08:30 New York; ora UTC con ora legale USA). La regola e validata contro le date NFP del calendario 2013-2026 (percentuale di coincidenza dichiarata; sotto il 90% il test pre-2013 non si usa). IPC e FOMC pre-2013 NON disponibili: dichiarato.

**Prove (tutte modo E = si tolgono le entrate in finestra; modo O non rilevante per un EA intraday che chiude entro il giorno, solo riportato per la cella di riferimento):**
- T1 finestre, cella di riferimento (P3, filtro compressione, SL 1 ATR, TP 3R), dal 2013: A = F3 (come il 09/12: NFP 50/30, IPC 60/120, FOMC 60/30, conferenza 30/30), B = tutte le notizie USA High 15/15, C 30/30, D 60/60, E 120/120, F 240/240, G solo NFP 50/30, H solo IPC 60/120, I solo FOMC.
- T2 anni, regola NFP: solo NFP con 50/30, 30/30, 60/60, 120/120 su 2004-2012, 2013-2026, tutto; cella di riferimento.
- T3 celle: kind {N10, N20, P2, P3} x SL {1,0; 1,5} x TP {2R; 3R} = 16 celle (filtro compressione sempre), F3 dal 2013 e NFP-regola 50/30 su tutto il periodo.
- T4 episodio: per la cella di riferimento F3-E: finestra del DD massimo di base, operazioni tolte dentro/fuori quella finestra, DD per blocchi di 3 anni (base contro filtrato), leave-one-out (DD togliendo UNA sola operazione fra quelle tolte).
- Controllo casuale: 2.000 rimozioni di pari numero, percentile del PF e del DD (DD: quota di estrazioni con DD piu alto del filtrato).

**Regola di verdetto (scritta prima, nessuna soglia cambiata):**
- Una cella e "DD CONVENIENTE" se DD filtrato < base, percentile DD >= 95 e R totale non peggio di -15%.
- "DD ROBUSTO" per Artu solo se TUTTE: (a) DD CONVENIENTE in >= 60% delle celle di T3 (F3); (b) DD CONVENIENTE nella cella di riferimento sia dal 2013 sia nei test pre-2013 NFP-regola (stesso segno del DD, perc >= 90 nel pre-2013 perche con meno operazioni tolte); (c) nel T4 nessun singolo episodio spiega > 50% della riduzione di DD (leave-one-out: nessuna singola operazione tolta riduce il DD di piu della meta della riduzione totale); (d) il costo in R resta <= 15% in A.
- Altrimenti: "EPISODIO / NON ROBUSTO": nessuna integrazione, il filtro resta spento.
- "PIU CONVENIENTE" sul PF: come regola del 09/12 (DeltaPF >= +0,10, R >= -15%, perc >= 95, entrambe le meta con segno +).

**Previsioni (scritte prima):**
- P1 (60%): il DD ridotto del 09/12 e spiegato da 1-2 operazioni tolte (leave-one-out: una sola operazione fa > 50% della riduzione).
- P2 (65%): nel pre-2013 NFP-regola il percentile DD < 90 nella cella di riferimento.
- P3 (65%): DD CONVENIENTE in meno del 40% delle 16 celle di T3.
- P4 (70%): finestre larghe (120/120 e 240/240) costano R oltre -25% senza ridurre il DD con perc >= 95.
- P5 (55%): la regola NFP combacia con il calendario >= 90% dei mesi 2013-2026.
- Verdetto atteso: EPISODIO / NON ROBUSTO (70%).

**Limiti dichiarati prima:** poche operazioni tolte in ogni cella (potenza bassa); il vantaggio vero dell'evitare le news (slippage, gap, allargamento dello spread) non e misurabile in un simulatore a 1 minuto con stop esatto; le celle di T3 sono varianti dello stesso motore (non indipendenti); Artu 2004-2012 con spread 0 nei dati FTMO (costo fisso 0,35); la regola FTMO sulle news in challenge/funded NON e verificata.
