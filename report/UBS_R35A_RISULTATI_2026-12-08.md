# UBS R35A, risultato (08/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR35A_20261208_0123` (3 pezzi riuniti con `cat`, 49,7 MB, integro, 1.361 file). 76/76 passate valide. Parser: `backtest_pipeline/ubs_r35_parse.py`; dati `report/UBS_NOTTE/RISULTATI_R35A_2026-12-08.csv` e `_SET.csv`. Criteri e previsioni scritti prima: `UBS_R35_CRITERI_2026-12-07.md` (soglie NON cambiate). I report stanno dentro gli zip interni `ANNO80K_*.zip` (cartella `report\`): per leggerli vanno estratti uno per uno.

| Set | Controllo T (nostro / rif. R34A) | Varianti utilizzabili | Promosso (>=4/6) | PF tick mediano varianti |
|---|---|---|---|---|
| ndre_h (oro H1) | 2,56 / 2,56, 206 op: riprodotto | 6/6 | SI | 2,69 |
| kp_goldreaper_8006 (oro H1) | 2,38 / 2,52, 224 op: NON riprodotto (PF -0,14) | 5/6 | SI | 2,17 |
| kp_goldnew_a (oro D1) | 2,17 / 2,17, 73 op: riprodotto | 6/6 | SI | 2,10 |
| liveport_d (oro D1) | 3,22 / 3,27, 78 op: NON riprodotto (PF -0,05) | 2/6 | NO | 2,38 |

- **3 set su 4 promossi** (famiglie 'varianti nostre ±20%' utilizzabili). Nessuna variante cade su A (2004-11) o B (2012-19); le 5 cadute sono tutte sul cancello RELATIVO del tick (PF tick >= 0,75 x controllo).
- **liveport_d NON promosso solo per il cancello relativo:** il controllo ha un picco (3,22); le varianti hanno tick 1,91-2,82, tutte sopra 1,15 in assoluto. Verdetto scritto prima resta: NON promosso (stessa regola di R22d: nessuna soglia cambiata).
- **Controllo T non riprodotto per 2 set su 4 (P1 85%: SBAGLIATA):** operazioni identiche, PF diverso di 0,14 e 0,05. Probabile causa: aggiornamento di MT5 / dati tick fra le due corse (non verificato). Riserva dichiarata: per questi due set il confronto relativo e' meno solido.
- Previsioni (probabilita' scritte): P2 ndre_h 55% SI; P3 8006 50% SI; P4 goldnew_a 55% SI; P5 liveport_d 50% NO; P1 85% NO (sbagliata).
- Delta VARIANTE-CONTROLLO: la mediana tick delle varianti e' SOTTO il controllo in 3 set su 4 (ndre_h no): le varianti non migliorano, sono solo set diversi. Nessun valore scelto sul PF.
## Limiti
- **Non sono set diversi per il ban:** sono varianti ±20% dello stesso set; nelle misure precedenti conservano l'80-99% degli ingressi. R35 prova la robustezza, NON l'unicita' (la misura e' R39 e `set_variants`).
- Set di terzi (pacchetto di malek), tutti oro: una sola famiglia di mercato; D1 con quota di weekend non misurata; 1 minuto su H1 gonfia il PF (A/B di ndre_h e 8006 da leggere in relativo); tick 2025-26 con oro in rialzo.
- Resta da fare per i promossi: correlazione con la flotta, Friday-safe + hard SL, set PROP/MEDIO/ALTO (R37), nome scelto da Claudio.
