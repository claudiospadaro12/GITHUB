# 1 Step 80k con indici in calo, prova COMPLETA con LoryDaq e NasLory (27/12/2026)

**Cosa misura:** le combinazioni di EA reggono la sfida da +10% (giornaliero 3%, perdita massima 10% statica, Guardian 2,8%) se partono in un periodo di calo (04/10/2021-27/06/2022, 39 partenze settimanali, orizzonte fino al 30/12/2022), ora CON i due set sul Nasdaq. Criteri e previsioni scritti prima: `CHALLENGE_1STEP_80K_CALO_CRITERI_2026-12-26.md` (Addendum 2). Script `backtest_runner/simulatore/c1s_build_bear2.py`, `c1s_drive_bear2.py`, `c1s_an_bear2.py`; classifica `CHALLENGE_1STEP_80K_CALO_TOP300_2026-12-27.csv`.

## Dati
- Export Nasdaq `NASUSD_F_T` M1 2021-2022 ricevuto (342.946 righe nel 2021, ~342.500 nel 2022, 0 errori, 0 settimane vuote, spread fisso 1,80).
- LoryDaq da R106 (LD20 + LD22, MEDIO; PROP 0,5x e ALTO 1,656x per linearita dichiarata), NasLory da R44 (PROP/MEDIO/ALTO 2020-21 e 2022).
- 227.656 varianti (<= 4 gambe fra 10, PROP/MEDIO/ALTO, x 11 combinazioni Zoe/Artu, + le 4 'piu robuste' e le loro sostituzioni); scenari A (nessuno slippage), B (media dei fill), C (90 percentile).
- Ingressi dentro la barra M1 (G0): LoryDaq 165/166, NasLory 111/111 (oro Emily/Stefy solo 54-58%, limite noto).

## Risultati
**Le 4 'piu robuste' del rialzo, nel calo (B / C: passate, non finite, fallite su 39):**
| Combinazione (Zoe/Artu) | B | C |
|---|---|---|
| LoryDaq P + DowCla P + DowMax M + ScalpTommy A (1,3/0,9) | 31/5/3 | 1/22/16 |
| LoryDaq P + DowCla P + ScalpTommy A + Jack P (1,3/0,9) | 35/4/0 | 3/31/5 |
| LoryDaq P + DowCla P + ScalpTommy M + Jack M + Artu P (0,9/0) | 27/12/0 | 1/38/0 |
| LoryDaq P + DowCla P + ScalpTommy M + Jack M (0,9/0,9) | 31/8/0 | 1/38/0 |
Le prime due hanno fallite (nel calo il Guardian chiude e il conto cala fino al 10%), le ultime due 0 fallite ma in C quasi nessuna arriva a +10% entro l'orizzonte (non finite 38/39). Sostituzioni: NasLory al posto di LoryDaq completa di piu in C in 3 casi su 4 (9-10 passate contro 1-3), peggio nel primo (0 contro 1).

**Classifica con 0 fallite in A, B, C e giorno peggiore flottante <= 2,5% (7.473 ammesse):** la migliore completa 97% delle partenze in C: LoryDaq PROP + ScalpTommy ALTO + YenZoe PROP + JackTsla MEDIO, Zoe 0 / Artu 0,9 (B 100% in 114 giorni mediani, C 97% in 159, giorno peggiore 2,42%, DD chiuso 9,1%). Senza gambe Nasdaq la migliore con lo stesso tetto completa 87% (129-139 giorni, DD 8,6-10,1%). Con il tetto piu stretto (giorno peggiore <= 2,0% e DD <= 5%): NasLory PROP + JackTsla ALTO + ArtuTsla PROP, Artu 0,5 completa 74% in C (130 giorni) contro 67% senza Nasdaq. Nessuna combinazione con tetto <= 2,0% completa il 75% in C.
Senza il tetto sul giorno peggiore sale al 100% (LoryDaq M + NasLory M + ScalpTommy A + Jack A, Artu 0,5: 88 giorni) ma con giorno peggiore 4,1% prima del Guardian: regge solo se il Guardian chiude davvero.

## Lettura onesta
- Le gambe Nasdaq nel calo non fanno male e aiutano un po' (87% -> 97% di completate a pari rischio), ma il 2022 e una finestra in cui R106/R44 hanno PF positivi: e una prova sulla direzione dell'indice, non sull'edge.
- Le 'piu robuste' del rialzo NON sono le piu robuste nel calo: due su quattro hanno fallite e due non arrivano al +10% in orizzonte se lo slippage e al 90 percentile. La robustezza dipende dal regime.
- Con slippage a 90 percentile (C) le combinazioni 'prudenti' restano quasi tutte in corsa senza fallire ma troppo lente.

## Previsioni (Addendum 2): 3 giuste su 5
- P13 (le 4 con LoryDaq completano in C almeno quanto senza Nasdaq): mista (aggregato 6 contro 5 passate, ma non per ciascuna: l'ultima 1 contro 2).
- P14 (NasLory al posto di LoryDaq migliora): giusta (3 su 4).
- P15 (la migliore del calo contiene una gamba Nasdaq): giusta (tutte le prime 10).
- P16 (ingressi in barra >= 90%): giusta (99,4% e 100%).
- P17 (almeno una delle 4 resta a 0 fallite in A, B, C, 45%): avvenuta (la terza e la quarta), quindi sbagliata.

## Limiti
Finestra di 15 mesi e orizzonte minimo di 6 mesi, un solo anno in calo (2022), spread Nasdaq fisso e set in punti non scalato al prezzo (10.000-16.000), oro flottante poco affidabile (G0 54-58%) per Emily/Stefy, 1 minuto, GoldichiClau e ClauBigben assenti, 10% statico e minimo giorni non verificati (la perdita massima 1 Step e invece TRAILING: vedi `CONFRONTO_1STEP_IFUNDS_RISULTATI_2026-12-26.md`: questa prova assume ancora lo statico). Nessun consiglio su taglie.
