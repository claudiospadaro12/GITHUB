# Midas (Mida) V4 su oro FTMO M1 2018-2026.11: risultati (criteri e previsioni nell'addendum di `MIDA_REGOLE_E_CRITERI_2026-12-16.md`, scritti prima)

Simulatore `backtest_runner/simulatore/mida_v4.py` (Python, 3,3 milioni di barre M1 FTMO, orologio server FTMO), numeri completi in `MIDA_V4_RISULTATI_2026-12-16.txt`. Ciclo = ricostruzione approssimata (segno uguale al vero nel 92-93% delle barre).

## Esito: 0 candidate. PF lordo ~1,0 gia' prima dei costi.
| Versione | n IS/OOS/HO | PF netto IS / OOS / HO | PF LORDO IS / OOS / HO | costo/R mediano IS |
|---|---|---|---|---|
| V4a (flip SAR + ST + EMA + trend M15/H1 + cicli M1/M5/M15 = segno) | 206 / 91 / 48 | 0,38 / 0,42 / 0,46 | 0,99 / 0,79 / 0,65 | 0,43 |
| V4b (ciclo M5 libero) | 304 / 113 / 74 | 0,39 / 0,50 / 0,54 | 1,00 / 0,91 / 0,76 | 0,42 |
| V4c (nessun ciclo) | 529 / 212 / 153 | 0,35 / 0,50 / 0,53 | 0,97 / 1,00 / 0,80 | 0,43 |
| V4d (ciclo = pendenza) | 87 / 31 / 27 | 0,34 / 0,47 / 0,66 | 0,87 / 0,85 / 1,06 | 0,42 |
| V4e (V4a senza parziale, 3R fisso) | 197 / 86 / 47 | 0,67 / 0,55 / 0,54 | 1,20 / 0,81 / 0,68 | |
- Anni positivi 0/5 in IS per tutte le versioni (V4e 1/5). Costi x2: PF 0,12-0,39. Plateau (10 vicini): 0/10 con PF >= 1,15. Controllo in dollari FISSI (tetto 3 $, senza scalare col prezzo): V4a netto 0,53 / 0,46 / 0,39, lordo 1,02 / 0,76 / 0,56; V4c lordo 0,99 / 0,99 / 0,77: stesso verdetto.
- Il ciclo (ricostruito) non aggiunge nulla: V4a contro V4c lordo IS +0,014, netto +0,036. Ingressi casuali (stesso stato dei filtri, senza flip e senza ciclo, stessa gestione): V4a rango IS 99 / OOS 63, V4c IS 100 / OOS 95, ma sono PF di sistemi gia' sotto 0,5: il flip batte l'ingresso casuale ma resta sotto 1.
- Costo: il tetto dello stop scalato col prezzo (3 $ x prezzo/3650) rende R medio ~0,8 $ nel 2018-22 (oro 1.300-1.900): il costo fisso di 0,35 $ vale 0,43R in IS, 0,28R in OOS, 0,15R in HO. Anche a costo ZERO il PF lordo e' <= 1,0 (tranne V4e IS 1,20, che crolla in OOS 0,81 e HO 0,68).
- Il tetto dello stop scarta il 57% dei segnali (il SAR dopo il flip e' sull'estremo del trend precedente, spesso lontano).

## Triage (regola fissa 'scartato -> si puo migliorare?')
`ea_triage_routine/src/kill_switch.py` su V4a (370 operazioni 2017-26) e V4c (962): **SCARTA** per entrambe: nessuna leva porta il PF OOS a >= 1,05 con >= 100 operazioni OOS; lordo medio -0,077R (V4a) e -0,039R (V4c) contro costi 0,41-0,43R. Cartella `ea_triage_routine/SCARTATI/Mida_V4_20261216/`.

## Previsioni: 7/10 giuste
Giuste: P1 (10%: non passa), P2 (45%: lordo IS 0,99, non > 1,05), P3 (40%: il ciclo non aggiunge 0,10), P4 (85%: costo/R >= 12%, e' 43% in IS), P5 (20%: win 42%), P8 (75%: 206 operazioni IS), P10 (50%: 57% scartati). Sbagliate: P6 (55%: non perdenti 45%, non > 70%), P7 (20%: rango IS 99 ma OOS 63), P9 (55%: il PF OOS non scende di 0,15, e' piu' alto di 0,04).

## Limiti (da dire)
1) Ciclo ricostruito, non reale: se il vero ciclo avesse un vantaggio, la ricostruzione ne coglie in parte (92% dei segni); la differenza V4a-V4c e' ~0. 2) Prezzi standard, non Heikin Ashi; Supertrend/SAR/medie su M1 come nella live. 3) Spread fisso 0,30 $, nessun dato di spread nel file compatto. 4) La live e le guide sono di Paolo/Emiliano: gli esempi sono su UN giorno di forte discesa; il metodo non e' stato misurato su un campione dagli autori (80% su 50 demo e' un obiettivo, non un dato). 5) M3 non testato (Paolo: 'forse piu' solida'), ne' regole 'manuali' (calibrazione della forza, ritracciamento di M5 'valutato a occhio'): restano discrezionali. 6) Contatore prove Mida: 5 versioni + 2 controlli in dollari fissi + 10 vicini del plateau.

Conclusione: Midas cosi' come spiegata nella live e' una buona **routine di allenamento manuale** (regole chiare, stop piccolo, parziale e BE) ma il test automatico 2018-2026 non mostra un vantaggio lordo: i soldi si perdono nei costi di uno stop da 1 $ e in un'uscita che non ha edge. Nessun EA, nessun set.
