# UBS R41c — breakout contro retest, TestVersion su NASUSD_T (08/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR41C_20261208_1345`, 6/6 passate con report (V0T e R500T hanno STATO KO ma il report c'e, qualita 99% tick reali). Deposito 80.000, set = NasLory MEDIO v2 nel formato TestVersion.

| passata | finestra | op | netto | PF | DD equity |
|---|---|---|---|---|---|
| V0W breakout | 1 min 2024-26 | 176 | +8.877 | 1,38 | 6,12% |
| R150W retest 150 | idem | 156 | -628 | 0,98 | 8,20% |
| R500W retest 500 | idem | 149 | +4.077 | 1,18 | 5,41% |
| R500E2W retest 500 + scadenza 2 h | idem | 152 | +2.689 | 1,11 | 5,72% |
| V0T breakout | tick 2025-26 | 150 | +955 | 1,04 | 8,74% |
| R500T retest 500 | idem | 126 | +4.067 | 1,22 | 5,33% |

V0W = R41 al centesimo (deterministico). Il controllo della TestVersion NON riproduce NasLory su 9.5 (184 op PF 1,56 / tick 158 op 1,25): build diversa.

## Ingressi in comune con il controllo (stessa direzione)
| variante | 5 min | 1 h | ritardo mediano |
|---|---|---|---|
| R150W | 82% | 99% | 1,0 min |
| R500W | 66% | 97% | 3,0 min |
| R500E2W | 65% | 95% | 3,0 min |
| R500T | 72% | 97% | 2,3 min |

## Verdetto (cancello scritto prima: <= 30% ingressi comuni entro 5 min E PF >= 1,20 con >= 100 op)
**Nessuna variante e unica**: la migliore (R500E2W) ha 65% di ingressi in comune, il minimo teorico del cancello e 30%. Il retest entra sullo stesso movimento 1-3 minuti dopo. PF: solo R500T (tick) supera 1,20 ma e sovrapposto al 72%.
Nota di merito: il retest a 500 su tick ha PF 1,22 contro 1,04 del controllo della TestVersion (meno stop presi), ma e una singola finestra e il controllo TestVersion e comunque piu debole di NasLory su 9.5; non e un miglioramento dimostrato.

## Previsioni (6/7)
P1 giusta (V0W = R41), P2 giusta (nessuna <= 30%), P3 giusta (nessuna passa), P4 giusta (tutte meno operazioni: 126-156 contro 150-176), P5 giusta (PF retest su W 0,98-1,18 < 1,38), **P6 sbagliata** (R500E2W 152 > R500W 149), P7 giusta (95-99% entro 1 h).

## Conclusione
Terza famiglia (dopo varianti +-20%, strutturali R39/R40) con lo stesso esito: cambiare livello/ingresso non rende unico un set di terzi, i trade restano gli stessi movimenti di mercato. Strada invariata: EA nostri come base + miscele diverse fra le challenge (portafogli unici nel senso di Wim), set di terzi solo come complemento. Nessuna riga rilanciata.
