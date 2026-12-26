# FTMO 1 Step (perdita trailing + consistency 50%) contro iFunds: risultati (26/12/2026)

Criteri e previsioni scritti prima: `CONFRONTO_1STEP_IFUNDS_CRITERI_2026-12-26.md`. Script: `backtest_runner/simulatore/ft1s_sim.c`, `ft1s_drive.py`, `ft1s_analisi.py`; uscita completa `CONFRONTO_1STEP_IFUNDS_OUTPUT_2026-12-26.txt`; prime 300 ammesse per modalita `CONFRONTO_1STEP_IFUNDS_TOP300_2026-12-26.csv`. Nessun consiglio di acquisto o di taglie: decide Claudio.

## Cosa e cambiato rispetto alle simulazioni 1 Step del 26/12 mattina
Le simulazioni precedenti assumevano perdita massima statica e nessuna consistency. Quelle nuove usano le regole ufficiali: limite trailing a fine giornata (il saldo piu alto a mezzanotte alza il limite, fino a 90% del capitale + utili) e Consistency 50% sia per passare la Challenge sia per ogni prelievo. 121.473 varianti nel rialzo (23.815 comuni a rialzo, calo e iFunds, perche nel calo mancano LoryDaq e NasLory), 13 partenze nel rialzo e 6 nel calo (mensili), orizzonte 365 giorni, slippage B (medio) e C (stress). Nota: tutte le varianti includono Zoe o Artu (il profilo "nessun EA nostro" non e nel confronto), quindi "con EA nostro da zero" non discrimina.

## Risultati

### 1) Quanto pesano le due regole nuove (stesse serie, quattro modalita)
Numero di (combinazione x k) "ammesse robuste" (violazioni <= 10% in B e <= 25% in C nel rialzo; <= 34% in B e C nel calo):

| Modalita | rialzo | calo | rialzo + calo |
|---|---|---|---|
| S0 (statico, nessuna consistency = ipotesi vecchia) | 71.115 | 12.493 | 12.429 |
| solo trailing | 64.485 | 9.283 | 9.228 |
| solo consistency | 72.963 | 12.620 | 12.570 |
| **TC (regola vera)** | **63.196** | **9.283** | **9.228** |

Il limite trailing e quello che restringe le combinazioni robuste (-11% nel rialzo, -26% nel calo con la regola vera); la consistency non toglie combinazioni ma ritarda/riduce gli incassi: perdita media di incasso mediano (rialzo B, ammesse S0) solo trailing 0,13 punti % del conto, solo consistency 1,57, entrambe 1,72.

Tempo per passare la Challenge (rialzo B, mediana su tutte le combinazioni): invariato con k <= 2 (240 / 183 / 141 / 96 / 70 giorni per k 0,5-2,0 contro 240 / 183 / 141 / 95 / 67 con la regola vera); con k = 3 sale di poco (42 -> 43 giorni, rapporto mediano 1,05). Quota di combinazioni con almeno una partenza che raggiunge l'obiettivo ma non passa entro 365 giorni (bloccata dalla consistency, o poi fermata): 0% fino a k = 1; 1% a k = 1,5; 10% a k = 2; 45% a k = 3; fra le ammesse robuste la quota di partenze bloccate ha mediana 0% e 90 percentile 0% a ogni k.

### 2) Combinazione-scheletro (DowCla MEDIO + DowMax PROP + ScalpTommy ALTO + YenZoe MEDIO + Artu 0,9%, k = 1), incasso mediano a 365 giorni in % del conto, lordo prima dei costi
| Piattaforma | rialzo B | rialzo C | calo B | calo C |
|---|---|---|---|---|
| **FTMO 1 Step (TC)** | 22,3% (passa in 98 giorni, primo prelievo giorno 179) | 17,2% | 0,0% (0,9% medio) | 0,0% |
| 1 Step con regole vecchie (S0) | 22,9% | 19,9% | 4,0% | 0,0% |
| FTMO 2 Step (26/12) | 15,7% | 12,7% | 0,2% | 0,0% |
| iFunds DD 6% (split 80%) | 29,8% | 26,4% | 13,4% | 8,1% |
| iFunds DD 10% (split 50%) | 18,6% | 16,5% | 8,4% | 5,1% |
Violazioni 0% ovunque per questa combinazione. Nel calo la Challenge 1 Step non produce incassi (la fase 1 con 10% di target non finisce o finisce tardi, passaggio in 180 giorni e nessun prelievo).

### 3) Migliori combinazioni robuste (rialzo + calo)
- **FTMO 1 Step TC:** 9.228 ammesse; la migliore DowCla ALTO + DowMax PROP + ScalpTommy MEDIO + YenZoe MEDIO + Artu 0,9% con k = 2: rialzo B 34,9% / C 27,9% (passa in 52 giorni, primo prelievo giorno 150, 100% arriva al conto FTMO); calo 10,4% / 3,2% con violazioni 0% / 33% (due partenze su sei in C). Con la regola vecchia S0 la migliore sarebbe 47,0% (rialzo B): la regola trailing + consistency toglie circa un quarto dell'incasso delle migliori.
- **iFunds:** DD 6% migliore 29,8% / 26,4% (k = 1, calo 13,4% / 8,1%, 0 violazioni); DD 8% 30,7% / 26,1% (k = 1,5, calo 15,5 / 9,7); DD 10% 34,1% / 29,0% (k = 2, calo 17,2 / 10,7, 0 violazioni).
- Ammesse robuste nel calo: 1 Step TC 9.283; iFunds 6% 4.059, 7% 5.637, 8% 7.418, 10% 11.087.

### 4) Tempi e costi (non simulati per iFunds, dichiarati)
- Primo incasso: iFunds dal primo mese (la simulazione preleva a fine mese); FTMO 1 Step dopo la Challenge piu il mese successivo, giorno 150-180 con le combinazioni migliori.
- Costo: iFunds quota non rimborsabile circa 6% della taglia (Pro 25k $1.600, Expert 50k $3.000, Master 85k $5.000, letti il 26/12); FTMO 1 Step prezzo NON letto, rimborso del 100% al primo prelievo (dichiarato da FTMO), reward 90%.
- Netto sull'esempio dello scheletro k = 1 nel rialzo B: iFunds-6% 29,8% - circa 6% = circa 24%; 1 Step 22,3% prima della quota (rimborsata al primo prelievo); nel calo iFunds-6% 13,4% - 6% = circa 7%, 1 Step circa 0 con quota persa se non si arriva al prelievo. Stima dalle mie cifre lorde, non una simulazione di costi.

## Previsioni (scritte prima), valutazione
- P1 (65%): TC/S0 rialzo <= 0,70 -> **sbagliata** (0,89).
- P2 (55%): trailing pesa piu della consistency sull'incasso -> **sbagliata** (0,13 contro 1,57 punti): il peso e della consistency.
- P3 (60%): per k >= 2 tempo di passaggio TC >= +20% -> **sbagliata** (rapporto 1,00-1,05).
- P4 (55%): ammesse nel calo TC < meta di S0 -> **sbagliata** (0,74).
- P5 (60%): scheletro 1 Step TC piu alto del 2 Step (15,7%) -> **giusta** (22,3%).
- P6 (70%): iFunds-6% piu alto del 1 Step TC sullo scheletro -> **giusta** (29,8% contro 22,3%).
- P7 (70%): ammesse nel calo di iFunds piu numerose di 1 Step TC -> **sbagliata a meta**: vero solo per DD 10% (11.087 contro 9.283), falso per 6% e 8% (4.059 e 7.418); conto come sbagliata.
Punteggio 2 su 7.

## Lettura (nessun consiglio)
- Le due regole nuove del 1 Step riducono le combinazioni robuste di circa un quarto nel calo e tolgono circa il 25% all'incasso delle combinazioni migliori; sulle combinazioni prudenti pesano poco. Il limite trailing non e il problema principale per flotte a drawdown basso; lo e la consistency sui prelievi (incasso mensile piccolo, giorno migliore grande).
- Stesse serie, stessa combinazione: nel rialzo iFunds-6% incassa di piu del 1 Step e inizia dal primo mese; nel calo iFunds incassa e il 1 Step no (la Challenge richiede +10% e non arriva). Con DD 10% iFunds e simile al 1 Step nel rialzo (18,6% contro 22,3% sullo scheletro, 34,1% contro 34,9% sulle migliori) e meglio nel calo.
- I vantaggi del 1 Step sono altri: 90% di split, rimborso della quota al primo prelievo, nessuna ambiguita sui contratti (regole scritte nelle T&C e nei Trading Objectives), reputazione consolidata; svantaggi: solo Standard (weekend e news ristretti sul conto FTMO), nessuna taglia da 80.000 (50k o 100k), quota non letta, necessita di fare una Challenge con 10% di target.
- I rischi di iFunds restano quelli gia scritti: T&C che parlano di trading simulato con reward discrezionale, contraddizioni su split e giornaliero, societa a Saint Lucia con foro UAE, bonus/cashback che ricalcolano il DD, recensioni da leggere meglio. Nulla di questo e nella simulazione.

## Limiti
13 partenze nel rialzo (anche loro non indipendenti) e 6 nel calo; una sola finestra di 14 mesi con oro e indici USA in rialzo; serie giornaliere (Zoe/Artu a minimo sommato, prudente); Best Day sul P&L giornaliero della serie (equity), non sulle operazioni chiuse; JackTsla, ArtuTsla, GoldichiClau, ClauBigben non inclusi; slippage oro da 8-10 fill; funded Standard (weekend, news) non modellato; split iFunds contraddittorio nei documenti (si usano i valori della FAQ); 1 Step: daily 3% letto dalla pagina Trading Objectives (la pagina "How it works" riporta un esempio al 5%, da confermare con FTMO prima di scegliere); prezzi 1 Step non letti.
