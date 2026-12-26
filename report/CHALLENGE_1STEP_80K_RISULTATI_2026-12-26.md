# Challenge 1 Step 80.000 (+10%), giornaliero 3%, Guardian 2,8%: combinazioni e giorni (26/12/2026)

Criteri e previsioni scritti prima: `CHALLENGE_1STEP_80K_CRITERI_2026-12-26.md`. Dati: `CHALLENGE_1STEP_80K_DATI_2026-12-26.csv` (60 combinazioni per fascia). Script `backtest_runner/simulatore/c1s_*.py`.
Simulate 464.090 varianti (42.190 combinazioni di gambe UBS con profili PROP/MEDIO/ALTO x 11 combinazioni di Zoe/Artu) su 57 partenze settimanali (30/09/2024 - 27/10/2025, tutte con >= 12 mesi di dati davanti), flottante incluso.

## Esito
- Con la regola "0 fallite su tutte le partenze, sia con Guardian esatto (G), sia con Guardian che realizza il minimo reale del minuto (GAP), sia senza Guardian (NOG)": **317.954 varianti ammesse** (tutte con almeno uno fra Zoe e Artu: l'unica combinazione di soli EA nostri ammessa e Zoe 1,3% + Artu 0,5/0,9%: 227/211 giorni mediani).
- Il Guardian a 2,8% non scatta mai nelle combinazioni ammesse (mediana 0 giorni): il vincolo vero e il giorno peggiore flottante, che nelle ammesse arriva a 2,4-2,6% di 80.000 (limite 3% = 2.400).
- **Piu rischio = meno giorni**, ma in questa finestra (oro e indici USA in rialzo per 25 mesi) la velocita e gonfiata: i piu veloci (43-47 giorni) sono combinazioni con gambe ALTO su oro e Dow, cioe quelle che nel laterale/ribasso sono le piu fragili.

## Combinazioni per fascia di giorno peggiore (mediana dei giorni di calendario per +10%, p90 fra parentesi)
Sigle: Lory = LoryDaq, Nas = NasLory, DowCla, DowMax, Tommy = ScalpTommy, Emily, Stefy, Yen = YenZoe, Jack/Artu = Tesla; profili dei set gia provati. Zoe/Artu = rischio % del saldo di GoldenZoe e GoldenArtu (nostri da zero).

| Fascia (giorno peggiore flottante) | Combinazione (diversificata, max 6 EA) | Giorni G | Giorno peggiore | DD chiuso max |
|---|---|---|---|---|
| <= 1,5% | Lory PROP + DowCla PROP + Tommy MEDIO + Emily MEDIO + YenZoe MEDIO + Zoe 0,9% | 71 (95) | 1,48% | 3,3% |
| <= 1,5%, senza oro UBS | Lory PROP + DowCla PROP + Tommy MEDIO + YenZoe PROP + Zoe 0,9% + Artu 0,9% | 85 (121) | 1,46% | 3,0% |
| <= 2,0% | Lory PROP + DowCla PROP + Tommy MEDIO + Emily MEDIO + YenZoe MEDIO + Zoe 1,3% | 64 (94) | 1,65% | 3,3% |
| <= 2,0%, senza oro UBS | Lory PROP + DowCla PROP + DowMax MEDIO + Tommy MEDIO + Zoe 1,3% + Artu 0,9% | 73 (116) | 1,78% | 4,0% |
| <= 2,4% | Lory MEDIO + DowCla PROP + Tommy MEDIO + Emily MEDIO + YenZoe MEDIO + Zoe 1,3% | 58 (86) | 2,39% | 4,1% |
| <= 2,4%, senza oro UBS | Nas PROP + DowCla MEDIO + Tommy MEDIO + YenZoe MEDIO + Zoe 0,9% + Artu 0,9% | 65 (112) | 2,29% | 3,4% |
| minimo rischio ammesso | DowCla PROP + Emily PROP + YenZoe PROP + Stefy PROP + Artu 0,5% | 166 (197) | 1,28% | 0,95% |
| solo EA nostri | Zoe 1,3% + Artu 0,9% | 211 (274) | n/d | n/d |
Mediane per numero di EA (fascia <= 2,0%): 3 EA 164 giorni, 4 EA 142, 5 EA 120, 6 EA 108, 7 EA 96, 8 EA 86 (le combinazioni da 7-8 EA superano il limite di 6 EA usato per la tabella).

## Previsioni (scritte prima)
- P1 (>= 3 gambe UBS ammesse, 80%): giusta. P2 (migliore < 60 giorni 35%, < 90 giorni 65%): migliore 43 giorni: la prima parte e SBAGLIATA (35% ma e successo), la seconda giusta. P3 (soli Zoe/Artu < 250 giorni, 25%): SBAGLIATA (e successo: 211-227 giorni). P4 (piu veloce con ALTO, 45%): SBAGLIATA (e successo). P5 (GAP riduce le ammesse > 30%, 55%): SBAGLIATA (riduzione 29,7%). P6 (nessuna con 6+ gambe, 20%): giusta (246.045 ammesse hanno 6+ EA). Totale 2 giuste, 3 sbagliate, 1 mista.

## Limiti da tenere presenti
- UNA finestra di 25 mesi con oro e indici USA in rialzo: i giorni mediani NON valgono in un laterale o in un ribasso (nei test precedenti con oro in calo le stesse flotte fallivano il 10-30% o non finivano).
- Zoe e Artu sono simulati a livello di giorno e il loro minimo flottante e SOMMATO a quello delle altre gambe (stima prudente); GoldichiClau e ClauBigben non sono inclusi (nessuna serie al minuto disponibile in questa sessione).
- Nessuno slippage aggiuntivo: **Emily e Stefy degradano molto con lo slippage reale misurato sulla challenge (oro, ingresso su stop ~2 USD/oncia)**: le combinazioni con oro UBS sono le piu ottimistiche. Le righe "senza oro UBS" sono piu prudenti ma restano sullo stesso oro via Zoe/Artu.
- Obiettivo contato sull'equity di fine giorno (la prova conta il profitto chiuso); minimo giorni di trading, regola del miglior giorno e il fatto che il limite del 10% sia statico a 1 Step sono ipotesi non verificate.
- Giorno = giorno server FTMO (NY+7), con serie del tester BCM riportate all'orologio FTMO.
- Nessun consiglio su taglie: i profili sono quelli dei set gia provati, la scelta e di Claudio.
