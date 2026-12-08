# UBS R41b — SONDA: il retest funziona con trigger piu largo? (08/12/2026) — risultati
Zip `ANNO_ORO_GRADINI_UBSR41B_20261208_1154`. 4/4 passate valide (qualita 100%, NASUSD_T 1 minuto, 2025-01-01 -> 2025-03-01, deposito 80000). Criteri e previsioni: `UBS_R41B_CRITERI_2026-12-08.md`.

| passata | modalita | operazioni | PF | netto | rifiuti "Invalid price" |
|---|---|---|---|---|---|
| V0 | breakout | 14 | 93,6 | +5.580 | 0 |
| V3a | retest trigger 150 | 11 | 3,62 | +2.519 | 0 |
| V3b | retest trigger 300 | 11 | 3,62 | +2.519 | 0 |
| V3c | retest trigger 500 | 10 | 2,87 | +1.805 | 0 |

## Letture
1. **Il retest funziona dal trigger 150 in su:** ordini `buy/sell stop limit` accettati e riempiti, zero rifiuti. Con 50 (R41) il trigger stava a 0,36 punti-indice dal limite ed era rifiutato; con 150 sta a 1,07 punti, con 300 a 2,14 (ordine piazzato, ma V3a = V3b: stessi 11 trade, stesso netto al centesimo), con 500 a 3,56. Distanza minima accettata fra 0,36 e 1,07 punti sul clone `NASUSD_T`.
2. **Ingressi del retest rispetto al breakout (stessa direzione):** V3a/V3b 73% entro 5 minuti, 100% entro 1 ora; V3c 50% entro 5 minuti, 100% entro 1 ora. Ritardo mediano del retest 1,3 minuti (150/300) e 8 minuti (500). **Cancello unicita (<= 30% entro 5 minuti): NON raggiunto da nessuna variante; entro 1 ora gli ingressi sono sempre gli stessi movimenti.** Il retest cambia il prezzo e il minuto, non il giorno/ora in cui si entra.
3. **Operazioni:** 11/11/10 contro 14 (il retest salta le rotture che non tornano).
4. PF: campione di 10-14 operazioni in 2 mesi, PF 93,6 del controllo = pochissime perdite: NESSUN valore giudicabile (non si usa).

## Previsioni (giusta se p>=50% e avviene, o p<50% e non avviene)
P1 V0 apre >= 5 op (90%): giusta. P2 almeno un trigger funziona (45%): SBAGLIATA (funzionano tutti e 3). P3 V3c funziona (40%): sbagliata. P4 se funziona ha meno operazioni (85%): giusta. P5 V3a funziona (30%): sbagliata. **2/5.**

## Conclusione
Il break-and-retest della TestVersion e utilizzabile nel tester con trigger >= 150, ma sulla sonda NON rende i trade diversi in modo sostanziale (stessi movimenti, 50-73% degli ingressi entro 5 minuti, 100% entro 1 ora) e il controllo della TestVersion non coincide col motore 9.5/9.93 (R41). Coerente con R39/R40: modificare la logica d'ingresso di un set di terzi non lo rende unico. Resta opzionale R41c (1 minuto 2024-26, 3-6 passate, stesso cancello, aspettativa bassa). Nessuna soglia modificata.
