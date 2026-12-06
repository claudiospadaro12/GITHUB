# UBS R29 - Dow nostro (variante V5 di g): RISULTATO (06/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR29_20261206_1825`, 10/10 passate valide (US30F_T 1 minuto 2020-01..2026-11, deposito 80.000, qualita 98%; tick reali U30USD_T 2025-26, qualita 100%). Parser `backtest_pipeline/ubs_r29_parse.py`, analisi `ubs_r29_analisi.py`, dati `UBS_NOTTE/ANALISI_R29_2026-12-06.csv`. Criteri e previsioni scritti prima: `UBS_R29_CRITERI_2026-12-06.md`.

| passata | lotto mediano | op | PF | netto | DD equity su 80k | peggior giorno chiuso | peggior operazione | durata max (h) | weekend |
|---|---|---|---|---|---|---|---|---|---|
| CTRL (V5 originale 0,1) | 0,1 | 296 | 3,76 | +959 | 0,15% | -0,08% | -62 | 131 | 10 |
| MEDIO_N (nessuna protezione) | **3,2** | 296 | 3,41 | +29.674 | 5,90% | -2,83% | -2.267 | 131 | 10 |
| MEDIO_H60 / MEDIO_H90 | 3,2 | 296 | 3,41 | +29.674 | 5,90% | -2,83% | -2.267 | 131 | 10 |
| MEDIO_F0 (venerdi 20:30) | 3,2 | 295 | 2,76 | +26.510 | 6,79% | -2,83% | -2.267 | 96 | 4 |
| **MEDIO_F60** (venerdi + hard SL 60000) | 3,2 | 295 | **2,76** | +26.510 | **6,79%** | -2,83% | -2.267 | 96 | 4 |
| **PROP_F60** | 2,0 | 295 | 2,78 | +16.510 | **4,17%** | -1,71% | -1.372 | 96 | 4 |
| **ALTO_F60** | 4,0 | 295 | 2,77 | +33.379 | **8,43%** | -3,50% | -2.803 | 96 | 4 |
| CTRL tick 2025-26 | 0,1 | 103 | 2,33 | +293 | 0,17% | | -82 | | |
| **MEDIO_F60 tick** | 2,5 | 103 | **2,00** | +6.525 | 4,35% | -2,61% | -2.284 | 96 | 2 |

PF per anno (MEDIO_F60): 2020 1,9 / 2021 0,9 / 2022 1,7 / 2023 4,4 / 2024 5,6 / 2025 10,1 / 2026 4,2 (6 anni su 7 positivi; il 2021 e negativo). Senza venerdi il 2021 era 1,1.

## Cancelli
1. **Controllo:** PASSA. CTRL 296 op PF 3,76 (R14 anno per anno: 301 / 3,79); CTRL tick **2,33 / 103 op, identico a R13**.
2. **Linearita dei lotti:** NON rispettata alla lettera e **scoperta:** il lotto reale e **0,8 x StartLots** (MEDIO 4,0 -> 3,2; PROP 2,5 -> 2,0; ALTO 5,0 -> 4,0) e scala col prezzo (a tick 2025-26, indice piu alto: 2,5 lotti). Rispetto al lotto vero il netto e proporzionale (MEDIO_N 29.674 contro CTRL 959 x 32 = 30.700: -3,3%). Il criterio scritto "40 x CTRL e lotto = StartLots" non era giusto; i DD e il netto qui sotto sono comunque misurati con i set reali.
3. **Hard SL:** **identico al centesimo (MEDIO_H60 = H90 = N): l'EA ha gia uno stop vero sul broker** (nel report ogni ordine di ingresso porta SL e TP, ~576 punti di stop con V5: es. 2020-01-08 buy 4,1 lotti SL 27.773,93 TP 28.767,86): il parametro `VirtualSL_Safety_Hardstop_dist` e ridondante. L'analisi delle escursioni contrarie dei trade 2020-26 (p90 244 punti, max 863; molti rientri) resta valida per dire che stop piu stretti di quello del set (300-500 punti) distruggerebbero il PF, ma R29 non li ha provati. Il hard SL 60000 resta nel set come rete di sicurezza innocua. Perdita massima di una operazione misurata: -2.267 (2,8% di 80k) a 3,2 lotti.
4. **Venerdi (20:30 server BCM):** PASSA con costo: PF 3,41 -> 2,76 (-19%), netto -11%, DD chiuso 2.748 -> 3.465 (+26%), operazioni 296 -> 295 (si perde 1 sola operazione, ma le uscite dei trade lunghi cambiano: durata massima 131 -> 96 h). Posizioni nel weekend 10 -> 4: i 4 residui sono 2 ingressi della domenica sera (apertura del mercato, non attraversano niente) e **2 operazioni attorno al Venerdi Santo (2021-04-02 e giovedi 2026-04-02): casi per FestiviGuard**.
5. **DD su 80.000:** PASSA: PROP 4,17% (1,39 x l'obiettivo 3%), MEDIO 6,79% (1,13 x 6%), ALTO 8,43% (0,84 x 10%); ordine PROP < MEDIO < ALTO; peggior giorno 1,71 / 2,83 / 3,50% (sotto il 5%; ALTO sotto anche il 4%).
6. **Tick:** PASSA: MEDIO_F60 PF 2,00 su 103 op, rapporto con il controllo 0,86; DD 4,35% (lotto 2,5).

## Previsioni: 6 su 7 giuste
P1 giusta, P2 giusta (H60 identico), P3 giusta, P4 giusta (con costo: PF -19%), P5 giusta (peggior giorno MEDIO 2,83%), P6 giusta (tick 2,00), **P7 DD di ALTO entro 1,6 x: giusta, ma le tre taglie hanno un lotto vero pari a 0,8 x StartLots** (il mio errore di lettura: previsione sull'ordine di grandezza giusta per caso, StartLots non e il lotto).

## Letture e limiti
- **Il Dow nostro regge i cancelli.** Il PF per anno e molto piu alto negli ultimi 3 anni (2023-26) che nel 2020-22 (1,7-1,9): attenzione al regime (il set e di Wim, ottimizzato su 2020-23: replica, non fuori campione).
- Il **venerdi costa il 19% di PF** e il 2021 diventa negativo: per FTMO Standard (funded) e necessario; per la fase Challenge/Verification il weekend e ammesso (FAQ FTMO): la versione senza venerdi (MEDIO_N) e piu forte ma NON e quella rilasciata.
- 1 minuto e M15: sul feed BCM a tick (2025-26) PF 2,00 con il venerdi contro 3,41 a 1 minuto (la finestra e diversa: 2025-26 contro 2020-26).
- Set rilasciati: `forward_demo/DOW_NOSTRO_SET/DowNostro_{PROP,MEDIO,ALTO}.set` = ESATTAMENTE le configurazioni provate (verificato byte per byte), magic 984011/12/13, commento provvisorio `DowNostro PROP/MEDIO/ALTO` (**nome da decidere prima dell'uso**); `FTMO/` con `US30.cash` e venerdi 21:30 NON provati (simbolo FTMO, tick size e licenza UBS da verificare sul terminale).
- FestiviGuard v1.02: i magic 984011-984013 sono nell'ambito ORO (sempre inclusi: indici chiusi nei festivi USA e Venerdi Santo). Nessun consiglio su taglie.
