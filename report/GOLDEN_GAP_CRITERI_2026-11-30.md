# Gap dell'oro: criteri scritti PRIMA dei risultati (30/11/2026)

**Domanda:** il gap di riapertura dell'oro (dopo il weekend e dopo la pausa giornaliera) si puo sfruttare, in fade (verso la chiusura precedente) o in continuazione? Famiglia nuova, indipendente da GoldenZoe/GoldenArtu.

**Dati (solo descrittivi, guardati per scegliere le soglie, NON i risultati):** oro M1 FTMO 2004-26, riga a 00:00 con tickvol > 2000 scartata. Il mercato riapre alle 01:05 circa (ora server) dopo la pausa giornaliera (3.932 eventi) e il lunedi dopo il weekend (1.129 eventi: 508 nel 2004-14, 418 nel 2015-22, 203 nel 2023-26). Gap = apertura della prima barra dopo la pausa meno la chiusura dell'ultima prima, diviso per l'ATR(14) giornaliero dei giorni gia chiusi. Distribuzione del |gap|/ATR: weekend mediana 0,08, 90% sotto 0,28; pausa giornaliera mediana 0,03, 90% sotto 0,10.

**Griglia, 72 celle (contatore prove gap = 72):** famiglia {W weekend, D pausa giornaliera} x soglia (W: 0,15 / 0,25 / 0,40 ATR; D: 0,07 / 0,10 / 0,14 ATR) x direzione {fade, continuazione} x stop {0,5 / 1,0 ATR giornaliero dall'ingresso} x uscita {E1 a tempo 4 ore, E2 a tempo 24 ore, E3 take profit a distanza |gap| nella direzione del trade con limite 24 ore}. Ingresso a mercato all'apertura della prima barra; stop e target valutati a minuti (stop prima del target nella stessa barra). Costo 0,80 USD per oncia a operazione (spread di riapertura piu largo del normale: ipotesi, da misurare); stress a costo doppio.

**Periodi:** IS 2004-2014, OOS 2015-2022, hold-out 2023-26 (aperto UNA volta, solo per cluster che passano).

**Cancelli per cella:** PF netto IS >= 1,30 e OOS >= 1,20; operazioni >= 50 IS e >= 30 OOS (gli eventi sono rari: soglia piu bassa dei motori intraday); anni positivi >= 60% fra gli anni con >= 3 operazioni; PF OOS a costo doppio >= 1,10. **Cluster (anti-overfitting):** famiglia x direzione x uscita e valida solo se almeno 3 delle sue 6 celle (soglia e stop) passano; cella isolata NON basta. Controllo ingressi casuali (stessi eventi, direzione casuale, 100 ripetizioni): per un sistema a pattern e cancello duro al 95 percentile solo per i cluster candidati.

**Previsioni (scritte prima):** P1 al massimo 2 celle su 72 passano. P2 il fade del weekend con target = gap (E3) ha PF > 1,1 nel 2004-14 e decade dopo. P3 la pausa giornaliera non ha vantaggio (costi >= gap). P4 probabilita che un cluster passi tutto: 8%; che regga l'hold-out: 3%.

**Se nessun cluster passa:** famiglia gap chiusa; avanti con compressione H4/H1 e pullback nel trend.
