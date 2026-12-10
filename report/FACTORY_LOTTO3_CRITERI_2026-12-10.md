# Factory, campagna 2 / Lotto 3: famiglie intraday H1 valutate a LIVELLO DI FAMIGLIA (10/12/2026) - criteri e previsioni scritti PRIMA
Richiesta di Claudio: nuova campagna per EA nostri 'in maniera accurata'. Lezione delle campagne precedenti (artefatti su una sola coppia, lookahead di TF diversi): **ogni cella si giudica con gli STESSI parametri su TUTTI i mercati insieme (pooled) + ampiezza, non scegliendo la coppia migliore.** Friday-safe per costruzione (chiusura venerdi 20:00 server, uscita a tempo <= 24 barre H1).

## Mercati e periodi (13)
10 cross forex H1 BCM 2005-26 (costo a giro modellato dal registro `fastsim.MERCATI`), XAUUSD H1 (FTMO), NASUSD e SPXUSD (M1 NY -> H1 ora BCM). IS / OOS / HO come in `fastsim.MERCATI[...]['periodi']` (FX 2005-14 / 2015-22 / 2023-26). HO letto una volta, non guida nulla. Swap trascurabile (tenute <= 24 ore, flat il venerdi).

## 13 celle (parametri fissi, uguali per tutti i mercati, long+short)
- **L3A zscore H1 (reversione):** N {24, 72} x z {2,0; 3,0}; stop 2 ATR, uscita a tempo 12 barre.
- **L3B thrust H1:** k {1,5; 2,5} x mode {+1 continuazione; -1 inversione}; stop 1,5 ATR, uscita a tempo 6 barre.
- **L3E RSI(14) pullback H1 nel trend D1 (EMA200 D1, giorno precedente):** soglie {30/70; 25/75} x tempo {12; 24} barre; stop 2 ATR.
- **L3C ora del giorno, walk-forward:** per ogni mercato si sceglie SULL'IS la coppia (ora server 0-23, lato) con miglior media netta (48 candidati), tenuta 2 barre, e si misura su OOS e HO. Null: 2.000 coppie (ora, lato) casuali per mercato.
Contatore prove Factory: +13 (la soglia del rango casuale sale con il numero di prove della famiglia, `trial_counter.json`).

## Cancelli (invariati, `ea_factory/config/factory.json`, applicati al pooled in R netto)
G1 PF IS >= 1,25; G2 PF OOS >= 1,15; G3 operazioni IS+OOS >= 1.000 (pooled; il minimo 200 della Factory vale per un mercato); G4 anni di calendario positivi >= 60%; G5 costi x2 PF IS+OOS >= 1,10; **G6 ampiezza: >= 8 mercati su 13 con PF > 1 sia in IS sia in OOS (>= 30 operazioni per periodo);** G7 controllo con ingressi casuali (sistemi a pattern = cancello DURO, rango >= 95 su IS+OOS pooled, 100 repliche, solo per le celle che passano G1-G6); G8 plateau (parametri +-20%) solo per i sopravvissuti. Candidata = passa G1-G8 e HO pooled PF >= 1,0. Con 13 celle ci si aspetta ~0,65 falsi positivi al rango 95: una cella che passa ma non replica nel HO o nel plateau NON viene promossa. Regola 'scartato -> triage' solo per celle con PF IS >= 1,10 e n >= 1.000.

## Previsioni (probabilita' che si avverino)
P1 almeno una cella passa G1-G6: 20%. P2 nessuna candidata finale: 88%. P3 la migliore cella L3E ha PF IS pooled >= 1,15: 45%. P4 L3B inversione (mode -1) ha PF LORDO IS pooled < 1,05: 65%. P5 L3A ha PF netto IS pooled < 1,0 in tutte le 4 celle: 75%. P6 L3C OOS pooled PF < 1,05: 70%. P7 almeno una cella con ampiezza >= 8/13: 20%.

## AGGIUNTA (10/12, scritta DOPO aver visto i risultati dei 13 giri e PRIMA del giro seguente): L3C2 = tenuta piu lunga + stop vero
Dopo il giro L3C (tenuta 2 barre): **nessuna cella passa; unica cosa viva = ora del giorno**: PF LORDO IS 1,32 / OOS 1,14 / HO 1,18 ma netto 0,94 / 0,81 / 0,81, rango contro ore casuali 99,9, 0/13 ampiezza netta. I costi (circa 0,2-0,3 R a operazione con tenuta di 2 barre) mangiano il vantaggio. Regola 'si puo migliorare?': leva UNICA dichiarata = diluire i costi con tenuta piu lunga (H = 2, 4, 6, 8 barre H1) e uno stop VERO a 3 ATR (la Factory non genera EA senza SL; R = 3 ATR), stessa selezione (ora, lato) sull'IS per mercato, stessi 13 mercati, nessuna altra libera. 4 celle nuove (contatore +4); chiusura mai oltre il venerdi 20:00 server.
Cancelli L3C2: OOS PF netto >= 1,15; HO pooled PF netto >= 1,0 (lettura unica); ampiezza OOS >= 8/13 mercati con PF > 1; anni positivi (IS+OOS) >= 60%; costi x2 OOS PF >= 1,10; rango contro 2.000 coppie (ora, lato) casuali >= 95 (OOS). Previsioni: P8 almeno una H con OOS netto >= 1,15: 15%; P9 il PF netto OOS cresce da H=2 a H=8: 60%; P10 rango casuale >= 95 per la H migliore: 60%; P11 candidata finale: 7%. Limite dichiarato: orari in ora server BCM fissa (GMT+1), quindi con l'ora legale la stessa ora server corrisponde a un'ora di mercato diversa (l'effetto potrebbe sfocarsi).
