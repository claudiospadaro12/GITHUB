# UBS R115 - GoldReap05: si puo migliorare? RISULTATO (26/12/2026): NON VALIDA

**Zip:** `ANNO_ORO_GRADINI_UBSR115_20261226_2221` (42/42 report letti con `backtest_pipeline/ubs_r115_parse.py`, percorso del glob corretto per questa struttura dello zip; csv `UBS_NOTTE/RISULTATI_R115_2026-12-26.csv`).

## Esito: i cancelli 0 NON passano e la causa e nei dati, non nel set
- **C0B** (riferimento R37 S7MB: 883 op, PF 2,00): qui **761 op, PF 2,30** (operazioni -13,8%, PF +0,30; il cancello chiedeva +-3% e +-0,03).
- **C0A** (intervallo scritto: operazioni >= 954 e PF 1,06-1,26): **942 op, PF 1,38** (fuori su entrambi).
- Per la regola scritta prima ("fuori da questo intervallo la riga non vale") **R115 non e giudicabile**.

## Causa trovata: il tester non ha nessun venerdi
Entrate/uscite per giorno (lun..dom) nei due controlli: C0A in 171/248/236/208/**0**/0/79, C0B in 132/190/202/186/**0**/0/51. **Zero ingressi e zero uscite di venerdi e sabato**, e 13-14 posizioni a cavallo del weekend per passata (giovedi -> lunedi; in R37 erano 1, un festivo). E lo stesso difetto di R43 (24/12): le sessioni ATTUALI di XAUUSD su BCM nella settimana di Natale hanno il venerdi vuoto e il tester le applica a tutta la storia. Il set e identico a R37 (differisce solo la riga `Risk`, che la riga lunga forza a 0 in entrambi i casi).

## Cosa NON si puo dire
Le 20 leve non si leggono: tutte perdono i venerdi, quindi PF e operazioni non sono confrontabili con R37/R34A e il confronto interno (leva contro C0) e viziato dalla stessa assenza. Nessuna leva e candidata, nessun verdetto su GoldReap05, previsioni P1-P8 non valutabili. Contatore prove GoldReap05 invariato (le passate non contano come prove).

## Da fare
Rilanciare R115 (e R43, e qualsiasi tester su simboli nativi BCM) **solo quando le Specifiche di XAUUSD mostrano di nuovo il venerdi** (probabile dopo il 01/01/2027: anche il 01/01 e festivo), cancellando prima la cartella dei risultati. In alternativa, un clone personalizzato di XAUUSD con sessioni piene non e disponibile (l'oro nel tester e nativo BCM).
