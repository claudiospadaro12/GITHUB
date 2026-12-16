# Strategia Mida (scalping oro M1) - regole dalla guida di Antoaneta e piano di test (16/12/2026)

Fonte: `Strategia_Mida_guida_rapida.pdf` (riassunto della live del 10/12, interpretazione da trascrizione automatica; la guida stessa dice "se il documento ufficiale e' diverso, vale quello"). Testo estratto in `MIDA_GUIDA_ANTOANETA_TESTO_2026-12-16.txt`. La trascrizione completa della live (riga `RIGA_LIVE_MIDAS.txt`) resta la fonte primaria e va confrontata con la guida.

## Regole (stato)
| Punto | Regola | Stato |
|---|---|---|
| Mercato/TF | XAUUSD, grafico M1 con candele Heikin Ashi; direzione da M15 e H1 | DETTA |
| Trend M15 e H1 | massimi e minimi crescenti (long) / decrescenti (short) | DETTA, pivot non definiti (MANCANTE) |
| Supertrend M1 | periodo 10, moltiplicatore 3,5; colore a favore | DETTA |
| Medie M1 | 9, 21, 50 ordinate e "aperte", prezzo oltre; 200 come ostacolo | DETTA; "aperte/piatte" e "ostacolo vicino" MANCANTI (nessuna soglia) |
| Parabolic SAR M1 | 0,02 / 0,2, pallino dal lato del trend | DETTA |
| Cicli M1, M5, M15 | tutti e tre nella direzione | **INDICATORE PROPRIETARIO (area riservata): formula NON nota**; inizio del ciclo (cambio colore o passaggio dello zero) da chiarire |
| Stop vicino | 2-3 $ di distanza, 5 $ gia troppi | DETTA |
| Ingresso | a mercato alla chiusura della candela M1: (a) Supertrend si inverte a favore + 3 candele HA senza stoppino contrario [interpretazione da confermare], oppure (b) trend prosegue: il SAR torna a favore dopo un ritracciamento (niente tre candele) | DETTA, "tre stoppini" incerto |
| Stop iniziale | sul pallino del SAR + piccolo margine (margine non detto) | DETTA, margine MANCANTE |
| Gestione | a 1:1 (o poco prima) chiusura parziale 50% e stop in pari; poi stop sull'ultimo pallino ad ogni candela | DETTA ("poco prima" non definito) |
| Uscita | a 3R oppure appena il SAR passa dall'altra parte; "chiudere tutto a 3R o seguire il SAR?" aperto | DETTA, ambigua |
| Filtri di esclusione | contro M15/H1; Supertrend e medie piatti; M5 contrario; media 200 vicina; movimento gia partito da tempo | DETTI, nessuna soglia numerica (MANCANTI) |
| Orari (Italia) | 9:30-12:30 (asta di Londra 11:30) e 14:00-17:30; a lezione anche 9:00-11:30, 9:00-12:30, 8:30-11:30 di Londra | DETTA, incoerente |
| Rischio | ~1% (0,05 lotti con 1.000 EUR, 0,10 con 2.000 EUR); parziale richiede >= 0,02 lotti | DETTA |
| Obiettivo dichiarato | 80% di operazioni in profitto su 50 in demo | DICHIARATO, non verificato; esempi scelti a grafico formato in giornata molto direzionale |

## Cosa si puo automatizzare e cosa no
- 5 controlli su 6 sono formule note (trend multi-timeframe, Supertrend, medie, SAR, stop), con soglie da fissare.
- Il **ciclo** e' proprietario: senza la formula si puo solo provare un SOSTITUTO (es. concordanza del segno di una pendenza/oscillatore su M1, M5, M15) e dichiararlo tale: non e' la regola di Mida. Alternativa: leggere il valore del ciclo a schermo (screenshot) o chiedere la formula a chi lo fornisce.
- Filtri qualitativi ("piatto", "ostacolo vicino", "partito da tempo") vanno tradotti in soglie PRE-REGISTRATE (pendenza minima in ATR, distanza dalla 200 in ATR, ecc.).

## Rischio costi (calcolo prima di testare)
Stop 2-3 $ contro spread oro misurato 0,27-0,31 $ alla riapertura e commissione FTMO ~4,7 EUR/lotto a giro (~0,05 $/oncia): costo totale ~0,35-0,45 $ = **12-22% di R per operazione**. Precedenti nostri: oro M5/M1 a stop piccoli (IchiTrend, HARSI, MeanRevert) = costi 0,39-0,42R, PF netto 0,2-0,7. Il costo e' il primo ostacolo, prima ancora del ciclo.

## Criteri del test (scritti prima; nessun risultato visto)
Famiglia nuova: contatore prove Mida parte da 0. Stesse soglie di sempre, non abbassate.
- **Dati:** oro M1 con spread reale (FTMO export, riga 00:00 con tickvol > 2000 scartata); periodi: IS 2018-2022, OOS 2023-2024, hold-out 2025-26 solo riportato. Stop in dollari NON confrontabile fra regimi di prezzo: la cella primaria scala il tetto dello stop come `3 $ x prezzo/3650` (scelta mia, dichiarata); variante in dollari fissi come controllo.
- **Versioni:** V0 = 5 controlli + ingresso (a)/(b) senza ciclo; V1 = V0 + sostituto del ciclo (definito prima di vedere i dati: segno della pendenza EMA9 su M1, M5 e M15); V2 = V1 con uscita a 3R fisso; V3 = V1 con solo trail SAR dopo il parziale. Orari: finestre 9:30-12:30 e 14:00-17:30 italiane (server BCM = IT in inverno, IT-1 h in estate; FTMO = IT+1).
- **Costi:** spread misurato (0,30 $ fisso come base) + commissione 0,05 $/oncia a giro; prova costi x2.
- **Cancelli:** >= 200 operazioni IS; PF netto IS >= 1,25 e OOS >= 1,15; >= 70% anni positivi; plateau +-20% su Supertrend/medie/stop-margine (>= 70% dei vicini >= 1,15); ingressi casuali stessi orari/stessa uscita rango >= 95; costi x2 PF >= 1,10; weekend nullo (chiusura giornaliera nelle finestre); tick reali BCM 2024-07..2026-11 (rapporto con 1 minuto >= 0,75) per i finalisti.
## Previsioni (probabilita che accada)
P1 V0 supera i cancelli di PF netto IS/OOS: 10%. P2 V1 (con sostituto del ciclo) li supera: 12%. P3 PF LORDO IS > 1,05 in almeno una versione: 40%. P4 costo/R mediano >= 12%: 85%. P5 percentuale di operazioni in profitto >= 80% (qualunque versione, parziale conteggiato come profitto): 20%. P6 con parziale a 1R e BE la percentuale di "non perdenti" supera il 70%: 55% (effetto del BE, non edge). P7 rango casuale >= 95 per V1: 25%. P8 la tenuta cala a tick rispetto a 1 minuto di oltre il 25%: 60%.
## Passi
1. Riga LIVE_MIDAS -> zip trascrizione; io leggo e confronto con la guida (regole divergenti, soglie dette a voce, valore del ciclo).
2. Dati oro M1 con spread: servono sul server (export FTMO o `EXPORT_M1_FTMO_*.zip` gia sul PC).
3. Simulatore Python M1 (HA, Supertrend, SAR, medie, cicli sostituti) con i criteri sopra; se un candidato passa: EA MQL5 e tick nel tester BCM; poi set PROP/MEDIO/ALTO (venerdi, hard SL), nome di Claudio PRIMA dell'uso.
4. Regola fissa: se scartata -> `ea_triage_routine` per vedere se il PF si puo alzare.
Nessun consiglio su lotti; la tabella dei lotti della guida e' un calcolo del 1% con stop fisso, non una taglia consigliata da me.

---
## ADDENDUM 16/12 sera: versione V4 dalla live + ciclo ricostruito (scritto PRIMA di vedere qualsiasi risultato)
Dati arrivati: oro FTMO M1 2004-2026.11.18 (zip `ORO_M1_COMPATTO_20261216_184914`, 24 anni, 2014 senza nov-dic, 2004-2011 sessioni parziali; solo OHLC, nessuno spread); ciclo reale esportato dal tester BCM (non ridisegna) ma formula solo ricostruita (segno uguale 92-93%, pendenza 89%).
**Definizioni V4 (sostituiscono V0-V3 dove diverse; contatore prove Mida = 5 versioni):**
- Orologio server FTMO (NY+7). Finestre di INGRESSO 10:00-13:30 e 15:00-18:30 server (= 9:00-12:30 e 14:00-17:30 italiane, dalla live); tutte le posizioni chiuse a 19:00 server (nessuna notte/weekend). Periodi: IS 2018-2022, OOS 2023-2024, hold-out 2025-2026.11 solo riportato.
- Indicatori su prezzi standard (non HA): Supertrend 10/3,5 (ATR RMA), SAR 0,02/0,2, EMA 9/21/50/200 su M1; trend M15 e H1 = ultimo massimo e ultimo minimo di pivot (2 barre per lato, confermati con ritardo) entrambi crescenti (long) o decrescenti (short); ciclo = composito ricostruito: media pesata dei 4 stocastici (5/3/4,1; 14/3/2,5; 45/14/1,0; 75/20/4,0, %K con SMA di `Slow`) meno la sua SMA(9), calcolato su M1, M5 e M15 e letto sull'ultima barra CHIUSA del timeframe al momento della decisione.
- **Segnale (V4a):** alla chiusura di una barra M1 il SAR passa a favore (flip) con Supertrend M1 a favore, EMA9>21>50 (long; speculare short), trend M15 e H1 concordi, cicli M1+M5+M15 TUTTI col segno della direzione, EMA200 non dal lato dell'obiettivo a meno di 3 R di distanza (ostacolo). Ingresso all'apertura della barra successiva; stop = pallino SAR della nuova barra + margine 0,10 $; R = distanza ingresso-stop, saltato se R > 3 $ x prezzo/3650 (tetto) o R < 0,5 $ x prezzo/3650.
- **Gestione:** parziale 50% a +1R e stop in pari; poi stop che segue il SAR (solo in avanzamento); resto a 3R oppure stop. Nella stessa barra: prima lo stop iniziale (basso/alto), poi parziale, poi BE. Gap: fill all'apertura se oltre lo stop. Costi: 0,35 $/oncia a giro (spread 0,30 + commissione 0,05) per tutta la posizione; prova x2.
- **Versioni:** V4a = sopra; V4b = ciclo M5 libero (solo M1 e M15); V4c = nessun ciclo (isola il contributo del ciclo); V4d = ciclo = pendenza (non segno) su M1, M5, M15; V4e = V4a con uscita 3R fisso senza parziale.
- **Cancelli (invariati, soglie non abbassate):** >= 200 operazioni IS; PF netto IS >= 1,25 e OOS >= 1,15; >= 70% anni positivi; plateau +-20% (Supertrend 2,8/4,2 e periodo 8/12, EMA 7-17-40 e 11-25-60, SAR step 0,016/0,024, tetto stop 2,4/3,6 $) con >= 70% dei vicini PF >= 1,15; controllo ingressi casuali (stesse finestre, stesso stato dei filtri senza flip e senza ciclo, 300 estrazioni di pari numero, stessa gestione) rango >= 95; costi x2 PF >= 1,10; solo i finalisti vanno a tick BCM.
**Previsioni (probabilita che accada):** P1 V4a supera PF IS/OOS: 10%. P2 PF lordo IS di V4a > 1,05: 45%. P3 il ciclo aggiunge >= 0,10 di PF IS rispetto a V4c: 40%. P4 costo/R mediano >= 12%: 85%. P5 operazioni con netto > 0 >= 80%: 20%. P6 non perdenti (parziale incluso) > 70%: 55%. P7 rango casuale V4a >= 95: 20%. P8 >= 200 operazioni IS per V4a: 75%. P9 PF OOS di V4a scende di oltre 0,15 rispetto all'IS: 55%. P10 il tetto dello stop scarta > 30% dei segnali: 50%.
