# Il lato SHORT di GoldenZoe: criteri scritti PRIMA dei risultati (30/11/2026)

**Richiesta di Claudio (30/11):** trovare il lato short di GoldenZoe (oro H4, oggi solo long).
**Cosa sappiamo gia:** lo short speculare (rompe il minimo di N barre, stop 3 ATR, trail 3 ATR) NON ha vantaggio: LONGSHORT 2005-14 PF 0,73 contro il solo long (`GOLDENZOE_EA_CRITERI_2026-11-19.md`); l'oro ha una deriva rialzista 2004-26. Quindi lo short va cercato solo dove la deriva e contraria (regimi ribassisti) o con un'altra logica. **Rischio dichiarato:** e probabile che non esista.

**Dati e motore:** oro M1 FTMO 2004-26 (riga a 00:00 con tickvol > 2000 scartata), barre H4, ATR(14) come GoldenZoe, ingresso all'apertura della barra successiva, una posizione, uscita con stop iniziale e stop mobile (trail) come GoldenZoe, nessun target. Costi: 0,35 USD per oncia a operazione + swap short FTMO (circa 0,8% annuo del valore, prudente). Regime giornaliero calcolato SOLO con giorni gia chiusi (nessuna informazione futura): **R1** = chiusura D1 < SMA200 D1; **R2** = R1 e SMA50 < SMA200.

**12 celle in tutto (contatore prove short = 12), niente altro:**
- **Famiglia A, trend short con regime (6 celle):** regime {nessuno = controllo speculare, R1, R2} x canale N {20, 55} barre H4; stop 3 ATR, trail 3 ATR.
- **Famiglia B, spinta ribassista (6 celle):** barra H4 con range >= k x ATR(barra precedente), chiusura nel 25% basso e sotto la chiusura precedente; k {1,5, 2,0} x regime {nessuno, R1, R2}; stop 3 ATR, trail 3 ATR.

**Periodi:** IS 2004-2014, OOS 2015-2022, hold-out 2023-26 (aperto UNA volta, solo per celle che passano IS e OOS).

**Cancelli (tutti insieme):** PF netto IS >= 1,30 e OOS >= 1,20; >= 60 operazioni IS e >= 40 OOS (il filtro di regime riduce la frequenza: per questo soglie piu basse di quelle dei motori intraday); anni positivi >= 60% fra gli anni con almeno 3 operazioni; stop con la meta dei trade? no: **plateau** = le celle vicine (stesso regime e famiglia, altro N o k) con PF IS >= 1,15. **Controllo ingressi casuali** (stesse regole di uscita, 200 ripetizioni, ingressi SHORT casuali dentro le stesse barre di regime, stesso numero di operazioni): per un sistema di trend e una BANDIERA (rango atteso >= 90%, non blocca), non lo trasformo in cancello.

**Se una cella passa:** correlazione mensile con GoldenZoe long (atteso <= 0) e effetto sul drawdown del portafoglio (long + short, rischio uguale); solo dopo, EA e prova a tick.

**Previsioni (scritte prima):** P1 la cella speculare senza regime ha PF < 0,9 sia IS sia OOS. P2 con R1/R2 il PF IS sta fra 0,8 e 1,2 e 0-1 celle passano IS+OOS. P3 nessuna cella della famiglia B passa. P4 probabilita che almeno una cella passi tutti i cancelli: 15%; che regga anche l'hold-out: 7%.
