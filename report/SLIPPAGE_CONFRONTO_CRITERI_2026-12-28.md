# Confronto dello slippage: challenge FTMO contro conto reale BCM (criteri e previsioni scritti PRIMA, 28/12/2026)

Domanda di Claudio (28/12): "ho paura che queste societa se ne approfittino". Si misura se lo slippage dei due conti, eseguiti dallo stesso VPS, differisce in modo dimostrabile. **Non si puo provare una intenzione: si puo solo misurare una differenza.**

## Dati
- `ABTG_SlippageExport` v1.01 (sola lettura) su `C:\FTMO_P4` (conto 510359516) e sul terminale del conto reale 10105439: tutti i deal degli ultimi 120 giorni con ordine, prezzo richiesto, prezzo eseguito; per gli ingressi su ordine stop dei simboli XAUUSD, USDJPY, US30.cash, US100.cash, TSLA, U30USD, NASUSD anche i tick intorno al fill (trigger, spread al trigger, ritardo in ms).
- Orologi: FTMO = New York + 7 h, BCM = UTC+1 fisso; gli eventi si appaiano in UTC.
- Analisi: `backtest_runner/simulatore/slippage_confronto.py <csv_ftmo> <csv_reale>` (collaudato su una copia sintetica: 22 coppie, differenza 0).

## Cancelli (descrittivi, soglie non modificabili)
- **Per simbolo, ingressi su ordine stop:** servono >= 8 ingressi per conto, altrimenti NON DECIDIBILE.
- **Differenza dimostrata** se la differenza delle mediane in punti base ha IC90 (bootstrap) che esclude lo zero E il rapporto fra le mediane e >= 1,5; altrimenti NESSUNA DIFFERENZA DIMOSTRATA.
- **Eventi appaiati** (stesso simbolo e verso, fill entro 120 s): con >= 5 coppie la differenza media in punti base e leggibile, altrimenti solo descrittiva.
- Uscite su stop loss e commissioni: solo riportate.

## Limiti dichiarati
I due conti non eseguono gli stessi set (salvo coincidenze: Emily, YenZoe, DowCla, Stefy hanno le stesse regole di ingresso); i lotti sono molto diversi (reale 0,01-0,2, challenge fino a 4,65 lotti); campioni piccoli; i tick esistono solo se il terminale li ha ancora; slippage in un periodo di forte volatilita (spike del 9/12) pesa molto sulle medie. Il reale e la challenge girano sullo stesso VPS: il percorso di rete e uguale, i server dei broker no.

## Previsioni (Claudio non le ha viste)
- P1: il reale ha >= 8 ingressi stop su XAUUSD: 70%.
- P2: XAUUSD risulta NESSUNA DIFFERENZA DIMOSTRATA: 65%.
- P3: almeno meta degli ingressi stop su oro del reale ha i tick (tick_n > 0): 60%.
- P4: >= 5 eventi appaiati: 50%.
- P5: la commissione per lotto sull'oro del reale e diversa da quella FTMO (2,385 EUR): 80%.
- P6: sia su FTMO sia sul reale lo slippage in punti base degli indici e piu basso di quello dell'oro: 75%.
- P7: il ritardo mediano trigger-fill sull'oro e piu basso sul reale che su FTMO: 45%.

## Esito
Da compilare quando arriva lo zip `SLIPPAGE_CONFRONTO_<data>.zip`. Se il verdetto e NON DECIDIBILE, si ripete dopo piu operazioni (ogni settimana, come per il kit dell'oro).
