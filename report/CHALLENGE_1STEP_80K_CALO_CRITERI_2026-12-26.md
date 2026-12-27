# 1 Step 80k con indici in calo (finestra ottobre 2021 - dicembre 2022): criteri e previsioni (26/12/2026, scritti PRIMA di eseguire)

Domanda di Claudio: le combinazioni "piu robuste" (`CHALLENGE_1STEP_80K_ROBUSTA_RISULTATI_2026-12-26.md`) reggono in una finestra con indici in calo? Nel 2022 il Nasdaq ha perso circa il 33%, il Dow il 21,6% nell'episodio 04/01-30/09, Tesla circa il 65%, l'oro e rimasto laterale.

## Dati
- Gambe dai report del tester a 1 minuto (stesse sorgenti gia usate nelle altre prove): LoryDaq da R106 (`NASUSD_F_T`, storico importato, spread fisso, set MEDIO; PROP = 0,5 x e ALTO = 1,656 x per linearita dichiarata), NasLory da R44, DowCla da R29, ScalpTommy da R63 (W1), DowMax da R95 (W1), YenZoe da R27, Emily da R25, Stefy da R37, JackTsla/ArtùTsla da R68 (finestra A, versione per stagione).
- Prezzi M1 per il flottante: US30F_T, USDJPY, TSLAD_T gia in mano (2021-2022); oro FTMO compatto; **Nasdaq: serve l'export di `NASUSD_F_T` 2021-2022 dal PC dei backtest (riga `RIGA_EXPORT_M1_NASF.txt`), non ancora arrivato**.
- Zoe e Artu: simulatori Python su oro FTMO dal 01/10/2021, stessi parametri; slippage come scenari B (media) e C (stress) del 26/12.

## Test
Partenze settimanali dal 04/10/2021 al 27/06/2022 (39), orizzonte fino al 30/12/2022 (minimo 6 mesi, NON 12: la finestra e piu corta). Stesse regole: +10% = 88.000, giornaliero 3% (giorno server FTMO, flottante incluso), Guardian 2,8%, 10% statico, Guardian totale 9,5%. Combinazioni provate: le 40 piu robuste del 26/12 + le prime 3 della tabella + varianti in cui LoryDaq e sostituito da NasLory o YenZoe (stessi altri EA e profili). Esito per ogni combinazione: passate, fallite, non finite entro l'orizzonte, giorni mediani fra le passate, giorno peggiore e DD chiuso massimo, in B e in C.

## Ordinamento "piu robusta in un calo"
(1) 0 fallite in B e C; (2) quota di partenze completate entro l'orizzonte (piu alta); (3) giorni mediani. Le non finite si dichiarano e NON sono equiparate alle passate.

## Previsioni
- P1: la prima delle tre combinazioni "piu robuste" ha 0 fallite in B e C nella finestra in calo: 55%.
- P2: completa almeno il 90% delle partenze entro l'orizzonte in B: 40%.
- P3: i giorni mediani sono almeno 1,5 volte quelli della finestra in rialzo (in B): 70%.
- P4: almeno una delle tre ha qualche fallita in C: 45%.
- P5: la versione senza ALTO (piu prudente) completa piu partenze di quella con ScalpTommy ALTO: 55%.
- P6: sostituire LoryDaq con NasLory o YenZoe migliora la quota di completate: 50%.
- P7: le combinazioni senza gambe su Nasdaq completano di piu di quelle con LoryDaq e NasLory insieme: 60%.

## Limiti dichiarati prima
Finestra di 15 mesi (non 25), orizzonte minimo 6 mesi, un solo mercato in calo (2022), LoryDaq su storico importato con spread fisso e lotto non scalato (R106), il Dow del 2022 scende meno dell'episodio Nasdaq, nessun ribasso del Dow come il Covid 2020. Nessun consiglio su taglie.

## ADDENDUM 1 (26/12, scritto prima di eseguire): PROVA PARZIALE senza gambe sul Nasdaq
L'export del Nasdaq non e ancora arrivato (il PC e occupato con la R115). Si esegue SUBITO la parte che non ne ha bisogno: tutte le combinazioni con le sole gambe Dow (DowCla, DowMax, ScalpTommy), YenZoe, Emily, Stefy, JackTsla, ArtùTsla piu Zoe/Artu (max 6 EA, PROP/MEDIO/ALTO fino a 4 gambe, PROP/MEDIO fino a 6), partenze settimanali 04/10/2021-27/06/2022 (39), orizzonte fino al 30/12/2022, scenari A (senza slippage), B (media), C (stress). Prezzi M1 2021-2022 di US30F_T, USDJPY, TSLAD_T e oro FTMO gia in mano. Ammessa = 0 fallite in G, GAP, senza Guardian, in B e C. Confronto con la finestra in rialzo: le combinazioni "senza LoryDaq" equivalenti alle tre robuste (stessi profili, LoryDaq tolto) nelle due finestre. Previsioni:
- P8: almeno una combinazione ammessa in B e C nel calo: 75%.
- P9: fra le ammesse in B e C nel calo, la mediana migliore dei giorni e almeno 1,3 volte quella del rialzo per la stessa combinazione: 65%.
- P10: i tre equivalenti senza LoryDaq hanno almeno una fallita nel calo in C: 45%.
- P11: le combinazioni con Emily/Stefy hanno piu non finite delle combinazioni senza oro UBS nel calo: 60%.
- P12: ScalpTommy ALTO e piu penalizzato nel calo (meno ammessa) di ScalpTommy MEDIO: 50%.
Limiti: il Nasdaq (LoryDaq, NasLory) resta fuori finche non arriva l'export; finestra di 15 mesi, orizzonte minimo 6 mesi.

## ADDENDUM 2 (27/12, scritto PRIMA di eseguire): export del Nasdaq arrivato, prova COMPLETA con LoryDaq e NasLory
Zip ricevuti `EXPORT_M1_NASF_20261226_224745` (NASUSD_F_T M1 2021-2022: 342.946 e ~342.500 righe, errori 0, settimane vuote 0, 2021.01.04-2022.12.30, spread fisso 180 punti) e il suo log console. Prezzi per il flottante dei due set Nasdaq.
Gambe: LoryDaq = R106 (LD20 per il 2021 e LD22 per il 2022, set MEDIO_F; PROP = 0,5x, ALTO = 1,656x per linearita dichiarata); NasLory = R44 (PROP/MEDIO/ALTO 2020-21 e 2022, set v2 con venerdi del tester). Slippage Nasdaq come B/C del 26/12 (classe US100). Stesse partenze (39, 04/10/2021-27/06/2022), stesse regole (+10%, giornaliero 3%, Guardian 2,8%, 10% statico).
Combinazioni: tutte quelle con <= 4 gambe fra 10 (LoryDaq, NasLory, DowCla, DowMax, ScalpTommy, Emily, YenZoe, Stefy, Jack, Artu) PROP/MEDIO/ALTO x 11 combinazioni Zoe/Artu, piu le 4 'piu robuste' del rialzo e le loro sostituzioni (LoryDaq -> NasLory / YenZoe; LoryDaq + NasLory insieme). Ordinamento come prima: 0 fallite in A, B, C; poi quota di completate in C; poi giorni mediani.
Previsioni: P13 le 4 'piu robuste' con LoryDaq completano in C almeno quanto i loro equivalenti senza Nasdaq: 50%. P14 sostituire LoryDaq con NasLory migliora la quota completata in C: 60%. P15 la migliore del calo contiene almeno una gamba Nasdaq: 55%. P16 ingressi dentro la barra M1 (G0) >= 90% per LoryDaq e NasLory: 60%. P17 almeno una delle 4 'piu robuste' resta a 0 fallite in A, B e C nel calo: 45%.
Limiti: Nasdaq con spread fisso 1,80 e set in punti non scalato al prezzo (2021-22 prezzi 10.000-16.000: i lotti reali risultano piu alti del 2024-26, DD piu alti); LoryDaq da R106 (2021-22 dentro l'IS di Wim); le gambe Nasdaq del 2022 sono nel regime in cui R106 le ha trovate positive (PF 1,40-1,43): il calo e la prova sulla DIREZIONE dell'indice, non sull'edge. Nessun consiglio su taglie.

## ADDENDUM 3 (27/12/2026, scritto PRIMA di eseguire): perdita massima TRAILING e Consistency 50% del 1 Step vero

**Perche:** nei test del 26-27/12 la perdita massima era assunta STATICA (B0 meno 10%) e la Consistency non c'era. Regole ufficiali lette il 26/12: perdita massima = limite trailing a fine giornata (il piu alto saldo di fine giorno meno 10% di B0, solo in salita), giornaliero 3%, Consistency 50% (il giorno migliore <= 50% del profitto totale per PASSARE; se non vale si continua a operare).

**Simulatore:** `c1t_sim.c` (nuovo, stessa logica di `c1s_sim1.c`: scenari G esatto / GAP / NOG, Guardian giornaliero 2,8%, Guardian totale = 0,5% sopra il limite) con due interruttori: trail (limite = max(B0, saldo piu alto di fine giorno) - 10% B0, non limitato a B0; ipotesi dichiarata: il tetto del limite non e verificato) e cons (passa solo se E >= +10% e giorno migliore <= 50% del profitto totale; altrimenti si continua fino a fine dati). Quattro modalita in G: S (statica senza consistency = controllo che deve riprodurre i risultati del 27/12), T, C, TC; in TC anche GAP e NOG. Stessi dati: serie `bear2_<A,B,C>` (39 partenze settimanali 04/10/2021-27/06/2022, orizzonte fino al 30/12/2022, 227.656 varianti) e, per il rialzo, `legs_<A,B,C>` (57 partenze, 26/09/2024-31/10/2026, 464.090 varianti). Nessuna soglia cambiata.

**Ammessa (come prima):** 0 fallite in A, B, C e in G, GAP, NOG con la modalita TC; nel rialzo anche tutte le partenze passate. Classifica: quota completate in C poi giorni mediani. Metrica nuova: "quasi-bloccate" = obiettivo +10% raggiunto ma non passato per la consistency.

**Previsioni (probabilita che si verifichino):**
- P18: le ammesse del calo in TC sono meno del 70% di quelle in S (13.300): 60%.
- P19: la mediana dei giorni per passare della migliore combinazione (Lory PROP + Tommy ALTO + YenZoe PROP + Jack MEDIO, Artu 0,9) sale di almeno il 10%: 70%.
- P20: almeno una delle 4 combinazioni "robuste" del rialzo (R1-R4) ha piu fallite in B in TC che in S: 55%.
- P21: la migliore combinazione resta con 0 fallite e >= 90% completate in C in TC: 40%.
- P22: l'effetto della consistency sulla quota completata e piu grande di quello del trailing: 65%.
- P23: nel rialzo, la "prima per regola" e la "piu prudente" del 26/12 restano con 0 fallite e tutte le partenze passate in B e C in TC: 45%.

**Limiti dichiarati:** 39 e 57 partenze sovrapposte, una sola finestra in calo (15 mesi), tetto del limite trailing e Best Day non verificati sul conto reale, flottante dell'oro 2021-22 poco affidabile, set Nasdaq in punti non scalati al prezzo.
