# UBS R41 — NasLory: "entry at breakout" contro "retest after breakout" (TestVersion di Wim)
Scritto il 08/12/2026 PRIMA di vedere un risultato. Strumento: `Ultimate_Breakout_EA_TestVersion.ex5` (Wim, luglio 2026, non decompilato), set `TV_NasLory_breakout.set` salvato da Claudio (identico a NasLory_MEDIO v2 + 3 parametri nuovi: `EntryModel` 1=breakout / 2=retest, `RetestTrigger` (50-500, "pips"), `LimitOrderExpiration` (ore, 0-10)). Il file retest differisce dal breakout in 4 byte (solo EntryModel).

## Passate (11, 1-3 ore)
W = 1 minuto 2024-01..2026-11-13, NASUSD_T, deposito 80000, mod 1 (controllo di R33/R39: 184 op, PF 1,56, DD 2,91%).
T = tick reali 2025-01..2026-11-13, mod 4 (controllo R33: 158 op, PF 1,25).
| job | EntryModel | Trigger | Scadenza ore | finestre |
|---|---|---|---|---|
| V0 | 1 (breakout) | - | - | W, T |
| V1 | 2 | 50 | 0 | W, T |
| V2 | 2 | 150 | 0 | W, T |
| V3 | 2 | 500 | 0 | W, T |
| V4 | 2 | 50 | 2 | W |
| V5 | 2 | 150 | 2 | W |
| V6 | 2 | 500 | 2 | W |
Valori scelti nella griglia dichiarata da Wim (50 predefinito, 500 massimo), non sul risultato. L'unita del trigger non e nota: la sonda la misura (distanza fra il livello e il prezzo dell'ordine trigger).

## Cancelli (come R39/R40, soglie invariate)
1. Controllo V0 riprodotto: W 184 op +-3% e PF +-0,03 rispetto a R33; T 158 op e PF 1,25 +-0,03. Se non riprodotto, R41 non giudica (la TestVersion non coincide con la 9.5/9.93).
2. Funziona: una variante retest che apre >= 30 operazioni su W.
3. Unica = ingressi in comune con V0 (stessa direzione, entro 5 min) <= 30%, E PF >= 1,20 con >= 100 operazioni su W, E su T PF >= 1,15 con >= 50 op e >= 0,75 x PF di V0.
4. Famiglia retest promossa solo se almeno 2 delle 6 varianti W passano il cancello 3 (e le T 1-3 lo confermano).

## Previsioni (prima dei risultati; giusta se p>=50% e avviene, o p<50% e non avviene)
- P1 il controllo V0 riproduce R33 al centesimo: 65%.
- P2 almeno una variante retest funziona (>= 30 op): 90%.
- P3 il numero di operazioni scende in tutte le retest (meno di V0): 85%.
- P4 almeno una variante retest ha ingressi in comune <= 30%: 30%.
- P5 almeno una variante passa il cancello 3 (unica + PF >= 1,20, >= 100 op): 10%.
- P6 il PF mediano delle retest e minore di V0: 60%.
- P7 scadenza 0 (nessuna scadenza propria) lascia ordini limit pendenti a lungo e aumenta le operazioni rispetto a 2 ore: 55%.

Limiti: una finestra di 26 mesi con indici in rialzo, un solo set di terzi, modalita sperimentale di Wim, modello a 1 minuto (gonfia i set veloci), spread/slippage dei limit non simulati bene. Nessun consiglio su taglie.
