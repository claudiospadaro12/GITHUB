# UBS R40 — prova del generatore di varianti strutturali su YenZoe (criteri e previsioni scritti PRIMA, 08/12/2026)

**Cosa e.** Claudio: «utilizziamo il generatore per provarne uno». Set scelto: **YenZoe MEDIO** (USDJPY D1, set nostro, magic 983012; un'altra famiglia rispetto al NasLory di R39: D1, forex). `backtest_pipeline/gen_varianti_strutturali.py` ha prodotto controllo + 9 varianti (la combinata C salta: parametri assenti), `report/UBS_NOTTE/JOBS_R40.csv`. Il set e identico a quello provato in R27 (MEDIO con venerdi 20:30 e hard SL) a parte il commento. Il controllo si riprende da R27: W1 PF 1,83 / 124 op, W2 PF 2,10 / 131 op; qui e comunque rifatto (passate Y0W1, Y0W2) per confrontare gli ingressi.

**Passate.** 10 set (V0-V9) x 2 finestre a 1 minuto, USDJPY, deposito 80000 = 20 passate, stima 1-2 ore. W1 2013-01 -> 2020-01-01, W2 2020-01 -> 2026-11-13. Zip dei set `UBS_R40_SET.zip` (1 file, `YenZoe_MEDIO.set`); le varianti sono applicate con `-Imposti` (stesso metodo di R39).

**Varianti:** V1 L/R x0,5 (9/2); V2 L/R x1,5 (27/4); V3 countback x0,5 (90); V4 countback x1,6 (290); V5 offset ingresso x0,5; V6 offset x2; V7 MinDist x3; V8 combinata A (L/R x0,6, countback x0,5, offset x0,6); V9 combinata B (L/R x1,4, countback x1,6, offset x1,5, MinDist x2).

**Cancello (identico a R39, soglie non toccate).** Variante UNICA+PF = ingressi in comune con il controllo (stessa direzione, entro 5 minuti) <= 30% **e** PF >= 1,20 con >= 60 operazioni, in **entrambe** le finestre. Controllo riprodotto: operazioni +-3%, PF +-0,03 rispetto a R27. Sovrapposizione misurata in W1 e W2 separatamente. Contatore prove campagna: +20.

**Previsioni (probabilita che si verifichino):**
- P1 almeno una variante e UNICA+PF in entrambe le finestre: **15%**.
- P2 sovrapposizione mediana delle 9 varianti (5 min) sotto il 60%: **55%** (D1: ~19 ingressi/anno, un pivot diverso sposta l'ingresso di giorni).
- P3 in W1 almeno 6 varianti su 9 hanno PF sotto il controllo: **70%**.
- P4 almeno una variante con sovrapposizione <= 30% ma PF < 1,20 (cioe «diversa ma senza edge»): **55%**.
- P5 V7 (MinDist x3) e inerte (identica al controllo): **40%**.
- P6 il controllo e riprodotto: **85%**.

**Limiti dichiarati:** una sola famiglia di set, un solo EA; il set e di origine community (hangsan_JPYc), PF in calo verso il presente; D1 con poche operazioni (124-131 per finestra): le varianti con meno di 60 operazioni non sono giudicabili; la sovrapposizione non e una misura di cosa le prop considerano copia.
