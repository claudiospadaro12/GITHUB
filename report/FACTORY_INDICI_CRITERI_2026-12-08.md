# EA Factory, famiglie nuove su INDICI (non oro): criteri e previsioni PRIMA dei numeri (08/12/2026)

**Obiettivo:** strategie nostre da zero su indici, scorrelate dall'oro, nel tribunale della Factory. Nessun dato o set di Wim. Script `ea_factory/indici_famiglie.py` (usa `fastsim.pf/metriche` e il registro dei D1 lunghi). Nessun test e' stato lanciato prima di questo file.

## Gia' chiuso (NON ripetuto)
Overnight/intraday, giorno della settimana, turn-of-month, RSI(2), momentum cross-sectional mensile (33 D1, 21/11); coppie/valore relativo D1 (23/11); IBS D1 (28/11); gap fade, momentum prime/ultime 30 minuti e griglia 300 celle, ORB, MAX-MIN notte, swing breakout H1 Nasdaq, Donchian D1 e H4, breakout oro->indici, RSI pullback H4. **Sovrapposizione dichiarata:** la famiglia A e' parente di RSI(2)/IBS (stessa classe: ritorno alla media breve), con in piu' regola Connors a 7 giorni e filtro di volatilita' realizzata (VIX-proxy), su un paniere di 6 indici invece che su 33 D1 con la regola RSI.

## Dati, costi, periodi
- D1 Yahoo `/tmp/claude-0/d1/D1_*.csv`, paniere fisso scelto prima: **Nasdaq100, Dow30, DAX, CAC40, Nikkei225, HangSeng** (qualita' dell'apertura misurata: >= 0,93 dal 2004 per tutti; HangSeng 2004+ 1,0). Le barre con apertura = chiusura precedente o massimo = minimo sono "cattive": un'operazione che ENTRA su una barra cattiva viene scartata (il filtro usa solo la qualita' del dato, non l'esito).
- **Periodi identici a `factory.json`:** IS 2004-2014, OOS 2015-2022, HO 2023-2026 (riportato, mai usato per scegliere). Famiglia C solo su Nasdaq100, Dow30, DAX, CAC40 (scadenza = terzo venerdi', Nikkei/HangSeng hanno calendario diverso).
- **Costi:** 0,02% del prezzo a giro (come i D1 del registro) + swap long 5%/anno e short 2%/anno sul nozionale per notte tenuta (`(data uscita - data ingresso) / 360`). Risultati in R = pnl / (stop_atr x ATR14 della barra precedente), costi in R.
- **Esecuzione:** segnale sulla chiusura di t, ingresso all'apertura di t+1 (famiglia D: al livello, con gap all'apertura se oltre il livello); stop fisico intrabarra (gap: all'apertura); uscite su segnale eseguite all'apertura della barra dopo (mai a una chiusura conosciuta solo dopo); uscita a tempo alla chiusura della barra prestabilita.
- **Venerdi' / niente weekend:** ogni posizione ancora aperta all'ULTIMA barra della settimana (venerdi', o giovedi' se festivo) viene chiusa alla chiusura di quella barra. Nessuna posizione attraversa il weekend. Rientro: solo con nuovo segnale (nessun rientro automatico della stessa idea il lunedi').
- Una posizione per mercato alla volta. Solo lato long salvo dove scritto (B, E).

## Le 5 famiglie (una sola specifica di riferimento ciascuna, scritta ora; nessuna scelta su griglia)
**A. MR7V, ritorno alla media a 7 giorni con filtro VIX-proxy.** Long all'apertura di t+1 se la chiusura di t e' la piu' bassa degli ultimi `n`=7 giorni (inclusa t), chiusura t > SMA(`sma`=200) e percentile della volatilita' realizzata a 10 giorni (dev.std. rendimenti log) sui 252 giorni precedenti >= `volpct`=60. Stop 3 ATR (`stop_atr`). Uscita: chiusura = massimo degli ultimi 7 giorni (esecuzione all'apertura dopo), oppure alla chiusura della 5a barra, oppure ultima barra della settimana. Tunable: n, sma, volpct, stop_atr.
**B. REGSW, cambio di regime settimanale.** All'apertura della prima barra di ogni settimana: LONG se chiusura precedente > SMA(`sma`=100) e percentile di vol < `vl`=50; SHORT se chiusura < SMA100 e percentile vol >= `vs`=70; altrimenti fermo. Uscita ultima barra della settimana; stop 3 ATR. Tunable: sma, vl, vs, stop_atr. (Sistema di regime: il controllo casuale e' una bandiera, non un cancello, come per i sistemi di trend.)
**C. OPEX, settimana di scadenza opzioni.** Long all'apertura della prima barra della settimana che contiene il terzo venerdi' del mese, uscita ultima barra della settimana, stop 3 ATR. Tunable: stop_atr (un solo parametro: vicini solo sullo stop). Paniere Nasdaq100, Dow30, DAX, CAC40.
**D. NR7, compressione giornaliera e rottura (Crabel).** Giorno t con range piu' piccolo degli ultimi `nr`=7 (incluso t). Giorno t+1: ordine stop buy a H_t + 0,05 ATR e stop sell a L_t - 0,05 ATR (una sola operazione al giorno; se entrambi i livelli sono toccati nella stessa barra vale quello piu' vicino all'apertura); uscita alla chiusura della stessa barra, stop `stop_atr`=1,0 ATR dal prezzo di ingresso (pessimista: se nella barra di ingresso il minimo/massimo tocca lo stop, e' stop). Long e short. Tunable: nr, stop_atr.
**E. WREV, inversione settimanale relativa fra indici.** Ogni lunedi' (prima barra della settimana) classifica i 6 indici per rendimento della settimana precedente (chiusura ultima barra / chiusura della settimana prima): LONG il peggiore, SHORT il migliore, entrambi fino all'ultima barra della settimana, stop 3 ATR a gamba. Tunable: stop_atr (e `lb`=1 settimana: nessun vicino calcolabile).

## Cancelli (identici a `config/factory.json`, soglie NON abbassate)
PF IS >= 1,25; PF OOS >= 1,15; operazioni IS+OOS (paniere unito) >= 200; anni positivi >= 60%; PF con costi x2 (anche swap x2) IS+OOS >= 1,10; plateau: >= 80% dei vicini (+-20% e +-40% di ogni tunable, uno alla volta) con PF IS+OOS > 1,0; **controllo ingressi casuali (500 repliche, stesse uscite e filtri, stessa frequenza): rango >= 95 + log2(1 + prove precedenti della famiglia) in IS e OOS, cancello DURO per A, C, D, E (per cautela anche D, che nella Factory sarebbe un sistema di breakout); per B bandiera (rango atteso >= 90).** Aggiunta piu' severa mia (dichiarata): almeno meta' dei mercati del paniere con PF IS+OOS > 1,0 (coerenza fra mercati). Contatore prove: `trial_counter.json`, chiavi `idx_A`..`idx_E`, +1 per specifica; le prove di leva del triage non sono candidati ma sono elencate nel risultato.

## Previsioni (probabilita' scritte prima)
| Fam. | PF IS >= 1,25 | PF OOS >= 1,15 | rango casuale >= 95 in IS e OOS | PROMUOVI |
|---|---|---|---|---|
| A MR7V | 35% | 35% | 30% | 6% |
| B REGSW | 15% | 20% | (bandiera) 40% >= 90 | 3% |
| C OPEX | 12% | 15% | 10% | 2% |
| D NR7 | 8% | 10% | 8% | 1% |
| E WREV | 8% | 10% | 10% | 1% |
Almeno UNA famiglia PROMUOVI: 10%. Per ogni famiglia con >= 100 operazioni e verdetto SCARTA: STEP 1-2 della `ea_triage_routine` (leve scelte sull'IS, giudizio sull'OOS, HO solo riportato). Limiti dichiarati prima: D1 Yahoo (indici, non CFD), motore a barre giornaliere (ordine di tocco dentro la barra non noto), nessun tick, costi stimati, nessuna prova sul feed BCM/FTMO.
