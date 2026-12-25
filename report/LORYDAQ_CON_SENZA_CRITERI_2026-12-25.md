# LoryDaq: flotta con e senza (25/12/2026) — criteri e previsioni scritti PRIMA

**Domanda (Claudio):** togliere LoryDaq (Nasdaq H1, MEDIO) cambia il giorno peggiore, il drawdown e il netto della flotta? E tenendo LoryDaq al posto di NasLory?
**Metodo:** stesse serie con flottante al minuto di `worstday_flotta_fase3.py` (report R103/R33/R29/R95/R63/R25/R27/R37/R67/R68, 80.000, finestre `comune` 26/09/2024-31/07/2026 e `estesa` fino al 13/11/2026). Flotta "come caricata" (ipotesi del 24/12): Emily x1,146, YenZoe x1,111, NasLory x1,15, Stefy PROP x1,13, DowCla/DowMax/ScalpTommy/Jack/Artu MEDIO, LoryDaq MEDIO (StartLots 3,2, scala 1). Scenari: A tutte; B senza LoryDaq; C senza NasLory (con LoryDaq).
**Misure:** netto finale; DD massimo di equity (% di 80.000) con picco corrente dal 26/09/2024; peggior giorno e i 3 peggiori; giorni sotto -2% e -3%; giorni con >= 2 gambe sotto -1%; correlazione giornaliera di LoryDaq col resto.
**Non incluse (dichiarato):** GoldenZoe, GoldenArtu, ClauBigben, GoldichiClau (nessuna serie a tick nel container); nessuno slippage ne news; 1 minuto; 22 mesi con indici in rialzo; DowMax MEDIO assunto.
**Lettura scritta prima:** LoryDaq e "zavorra" se senza di lui DD e peggior giorno scendono di >= 0,5 punti E il netto cala meno del 15%; "utile" se netto/DD con LoryDaq e >= 1,10 volte quello senza; altrimenti "neutro". Nessun consiglio su taglie: decide Claudio.
## Previsioni
| N | Previsione | P |
|---|---|---|
| P1 | il peggior giorno e lo stesso (17/10/2025, NasLory) con e senza LoryDaq | 75% |
| P2 | il DD massimo senza LoryDaq e piu basso di >= 0,5 punti | 50% |
| P3 | il netto con LoryDaq e maggiore del netto senza | 80% |
| P4 | LoryDaq risulta "utile" (netto/DD >= 1,10x) | 40% |
| P5 | togliere NasLory (C) migliora il peggior giorno di >= 0,3 punti | 55% |
| P6 | correlazione giornaliera LoryDaq-resto >= 0,3 | 40% |
