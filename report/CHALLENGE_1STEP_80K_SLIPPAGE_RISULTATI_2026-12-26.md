# Challenge 1 Step 80.000: le stesse simulazioni con lo slippage reale (26/12/2026)

Rifatto `CHALLENGE_1STEP_80K_RISULTATI_2026-12-26.md` (stessa regola di ammissione: 0 fallite su 57 partenze, in G, GAP e NOG; giorno peggiore flottante incluso, 3% giornaliero, Guardian 2,8%, 10% statico, +10% = 88.000, almeno Zoe o Artu). **Non erano state scritte previsioni prima di questa corsa** (dichiarato); gli scenari usano le misure gia fatte il 22/12.

## Scenari di slippage (prezzo, per ogni operazione: ingresso + uscita; sottratti ai report a 1 minuto, che ne hanno zero)
| Mercato | B = media dei fill reali (ingresso / uscita) | C = 90 percentile (stress) |
|---|---|---|
| Oro (Emily, Stefy, Zoe, Artu) | 1,95 / 0,32 USD/oncia (8 e 10 fill, misurato) | 4,29 / 0,75 |
| Nasdaq (LoryDaq, NasLory) | 1,28 / 0,80 punti (misurato) | 2,61 / 2,49 |
| Dow (DowCla, DowMax, ScalpTommy) | 0 / 1,20 punti (misurato) | 1,18 / 1,70 |
| Tesla (Jack, Artu) | 0,03 / 0,01 USD (ASSUNTO) | 0,06 / 0,02 |
| USDJPY (YenZoe) | 0,03 / 0,002 yen (ASSUNTO) | 0,06 / 0,004 |
Il costo e sottratto all'ingresso (quindi pesa anche sul flottante e sul giorno peggiore) e all'uscita. L'uscita e applicata a tutte le chiusure (prudente). Zoe e Artu: stessa quota d'oro, scalata sui loro lotti.

## Effetto sul numero di combinazioni ammesse
Senza slippage 317.954 su 464.090 · **slippage medio (B) 291.466** (di quelle di prima ne restano l'85%) · **slippage stress (C) 162.282** (ne resta il 48%).

## Giorni mediani (p90) per +10%, partenze con >= 12 mesi davanti, ammissione tra parentesi
Sigle: Lory = LoryDaq, Nas = NasLory, Tommy = ScalpTommy, Yen = YenZoe, Jack/Artu = Tesla; Zoe/Artu = rischio % di GoldenZoe e GoldenArtu (nostri).

| Combinazione | Zoe / Artu | Senza slippage | B (media) | C (stress) | Giorno peggiore A / B / C |
|---|---|---|---|---|---|
| Lory PROP + DowCla PROP + Tommy MEDIO + Emily MEDIO + Yen MEDIO | 0,9 / 0 | 71 (95) | 101 (121) | 170 (226) | 1,48 / 1,75 / 2,22% |
| idem | 1,3 / 0 | 64 (94) | 88 (113) | 149 (197) | 1,65 / 2,03 / 2,53% |
| Lory MEDIO + DowCla PROP + Tommy MEDIO + Emily MEDIO + Yen MEDIO | 1,3 / 0 | 58 (86) | 73 (108) | 123 (164) | 2,39 / 2,41 / 2,53% |
| **senza oro UBS:** Lory PROP + DowCla PROP + Tommy MEDIO + Yen PROP | 0,9 / 0,9 | 85 (121) | 95 (128) | 110 (138) | 1,46 / 1,47 / 1,48% |
| **senza oro UBS:** Lory PROP + DowCla PROP + Tommy MEDIO + Yen MEDIO | 1,3 / 0,9 | 74 (109) | 80 (121) | 100 (135) | 1,65 / 1,75 / 1,86% |
| **senza oro UBS:** Lory PROP + DowCla PROP + DowMax MEDIO + Tommy MEDIO | 1,3 / 0,9 | 73 (116) | 81 (123) | 102 (136) | 1,78 / 1,85 / 1,94% |
| **senza oro UBS:** Nas PROP + DowCla MEDIO + Tommy MEDIO + Yen MEDIO | 0,9 / 0,9 | 65 (111) | 78 (123) | 93 (135) | 2,29 / 2,31 / 2,34% |
| Lory PROP + DowCla PROP + Tommy ALTO + Artu(Tesla) PROP | 1,3 / 0,9 | 66 (93) | 68 (100) | 79 (112) | 1,70 / 1,71 / 1,72% |
| Lory PROP + Tommy MEDIO + Jack PROP + Artu(Tesla) PROP | 0,9 / 0,5 | 93 (129) | 96 (135) | 109 (148) | 1,47 / 1,47 / 1,48% |
| DowCla, Emily, Yen, Stefy tutti PROP (minimo rischio di prima) | 0 / 0,5 | 166 (197) | 302 (432) | **non ammessa: 10 fallite su 57** | 1,28 / 1,28 / 1,58% |
| solo EA nostri | 1,3 / 0,9 | 211 (273) | 228 (298) | 267 (349) | 1,27 / 1,32 / 1,37% |

## Lettura
- **Le combinazioni con Emily/Stefy (oro UBS) pagano lo slippage molto di piu:** la prima passa da 71 a 101 a 170 giorni, la versione prudente tutta PROP con oro UBS non regge piu lo stress (10 partenze su 57 falliscono).
- **Le combinazioni senza oro UBS e basate su Nasdaq, Dow, USDJPY e Tesla sono le piu stabili:** da 85 giorni (senza slippage) a 95 (media) e 110 (stress); la differenza tra scenari e di 10-25 giorni e il giorno peggiore non cambia.
- Il giorno peggiore flottante sale con lo slippage solo nelle gambe d'oro (da 1,48% a 2,22%); resta sotto il 3% in tutte le ammesse, e il Guardian a 2,8% continua a non scattare nelle ammesse.
- Le combinazioni con ScalpTommy ALTO e Tesla restano rapide (66 -> 68 -> 79 giorni) ma hanno un DD chiuso massimo del 5-7% (limite totale 10%).
- Mediane per numero di EA (tutte le ammesse con giorno peggiore <= 2,0%, slippage medio): 3 EA 186 giorni, 4 EA 179, 5 EA 179, 6 EA 191, 7 EA 194, 8 EA 180. Con lo slippage aggiungere EA non accorcia piu la mediana (senza slippage scendeva da 164 a 86 giorni): conta quali gambe, non quante.

## Limiti
- Slippage oro misurato su 8 fill in 5 episodi; Tesla e USDJPY assunti. Slippage costante in prezzo: nel 2025-26 l'oro costa molto di piu del 2013-22, ma questa finestra e solo 2024-26.
- Stessi limiti di prima: una finestra con oro e indici USA in rialzo, Zoe/Artu a livello di giorno con minimi sommati, GoldichiClau e ClauBigben assenti, obiettivo sull'equity di fine giorno, 10% statico non verificato, minimo giorni di trading non simulato.
- Dati: `CHALLENGE_1STEP_80K_SLIPPAGE_DATI_2026-12-26.csv` (40 combinazioni per fascia e scenario). Script `backtest_runner/simulatore/c1s_*_slip.py`. Nessun consiglio su taglie.
