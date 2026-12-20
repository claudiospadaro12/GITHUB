# UBS R83 - DowCla 21/01/2025 con ritardo di esecuzione (20/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR83_20261220_1856`. Set `DowNostro_MEDIO_F60` (= DowCla MEDIO, byte identico a R82), U30USD_T M15, tick reali 01/01-24/01/2025, deposito 80.000. Criteri e previsioni scritti prima: `UBS_R83_CRITERI_2026-12-20.md`. Descrittiva, nessun cancello di PF; contatore prove DowCla +7.

## Risultato (7/7 valide)
| Job | ritardo ms | op | PF | netto | trade 21/01 02:00 sell |
|---|---|---|---|---|---|
| D0 | 0 | 4 | 7,83 | +367 | ingresso 43383,60, SL modificato 02:01:00 a 43403,98, stop alle 02:02:27 = -53,65 |
| D0B | 0 (ripetizione) | 4 | 7,83 | +367 | identico a D0 |
| D10 | 10 | 4 | 7,83 | +367 | identico a D0 |
| D50 | 50 | 4 | 7,83 | +367 | identico a D0 |
| D100 | 100 | 4 | 7,78 | +364 | stesso trade; cambia solo il prezzo d'ingresso del trade del 02/01 18:30 (-1 punto) |
| D250 | 250 | 4 | 0,18 | -1.855 | ingresso 43381,60; UNICA modifica SL alle 02:00:00 a 44254,20 (livello iniziale); chiuso 23/01 15:41 a 44253,60 = -2.262,02 |
| D1000 | 1000 | 4 | 0,18 | -1.847 | fill alle 02:00:01 a 43364,10; modifica SL 02:00:02 a 44236,70; chiuso 23/01 15:37 = -2.262,04 |

## Lettura
- **La modifica dello stop stretto (entry+20, alle 02:01:00) c'e' con ritardo 0/10/50/100 ms e manca da 250 ms in su:** soglia fra 100 e 250 ms. Con ritardo >= 250 ms l'EA fa una sola modifica nel secondo del fill, al livello iniziale, e poi lo stop si muove a passi di 0,1 punti fino al 23/01.
- Le altre 3 operazioni: uscite identiche a tutti i ritardi; con 250 e 1000 ms cambia solo il prezzo d'ingresso (1-5 punti) e il netto per 1-15 EUR; a 1000 ms l'ingresso slitta di 1 secondo.
- Il prezzo d'ingresso del 21/01 cambia solo da 250 ms (43381,60) e 1000 ms (43364,10): fill a prezzi diversi, ma la modifica mancante non e' spiegata dal solo prezzo (a 100 ms il prezzo e' uguale al controllo e la modifica c'e').
- Causa dentro il motore UBS non nota (.ex5 chiuso, mai decompilato). Ipotesi non verificata: con ritardo >= 250 ms il passo di riallineamento dello stop alla barra successiva non scatta o viene saltato.
- Un solo trade, una sola finestra: non dimostra che il set vivo 984012 abbia il problema; sul vivo gli stop stretti funzionano (trade del 09/12 chiusi in 5-20 minuti). Il ritardo reale del VPS verso FTMO non e' misurato.

## Previsioni (3/6 giuste)
P1 ripetizione identica 95%: giusta. P2 modifica mancante a tutti i ritardi > 0 (55%): SBAGLIATA (presente a 10/50/100). P3 mancante gia' a 10 ms (40%): giusta (non avvenuto). P4 prezzo d'ingresso diverso a ogni ritardo > 0 (85%): SBAGLIATA (uguale a 10/50/100). P5 prima modifica nel secondo del fill per ogni ritardo > 0 (70%): SBAGLIATA (a 10/50/100 alle 02:01:00). P6 al massimo un trade per ritardo con uscita diversa (70%): giusta.

Set vivi invariati. Prossimo possibile (solo se Claudio vuole): sonda 100-250 ms (130/160/190/220) per trovare la soglia; non cambia nulla ai set.
