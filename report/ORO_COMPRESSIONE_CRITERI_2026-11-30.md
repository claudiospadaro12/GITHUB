# Compressione H1/H4 dell'oro: criteri scritti PRIMA dei risultati (30/11/2026)

**Domanda:** una compressione di volatilita sulle barre H1 o H4 dell'oro (scatola stretta rispetto a se stessa) seguita da rottura da' un vantaggio intraday/swing breve? Famiglia diversa da GoldenArtu (che usa la compressione del GIORNO precedente e livelli a pivot) e da GoldenZoe (trend a 55 barre).

**Dati/motore:** oro M1 FTMO 2004-26 (riga a 00:00 con tickvol > 2000 scartata), barre H1 e H4 costruite dall'M1, esecuzione a minuti. ATR(14) di Wilder del timeframe, scatola = massimo e minimo delle ultime K barre chiuse. **Compressione** = larghezza scatola / ATR nel quantile basso q rispetto alle 250 barre precedenti (nessun dato futuro).
**Ordini:** alla chiusura della barra in compressione, buy stop sul massimo della scatola e sell stop sul minimo, validi per le 4 barre successive (OCO: vale il primo toccato; se toccati nello stesso minuto, perdita pessimista di 1R). Ingresso al livello o all'apertura se c'e gap. **Uscita:** stop 1,0 ATR dall'ingresso, take profit a {2R, 3R}, oppure chiusura a mercato dopo 12 barre del timeframe (stop prima del target nella stessa barra). Una posizione alla volta. Costo 0,55 USD per oncia a operazione (spread e slittamento sugli ordini stop); stress a costo doppio.

**Griglia, 32 celle (contatore prove compressione = 32):** timeframe {H1, H4} x K {6, 12} barre x q {10%, 20%} x take profit {2R, 3R} x regime {nessuno, con il trend: solo buy se la chiusura D1 di ieri e sopra la SMA50 D1, solo sell se e sotto}.

**Periodi:** IS 2004-2014, OOS 2015-2022, hold-out 2023-26 (aperto UNA volta, solo per cluster che passano).

**Cancelli per cella:** PF netto IS >= 1,30 e OOS >= 1,20; >= 100 operazioni IS e >= 60 OOS; anni positivi >= 60%; PF OOS a costo doppio >= 1,10. **Cluster:** per ogni (timeframe, regime) sono 8 celle: valido solo se almeno 3 passano e il PF IS mediano delle 8 e >= 1,15; una cella isolata non basta. Controllo ingressi casuali (stessi eventi, direzione casuale, 100 ripetizioni): per sistema a pattern e cancello duro al 95 percentile, solo per i cluster candidati. Se un cluster passa: correlazione mensile con GoldenArtu e GoldenZoe (soglia |rho| <= 0,5), poi EA e prova a tick.

**Previsioni (scritte prima):** P1 le celle H1 hanno PF 0,9-1,05 (i costi mangiano il vantaggio), le H4 0,95-1,15. P2 il filtro con il trend alza il PF IS di circa 0,1 ma non l'OOS. P3 0-2 celle passano, nessun cluster. P4 probabilita che un cluster passi: 10%; che regga l'hold-out: 4%.

**Se nessun cluster passa:** compressione H1/H4 chiusa; resta il pullback nel trend come ultima famiglia sull'oro prima di cambiare mercato.
