# UBS R113 - RISULTATI: hard SL stretto sul petrolio (26/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR113_20261226_1426` (24 passate, `USOILD_T`, 1 minuto, 100.000, motore UBS 9.5). Parser `backtest_pipeline/ubs_r113_parse.py`, dati `UBS_NOTTE/RISULTATI_R113_2026-12-26.csv`. Criteri e previsioni: `UBS_R113_CRITERI_2026-12-26.md` (scritti prima, soglie invariate).

## Esito in una riga
**In tutte le 24 passate il risultato e IDENTICO al controllo F di R112, anche con l'hard SL a 0,5 volte lo stop (50 / 45 / 90): stesse operazioni, stesso PF, stesso netto, stessa perdita massima, 0 uscite `[sl` del broker.** Il parametro `VirtualSL_Safety_Hardstop_dist` non agisce in questa configurazione.

## Cancelli
- **G0 passa:** 24/24 valide, nessun ordine rifiutato.
- **G1 (attivazione) NON passa per nessun valore:** 0 uscite `[sl` e nessuna differenza di operazioni/PF/netto in tutte e 24. Verificato anche riga per riga: ordini e operazioni dei report W19Ad, W19Dd, W24Ak, W24Dk, W35Ad, W35Dd sono identici a quelli di F. Il parametro e davvero cambiato nel report (50 / 125 contro 0) e gli ordini hanno lo stesso S/L dello stop normale (es. sell stop 47,661 con S/L 48,466).
- **G2 (neutro) passa per tutti:** ma e neutro perche non fa nulla.
- **G3:** per P19, P24 e P35 il valore piu stretto "neutro" e 0,5x (il piu stretto provato): nessun limite inferiore trovato.
- **G4 (migliorativo): nessuno** (nessuna differenza).
- **G5:** perdita massima per operazione identica a F (P19 -17,84 / -14,61; P24 -17,44 / -12,75; P35 -34,69 / -26,30): l'hard SL non limita nulla.

| set | blocco | operazioni | PF | netto | perdita max | uscite [sl broker / sl EA |
|---|---|---|---|---|---|---|
| P19 | d / k | 210 / 118 | 1,21 / 1,64 | 84,74 / 102,21 | -17,84 / -14,61 | 0 / 67 e 0 / 37 |
| P24 | d / k | 365 / 219 | 1,34 / 1,43 | 299,11 / 200,37 | -17,44 / -12,75 | 0 / 312 e 0 / 192 |
| P35 | d / k | 138 / 77 | 1,03 / 1,06 | 27,38 / 24,42 | -34,69 / -26,30 | 0 / 36 e 0 / 17 |

(uguale per tutti i valori A, B, C, D.)

## Previsioni (scritte prima)
| # | Previsione | Prob. | Esito |
|---|---|---|---|
| P1 | 24 passate valide | 85% | **giusta** |
| P2 | A 0,5x: almeno 1 `[sl` in tutte le 6 passate | 90% | sbagliata (0) |
| P3 | D 1,25x: 0 `[sl` e identico a F | 70% | giusta |
| P4 | C 1,0x neutro in tutti i set e blocchi | 45% | sbagliata (e successo) |
| P5 | B 0,75x non neutro in >= 2 set in >= 1 blocco | 80% | sbagliata |
| P6 | A: PF sotto F in >= 2 set nel blocco k | 65% | sbagliata |
| P7 | A: netto < 90% di F in tutti e 3 i set in k | 70% | sbagliata |
| P8 | nessun valore migliorativo | 85% | giusta |
| P9 | A: perdita max <= 0,6 x F in tutti i set | 70% | sbagliata |
| P10 | per ogni set un valore neutro piu stretto di 1,25x | 40% | sbagliata (e successo) |

**3 giuste su 10.** La premessa comune delle previsioni sbagliate (un hard SL a meta stop avrebbe agito come uno stop piu corto) non si e verificata.

## Lettura
- L'hard SL dei set petrolio e **inerte nel tester a 1 minuto** (a 0,5x, 1,5x e 15x lo stop) con `useVirtualStops=1`. Non so dire se il parametro e ignorato dal motore 9.5 in questa modalita, se serve un'altra impostazione degli stop virtuali (il manuale ne descrive piu modi) o se l'unita e diversa; la prova dimostra solo che i valori scelti da noi non cambiano niente.
- Conseguenza pratica: **non c'e prova che un hard SL su questi set protegga da qualcosa**, e nel tester non si misura la protezione da disconnessione. I nostri stop veri sul broker restano quelli degli ordini (S/L presente sugli ordini pendenti).
- Il filone "hard SL come protezione" sul petrolio e chiuso senza risultati. Nessuna promozione, nessuna categoria B, nessun set modificato. Contatore prove petrolio +24.

## Prossimi passi possibili (decide Claudio)
1. Chiudere qui il petrolio (P24 resta il candidato debole piu solido, R112).
2. Leggere nel manuale come funziona `Use Virtual SL` (OFF / STANDARD / ALL EXCEPT BE) e provare una passata con la modalita che rende vero lo stop sul broker, per vedere se li l'hard SL agisce.
3. Passare ad altro (varianti nostre di P24, spread reale USOIL su BCM).

---
## CORREZIONE dopo la lettura del manuale (26/12/2026, `ultimate-breakout-manual_3.pdf`, pag. 23 e 38)
Il manuale dice che `Hard SL distance when using virtual SL` e **"un vero stop piazzato QUESTA DISTANZA OLTRE quello virtuale, come protezione da disconnessione"**, che si attiva solo se gli stop sono virtuali (`Use Virtual SL` = OFF / STANDARD / ALL EXCEPT BE) e "scatta solo se qualcosa e andato storto" (terminale spento). Quindi:
- **La premessa di R113 era sbagliata:** avevo letto il parametro come una distanza dello stop (valori 0,5-1,25 x `Exit_stop` come "stop piu stretto"). In realta e uno scarto AGGIUNTO oltre lo stop virtuale: con 0,5x lo stop reale starebbe a 1,5x la distanza, oltre quello virtuale, che scatta sempre per primo. Il risultato "identico a F" e quindi atteso, non una scoperta sul set.
- Seconda possibile causa, indipendente: se `useVirtualStops=1` nei nostri set vuol dire stop virtuali spenti (nelle note del pilota UBS Optimizer `1 = OFF`), il parametro non e usato affatto. Non l'ho potuto stabilire: nei report le uscite sono `sl <prezzo>` al livello esatto dello stop, e gli ordini non mostrano un S/L diverso fra W e F.
- **Quindi il test non e in grado di misurare la protezione da disconnessione** (nel tester il terminale e sempre acceso) e nessun valore di `Hard SL` puo cambiare la strategia. Il filone si chiude: nessun altro test hard SL sul petrolio ha senso nel tester.
- Operativo, dal manuale: se sul conto vivo gli stop sono virtuali, impostare un hard SL > 0 (e il valore e uno scarto oltre lo stop, non un tetto); se sono veri sul broker non serve. Da verificare sul grafico vivo guardando se l'ordine pendente porta S/L sul server (colonna S/L in Operazioni) e il valore di `Use Virtual SL` negli Input.
- Le previsioni P2, P5, P6, P7, P9 erano sbagliate per questa ragione; il conteggio 3/10 resta, la spiegazione e questa. Nota: anche R112 (H a 1,5x, K a 15x) va riletto cosi (scarto oltre lo stop, mai raggiunto), e le note precedenti sull'"hard SL = 1,5 x Exit_stop" dei set Golden/NasLory ecc. erano un valore di scarto, non un tetto sul rischio: le simulazioni di rischio non cambiano (il parametro non agisce nel tester).
