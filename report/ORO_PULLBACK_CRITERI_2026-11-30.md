# Pullback nel trend dell'oro: criteri scritti PRIMA dei risultati (30/11/2026)

**Domanda:** comprare i ritracciamenti in un trend rialzista (e vendere i rimbalzi in un trend ribassista) sull'oro H4 da' un vantaggio? E l'opposto di GoldenZoe, che entra sulla rottura. Ultima famiglia sull'oro dell'elenco del 30/11.

**Dati/motore:** oro M1 FTMO 2004-26 (riga a 00:00 con tickvol > 2000 scartata), barre H4, ATR(14) Wilder, ingresso all'apertura della barra successiva al segnale, una posizione, stop prima del target nella stessa barra, uscita a tempo dopo 30 barre H4 (5 giorni) a mercato. Costo 0,35 USD per oncia piu swap FTMO (long 5,5% annuo, short 0,8% annuo sul valore).
**Regime giornaliero (solo giorni gia chiusi):** Ra = chiusura D1 sopra (long) o sotto (short) la SMA50 D1; Rb = Ra e SMA50 sopra (long) o sotto (short) la SMA200.
**Segnali (long; lo short e speculare con regime ribassista):** T1 tocco della EMA: il minimo della barra scende sulla EMA(E) e la barra chiude sopra, con EMA in salita rispetto a 6 barre prima, E {21, 50}; T2 profondita: il massimo delle ultime 20 barre meno la chiusura della barra precedente >= d x ATR, d {2, 3}, e la barra del segnale chiude rialzista (chiusura sopra apertura e sopra la chiusura precedente).
**Uscite:** stop {1,5, 2,5} ATR dall'ingresso, take profit {2R, 3R}.

**Griglia (contatore prove pullback = 64):** 4 segnali (T1-21, T1-50, T2-2, T2-3) x regime {Ra, Rb} x stop {1,5, 2,5} x TP {2R, 3R} = 32 celle per lato, long e short valutati SEPARATAMENTE (64 celle).

**Periodi:** IS 2004-2014, OOS 2015-2022, hold-out 2023-26 (aperto UNA volta, solo per cluster che passano).

**Cancelli per cella:** PF netto IS >= 1,30 e OOS >= 1,20; >= 100 operazioni IS e >= 60 OOS; anni positivi >= 60% (anni con >= 3 operazioni); PF OOS a costo doppio >= 1,10. **Cluster:** per ogni (segnale, lato) sono 8 celle: valido solo se >= 3 passano e il PF IS mediano delle 8 e >= 1,15. Controllo ingressi casuali (stesse barre di regime, 100 ripetizioni): bandiera per sistema di trend (rango atteso >= 90), non blocca. **Se un cluster long passa:** correlazione mensile con GoldenZoe (soglia |rho| <= 0,5: entrambi sono long dell'oro, probabile correlazione alta) e con GoldenArtu; un cluster correlato oltre 0,5 NON e un nuovo EA scorrelato (resterebbe una variante di GoldenZoe).

**Previsioni (scritte prima):** P1 il lato long ha PF IS 1,1-1,5 e OOS 1,0-1,3 (l'oro e salito 22 anni), il lato short PF < 1,0. P2 probabilita che almeno un cluster long passi i cancelli: 20%; che poi abbia correlazione <= 0,5 con GoldenZoe: 30% di quel 20%. P3 nessun cluster short passa (90%). P4 hold-out: se un cluster passa, regge al 50%.

**Se nessun cluster passa o la correlazione e alta:** pullback chiuso; sull'oro restano GoldenZoe, GoldenArtu e GoldJack; per un terzo EA scorrelato bisogna cambiare mercato o usare i set di Wim solo se Claudio decide.
