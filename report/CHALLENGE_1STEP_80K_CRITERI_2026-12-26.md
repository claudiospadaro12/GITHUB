# Challenge 1 Step 80.000, +10%, giornaliero 3% con Guardian 2,8%: criteri e previsioni (26/12/2026, scritti PRIMA di eseguire)

**Domanda di Claudio:** quali combinazioni di EA conviene usare su una prop da 80.000 a 1 Step (obiettivo +10% = 88.000, perdita giornaliera 3% = 2.400, perdita massima 10% = 72.000), con Guardian a 2,8%, flottante incluso, almeno un EA nostro da zero in ogni combinazione, e quanti giorni servono.

## Regole simulate (ipotesi dichiarate)
- Perdita massima: 10% STATICA dal saldo iniziale (72.000), controllata sull'equity (flottante incluso); dichiarato come ipotesi: non e confermato che a 1 Step sia statica.
- Perdita giornaliera: equity minima del giorno contro l'equity di chiusura del giorno prima, giorno = giorno del server FTMO (NY+7), flottante incluso. Il tester BCM e riportato all'orologio FTMO (+1 h solare USA, +2 h legale USA).
- Guardian 2,8% (2.240): se la perdita del giorno raggiunge 2.240 chiude tutto e blocca il giorno. Scenario G = esatto (perdita realizzata 2.240); scenario GAP = perdita realizzata = minimo reale del minuto (se >= 2.400: fallita). Scenario NOG = senza Guardian (fallita a 2.400). Guardian totale a 9,5%: chiude e la prova e considerata fermata (= non superata).
- Obiettivo: equity di fine giorno >= 88.000 (approssimazione: la prova conta il profitto chiuso). Giorni = giorni di calendario dalla partenza. Minimo giorni di trading e best-day non simulati.
- Partenze: ogni lunedi dal 30/09/2024. Si valutano solo le partenze con almeno 12 mesi di dati davanti (fino al 27/10/2025); le altre sono riportate a parte.
- Gambe: UBS nostre/di terzi (LoryDaq, NasLory, DowCla, DowMax, ScalpTommy, Emily, YenZoe, Stefy, JackTsla, ArtuTsla) dai report del tester con flottante al minuto (come WORSTDAY fase 3); **EA nostri da zero = GoldenZoe (v1.14 venerdi) e GoldenArtu** da `gz_artu_dd_flottante.py` a livello GIORNALE (minimo flottante del giorno sommato a quello delle altre gambe = stima prudente). GoldichiClau e ClauBigben NON inclusi (nessuna serie al minuto in questa sessione).
- Lotti come nei profili PROP/MEDIO/ALTO gia provati; Zoe 0,5/0,9/1,3% e Artu 0,5/0,9% del saldo (saldo fisso 80.000, nessun reinvestimento).
- Finestra 26/09/2024 - 31/10/2026 (25 mesi, indici USA e oro in rialzo): UNA finestra, non rappresenta ribassi/laterali.

## Regola di selezione (scritta prima)
Combinazione ammessa = (1) almeno uno fra Zoe e Artu; (2) su tutte le partenze valutate (>= 12 mesi davanti) 0 fallite e 100% superate sia in scenario G sia in scenario GAP; (3) Guardian giornaliero scattato in al massimo il 5% dei giorni di una partenza mediana. Fra le ammesse si ordina per mediana dei giorni (G). Riporto anche: numero di EA, giorno peggiore, DD massimo, e le combinazioni piu prudenti (meno rischio) che passano.

## Previsioni
- P1: esistono combinazioni ammesse con almeno 3 gambe UBS: 80%.
- P2: la mediana migliore tra le ammesse e sotto 60 giorni: 35%; sotto 90 giorni: 65%.
- P3: Zoe/Artu da soli (nessuna gamba UBS) sono ammessi e superano in meno di 250 giorni: 25%.
- P4: la combinazione piu veloce ha ALTO su almeno una gamba: 45%.
- P5: lo scenario GAP riduce le ammesse di piu del 30% rispetto a G: 55%.
- P6: nessuna combinazione con 6 o piu gambe e ammessa: 20%.
