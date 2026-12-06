# MAX-MIN della notte: parti discrezionali tradotte in regole oggettive (07/12/2026) — criteri scritti PRIMA dei numeri

Richiesta di Claudio ("insistiamo"): provare le parti che nel corso sono a occhio (correlazioni fra indici, livelli del giorno prima, trend, reversal). Contatore prove: 40 gia fatte + 42 celle = 82.

## Dati e orologio
Nasdaq/S&P `NASUSD_M1_*`/`SPXUSD_M1_*` 2010-2026 (ora di New York -> CET con DST USA ed EU); Dow `US30.cash` FTMO 2020-2026 (2019 escluso: orologio diverso; FTMO = NY+7 con DST USA). DAX non rifatto (gia 0/16 con due round; storico vero solo 2019-20H1 e 2024).

## Strategia base (fissa, da PDF e questionario)
Box notturno 00:00-05:59 CET (max/min). Ordini STOP a box +-buffer 0,06% del prezzo (= 10 punti su Nasdaq 15.000 circa), validi nella finestra: **US 15:30-17:00 CET** (ordine messo a 15:29) oppure **EU 09:00-11:00 CET**. Un solo lato; entrambi toccati nella stessa barra = giornata saltata; l'ordine non parte se alla barra pre-finestra il prezzo e gia oltre il livello; gap = fill all'apertura. SL 0,25% (30 punti equivalenti), target 0,25 / 0,73 / 0,94% (30/87/113), 1/3 per target, SL a pari dopo il T1, uscita a +180 minuti. Costo 0,02% per operazione (x2 e zero per sensibilita).

## Regole oggettive (7 filtri x 2 finestre x 3 mercati = 42 celle)
- N: nessun filtro (controllo).
- C: i partner (gli altri due indici, quelli disponibili quel giorno) hanno gia rotto il proprio box +-buffer nella stessa direzione entro la barra d'ingresso; altrimenti giornata saltata.
- L: salta se il massimo (long) / minimo (short) del giorno prima sta fra l'ingresso e l'ingresso +- 0,25% (ostacolo).
- T: solo nella direzione del trend: chiusura giorno prima sopra (long) / sotto (short) la EMA200 giornaliera.
- C+T, C+L+T.
- R (reversal): all'ostacolo del box SENZA conferma dei partner si entra CONTRO la rottura (limite al livello, SL/target speculari).

## Periodi e cancelli (come tutte le prove, soglie non toccate)
Nasdaq/S&P: IS 2010-2017, OOS 2018-2022, HO 2023-2026; Dow: IS 2020-21, OOS 2022-23, HO 2024-26. Cancelli: n >= 100 in IS e in OOS (sotto = non giudicabile), PF netto >= 1,15 in IS e OOS, t >= 2,5, anni positivi >= 60%, costi x2 PF >= 1,0. Se una cella passa: controllo ingressi casuali (cancello duro, sistema a pattern) e solo dopo hold-out.

## Previsioni (scritte prima)
- P1: 0 celle su 42 passano (80%).
- P2: il filtro C da' il PF lordo migliore fra i filtri ma non sopravvive ai costi (60%).
- P3: R (reversal) peggiore di N sia in IS sia in OOS (65%).
- P4: finestra EU peggiore della US sugli indici USA (55%).

## RISULTATI (07/12/2026, `backtest_runner/simulatore/maxmin_notte_corr.py`, tabella completa in `MAXMIN_NOTTE_CORRELAZIONI_RISULTATI_2026-12-07.txt`)
**0 celle su 42 passano.** Base N: Nasdaq US PF netto 0,88 IS / 0,86 OOS / 0,88 HO (lordo 1,04 / 1,00), S&P US 0,92 / 0,96, Dow US 0,93 / 0,71: nessun vantaggio lordo. Il filtro C (conferma degli altri indici) alza il lordo in OOS (EU Nasdaq 1,48, S&P 1,52) ma in IS resta 0,88-0,99 e in HO crolla (0,60-0,66): effetto instabile, i campioni con C sono piccoli (60-250 operazioni). L e T non aiutano; CT/CLT sul Nasdaq US danno IS 1,01-1,07 / OOS 1,25-1,37 con soli 53-106 operazioni (n<100, non giudicabile; HO 0,92-0,96). Dow: C/CT in IS 1,45-1,64 ma OOS 0,38-0,58. R (reversal) peggiore di N in OOS quasi ovunque. Previsioni: P1 giusta, P2 sbagliata nel senso (C migliora il lordo solo in OOS, non e' coerente), P3 giusta (R peggiore di N sul Nasdaq e sul Dow US; sullo S&P IS migliore ma OOS 0,76), P4 non confermata (US e EU simili, EU peggiore sul Nasdaq IS). Contatore prove: 82. Famiglia chiusa come EA sulle regole oggettive; restano discrezionali solo lettura "a occhio" dei livelli/S&D/volumi: nessun dato per giudicarli.
