# UBS R61 — varianti nostre ±20% dei 3 Dow di Sander (14/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR61_20261214_2108`, parser `backtest_pipeline/ubs_r61_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R61_2026-12-14.csv`. Criteri e previsioni: `UBS_R61_CRITERI_2026-12-14.md` (scritti prima). 54/54 passate valide (qualità 98-100%).

## Esito (variante utilizzabile = W1 >= 1,15 e W2 >= 1,15 e tick >= 1,15 con >= 0,75 x controllo; promosso se >= 4/6)

| Set | Controllo R60 (W1 / W2 / tick) | Varianti utilizzabili | Verdetto |
|---|---|---|---|
| US30_1H_Scalp_A | 1,21 / 1,31 / 1,19 | **1/6** (V2) | NON promosso |
| **US30_1H_Scalp_D** | 1,26 / 1,40 / 1,30 | **4/6** (V1, V3, V5, V6) | **PROMOSSO (al limite)** |
| UBS_US30_Daily_H_P006 | 1,28 / 1,36 / 1,21 | **3/6** (V1, V3, V6) | NON promosso |

Dettaglio (W1 / W2 / tick, operazioni tick):
- Scalp_A: V1 1,05/1,26/1,12; **V2 1,35/1,15/1,17**; V3 1,32/1,32/1,13; V4 0,95/1,19/1,02; V5 1,17/1,27/1,13; V6 1,23/1,32/1,10 (cadono quasi tutte sul tick 1,10-1,13).
- Scalp_D: **V1 1,22/1,32/1,27; V3 1,17/1,35/1,33; V5 1,29/1,43/1,39; V6 1,33/1,32/1,23**; V2 1,24/1,25/1,11 e V4 1,26/1,26/1,12 cadono sul tick.
- Daily_H: **V1 1,35/1,27/1,17; V3 1,23/1,21/1,17; V6 1,32/1,22/1,23**; V2 cade su W2 (1,13), V4 sul tick (1,12), V5 sul tick (1,02).

Mediane (varianti contro controllo): W1 Scalp_A 1,20 (1,21), Scalp_D 1,25 (1,26), Daily_H 1,275 (1,28); tick 1,125 (1,19), 1,25 (1,30), 1,17 (1,21): le varianti stanno quasi sempre un filo sotto il controllo (come in tutte le R-serie), nessuna scopre un vantaggio nuovo; massimo W1 1,35, nessuna sopra 1,50.

## Previsioni (7/8 giuste)
P1 (54 valide, 85%) giusta; P2 (Scalp_D promosso, 45%) SBAGLIATA (promosso 4/6); P3 (Scalp_A, 30%) giusta; P4 (Daily_H, 30%) giusta; P5 (>= 1 set promosso, 60%) giusta; P6 (mediana W1 sotto il controllo in >= 2 set, 65%) giusta (3/3); P7 (>= 1 variante sopra il controllo al tick, 80%) giusta (Scalp_D V3 1,33 e V5 1,39); P8 (nessuna W1 > 1,50, 70%) giusta.

## Limiti
- **Robustezza, non unicità:** le varianti ±20% hanno 80-99% di ingressi in comune con l'originale (misura su NasLory/R31): non rendono il trade unico.
- Scalp_D promosso con il minimo (4/6) e il tick mediano 1,25 contro 1,30; PF 1,2-1,4 = edge piccolo; netto a 0,1 lotti +250/+480 su 100.000 a finestra.
- Operazioni sotto 2 minuti: Scalp_A 18-32%, Scalp_D 9-22%, Daily_H 13-19% (Upcomers vieta il tick scalping < 2 min; FTMO conta le richieste); weekend: Scalp_A 0,5-2,4%, Scalp_D 0,4-1,2%, Daily_H 6-9% (non Friday-safe, senza hard SL).
- Set di terzi; W1 su `US30F_T` (FTMO importato, spread riempito 2020-21); tick solo 23 mesi, 2025-26 con Dow in rialzo. Correlazione con DowCla/NasLory già misurata: <= 0,23 (`CORR_DOW_SANDER_2026-12-14.md`), ma Scalp_A-Scalp_D 0,60.
- Non misurati: flottante / giorno peggiore insieme a DowCla.

## Prossimi (decide Claudio)
Se Scalp_D va avanti: nome tuo PRIMA dell'uso, set PROP/MEDIO/ALTO con venerdì + hard SL (attenzione: nei set UBS l'hard SL è spesso ridondante, gli ordini hanno già SL/TP), lotto reale da misurare, magic in FestiviGuard, specifiche US30.cash. Scalp_A e Daily_H chiusi come famiglie (restano controlli R60).
