# Short di GoldenZoe, V2 ASIMMETRICO: criteri scritti PRIMA dei risultati (30/11/2026)

**Perche:** la V1 (0/12) usava per lo short gli stessi stop e trail del long (3 ATR). L'ipotesi della Sala (ribassi piu rapidi e violenti dei rialzi) vuole uscite diverse e piu veloci. Questa V2 le prova, con regole fisse, senza toccare il long.

**Dati/motore:** quelli della V1 (`GOLDENZOE_SHORT_CRITERI_2026-11-30.md`: oro M1 FTMO 2004-26, barre H4, ingresso all'apertura successiva, costi 0,35 USD + swap short 0,8% annuo, regime D1 su giorni chiusi). Barra di uscita: stop prima del TP/trail nella stessa barra (pessimista).

**Griglia, 72 celle (contatore prove short = 12 + 72 = 84):** ingresso = chiusura sotto il minimo delle N barre H4 precedenti, N {8, 12, 20}; regime {nessuno, R1, R2}; stop iniziale {1,5, 2,5} ATR; uscita {X1 trail 1,5 ATR, X2 trail 2,5 ATR, X3 take profit fisso a 2R (nessun trail), X4 uscita a tempo dopo 12 barre H4 (2 giorni) con il solo stop iniziale}.

**Periodi:** IS 2004-2014, OOS 2015-2022, hold-out 2023-26 (aperto UNA volta, solo per cluster che passano).

**Cancelli per cella:** PF netto IS >= 1,30 e OOS >= 1,20; >= 60 operazioni IS e >= 40 OOS; anni positivi >= 60% (anni con >= 3 operazioni). **Cluster (anti-overfitting, 84 prove):** una famiglia (stessa uscita e stesso regime) e valida solo se **almeno 3 celle** di quella famiglia passano IS e OOS e il PF IS minimo delle celle vicine (N o stop diversi) e >= 1,15; una cella isolata NON basta. Controllo ingressi casuali (100 ripetizioni, stesse barre di regime): bandiera, rango atteso >= 90. Stress costi: PF a costo doppio >= 1,10 sull'OOS.

**Previsioni (scritte prima):** P1 le uscite X3 (TP 2R) e X4 (a tempo) battono i trail X1/X2 in IS, perche i ribassi sono rapidi. P2 in OOS ogni cella perde almeno 0,3 di PF rispetto all'IS (come nella V1). P3 nessun cluster passa; probabilita che almeno un cluster passi tutto: 10%; che regga anche l'hold-out: 4%.

**Se nessun cluster passa:** lo short asimmetrico e chiuso come famiglia; GoldenZoe resta solo long; si passa all'upgrade del long e a famiglie nuove (gap, compressione H4, pullback).
