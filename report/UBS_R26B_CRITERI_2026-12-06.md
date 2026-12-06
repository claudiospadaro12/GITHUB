# UBS R26b - plateau di C10 e C37 (EURUSD M15 VolBrk di Wim): varianti nostre +-20% (criteri e previsioni scritti PRIMA dei numeri, 06/12/2026)

Contesto: in R26 solo C10 e C37 su 6 hanno passato i cancelli (famiglia NON promossa, 2/6). Il triage (`UBS_R26_TRIAGE_2026-12-06.md`) li da BASELINE_OK ma SCARTATI solo per **plateau non calcolato** (un solo set per EA). R26b misura il plateau: **stessi cancelli di R26, nessuna soglia cambiata**. **La riga va lanciata DOPO la fine di R22e (un tester alla volta).**

## Passate (48) - `UBS_NOTTE/JOBS_R26B.csv`, `gen_jobs_r26b.py`
- C10 e C37, 6 varianti ciascuno (N1-N6, seed 20261206/20261207), +-20% sui 9 parametri continui (`minSize`, `AtrPeriod`, `DevFactor`, `Exit_stop`, `Exit_limit`, `Exit_TrailSL_size/Start`, `Exit_TrailTP_size/Start`), valori arrotondati alla griglia di Wim (passo 5 per le uscite, 0,1 per DevFactor, 1 per AtrPeriod); **`minSize` passo 1** (la griglia di Wim, minimo 10 passo 5, renderebbe inerte C10). `VolCandles` e `VolMaxTrades` (interi 1-3) restano fissi. >= 5 dei 7 parametri attivi cambiati per variante.
- Limite: i TrailTP sono inerti (start oltre il TP) e il TrailSL di C37 e' inerte (start 65 oltre il TP 50): le varianti di C37 variano di fatto 5 parametri.
- 4 finestre: A 1 minuto 2004-11, B 2012-19, C 2020-26.10, T tick reali 2025-01..2026-11. Controlli NON rifatti (R26: C10 A/B/C/T = 1,79 / 1,27 / 1,48 / 1,32 su 35 op; C37 = 1,95 / 1,43 / 1,41 / 1,42 su 28 op).
- Deposito 100.000, lotto 0,1, `Risk=0`, EA WSC V9.5, set in `UBS_R26_SET.zip` (gia sul Desktop).

## Cancelli (identici a R26)
- Variante UTILIZZABILE: PF >= 1,15 in ognuno dei blocchi A, B, C con >= 50 operazioni per blocco; tick T PF >= 1,15 con >= 15 operazioni **e >= 0,75 del PF di T del controllo di R26 (C10 1,32 x 0,75 = 0,99; C37 1,42 x 0,75 = 1,07: nei fatti vale la soglia assoluta 1,15)**.
- **Set PROMOSSO** (plateau): >= 4 varianti su 6 utilizzabili. Se un set non arriva a 4/6: resta non promosso, nessun terzo giro con soglie diverse.
- Un set promosso entra nel triage STEP 4 con il plateau reale; il controllo con ingressi casuali resta da fare (cancello duro per i sistemi a pattern).

## Previsioni (probabilita)
- P1: C10 >= 4/6 varianti utilizzabili - 40%; C37 - 40%.
- P2: il tick T e' il cancello che fa cadere piu varianti (>= meta delle bocciature) - 70% (poche operazioni, 28-35).
- P3: PF mediano del blocco A (2004-11) delle 12 varianti sopra 1,50 - 65%; del blocco C (2020-26) sotto 1,40 - 60%.
- P4: mediana dei PF delle varianti sotto il controllo in B e C - 65%.
- P5: ci sono varianti con PF < 1,0 in almeno un blocco - 40%.

## Limiti
Set di Wim ottimizzati su 2004-2026: nessun blocco e' fuori campione; le varianti vicine misurano la robustezza dei parametri, non il vantaggio. Il tick ha 28-35 operazioni per variante (rumore alto). Una famiglia sola (EURUSD M15 VolBrk), probabile forte correlazione fra le varianti. EURUSD con stop virtuali e hard SL = 0 nei set, forex con posizioni anche nel weekend: non Friday-safe. Nessun consiglio su taglie.
