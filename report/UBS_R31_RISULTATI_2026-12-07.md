# UBS R31 - risultato: varianti nostre di nas100_H1_L (07/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR31_20261206_2339`, 21/21 passate valide, parser `backtest_pipeline/ubs_r31_parse.py` / `ubs_r31_analisi.py`, csv `report/UBS_NOTTE/RISULTATI_R31_2026-12-07.csv`. Criteri e previsioni scritti prima: `UBS_R31_CRITERI_2026-12-07.md`.

| Variante | W 1 min 2024-26 (PF / op) | T tick 2025-26 (PF / op) | L 1 min 2015-19 (PF / op, anni+) | Utilizzabile |
|---|---|---|---|---|
| V0 controllo | 1,64 / 198 | 1,25 / 171 | 1,67 / 517 (5/5) | - |
| V1 | 1,31 / 164 | **1,09** / 144 | 1,74 / 457 (5/5) | NO (tick < 1,15) |
| V2 | 1,48 / 230 | 1,32 / 200 | 1,54 / 579 (5/5) | si |
| V3 | 1,71 / 175 | 1,37 / 153 | 1,89 / 476 (5/5) | si |
| V4 | 1,79 / 257 | 1,46 / 225 | 1,46 / 665 (5/5) | si |
| V5 | 1,61 / 256 | 1,45 / 221 | 1,42 / 638 (4/5) | si |
| V6 | 1,56 / 174 | 1,26 / 151 | 1,75 / 472 (5/5) | si |

- **Controllo riprodotto al centesimo** (W 198 op / 1,64, T 171 op / 1,25 = R30).
- **Famiglia PROMOSSA: 5/6 varianti utilizzabili (cancello >= 4/6).** Tutte le 6 passano W; l'unica a cadere e V1 sul tick (1,09). Mediana PF tick delle varianti 1,35 (sopra il controllo 1,25); DD tick 0,10-0,15% a 0,1 lotti, come il controllo.
- **L (2015-2019, `NASUSD_EXT_T`)**: PF 1,42-1,89, 4-5 anni su 5 positivi per ogni set, controllo compreso. **Per il cancello alla lettera (qualita >= 90%) L e NON GIUDICABILE: il report indica 'qualita 0%'** (simbolo personalizzato con sole barre da 1 minuto, nessun tick reale) e spread 0: il PF assoluto e gonfiato dai costi a zero, si legge solo come confronto relativo. Dice soltanto che il vantaggio non e limitato al 2025-26: le varianti si comportano come il controllo.
- **Weekend/durata (misura nuova, definizione: durata >= 2 giorni o uscita in settimana precedente; NON uguale al 11% di R30):** durata mediana 2,2-2,5 h su W/T, quota weekend 15-19% su W/T (21-26% su L). Set non Friday-safe.

## Previsioni
P1 promossa (40%): SBAGLIATA (5/6). P2 controllo riprodotto (85%): giusta. P3 mediana tick varianti sotto il controllo (65%): SBAGLIATA (1,35 > 1,25). P4 controllo L >= 1,10 (55%): giusta sul numero (1,67), ma non giudicabile per qualita. P5 almeno una variante batte il controllo di >= 0,10 sul tick (30%): SBAGLIATA (V3 +0,12, V4 +0,21, V5 +0,20). P6 L valida (60%): SBAGLIATA (qualita 0%). Giuste 2 su 6.

## Limiti (non cancellati dalla promozione)
Un solo edge: le varianti sono lo stesso sistema (S/R breakout sul Nasdaq H1), set di terzi popolare (IS di Wim 2020-23; il periodo 09/2024-11/2026 e fuori campione ma e una finestra di 26 mesi con indici in rialzo, quasi tutto 2025); 2026 a pareggio in R30; senza i 3 migliori PF 1,16 (R30); 15-19% di operazioni che attraversano il weekend: non adatto al funded Standard senza guardia del venerdi. Che 5 varianti su 6 migliorino o eguaglino il controllo sul tick, con il controllo gia nella parte bassa, suggerisce che il controllo e un punto un po' sfortunato dell'area, non un picco: lettura, non misura. Promuovere la famiglia NON la rende candidata per la flotta. Servono ancora: controllo con ingressi casuali (sistema a pattern: cancello duro), correlazione con la flotta, set Friday-safe con hard SL, nome e magic propri (da decidere PRIMA dell'uso), eventuale secondo periodo con storico FTMO US100 (feed FTMO non disponibile). Nessun consiglio su taglie.

## Controllo con ingressi casuali (07/12, `report/NAS100L_NULL_RISULTATI_2026-12-07.txt`, `backtest_runner/simulatore/nas100l_null.py`)
Approssimato (M1 HistData fino al 31/07/2026, uscite del set replicate a mano, 400 estrazioni, stesse ore e stessa quota long): **alla pari (entrate reali simulate contro casuali con le stesse uscite) rango 100% al tick e a 1 minuto** (reale 1,80 / 1,86 contro null p95 1,37 / 1,45, massimo 1,66 / 1,74): cancello 95 superato. La fedelta e' debole (simulazione 1,80 / 1,86 contro tester 1,25 / 1,64: ottimistica, niente tick) e il PF del tester contro il null da solo 88% al tick / 99,5% a 1 minuto, non e' il verdetto. 29 operazioni oltre il 31/07/2026 non simulabili. Il null non replica gli ordini stop sui livelli. Lettura: il vantaggio non e' un artefatto di ore e direzioni, ma il margine sul tick resta stretto.
