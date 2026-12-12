# R55: si puo migliorare Oil14 V04 (petrolio)? Leve una alla volta + Brent — risultati (12/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR55_20261212_1915`, 24/24 passate valide (qualita 99-100%), parser `backtest_pipeline/ubs_r55_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R55_2026-12-12.csv`. Criteri e previsioni scritti prima: `UBS_R55_CRITERI_2026-12-12.md`. Contatore prove petrolio: R51 6 + R55 24 = 30.

## 1. Controlli e Brent
Controlli = R51 al centesimo: C0W 212 op PF 1,58; C0T 190 op PF 1,40.
**Brent (UKOIL), Oil14 invariato: W 188 op PF 0,88 (-118); T 175 op PF 0,67 (-374), DD 0,45%. Il set PERDE sul Brent in entrambe le finestre** (PF 2024-25: 0,71 / 0,58; 2026: 0,99 / 0,72). Stessa finestra, stesso sottostante di fondo, altro feed.

## 2. Leve su USOIL (screening a 1 minuto, controllo W 1,58 / 212 op / PF 2024-25 1,18)
| Leva | Valore | PF W | op | PF 2024-25 | dPF |
|---|---|---|---|---|---|
| L01 L -20% | 6 | 1,65 | 224 | 1,12 | +0,07 |
| L02 L +20% | 10 | 1,46 | 204 | 1,16 | -0,12 |
| L03 R -20% | 6 | 1,61 | 217 | 1,16 | +0,03 |
| **L04 R +20%** | 10 | **1,70** | 203 | 1,20 | +0,12 |
| L05 countback -20% | 178 | 1,61 | 206 | 1,13 | +0,03 |
| L06 countback +20% | 268 | 1,52 | 216 | 1,22 | -0,06 |
| L07 MinDist -20% | 225,9 | 1,35 | 269 | 0,93 | -0,23 |
| **L08 MinDist +20%** | 338,8 | **1,77** | 170 | 1,21 | +0,19 |
| L09 UpDiff -20% | -56,5 | 1,53 | 206 | 1,03 | -0,05 |
| L10 UpDiff +20% | -84,7 | 1,38 | 215 | 1,05 | -0,20 |
| L11 DownDiff -20% | -18,8 | 1,58 | 211 | 1,04 | 0,00 |
| L12 DownDiff +20% | -28,2 | 1,57 | 214 | 1,26 | -0,01 |
| **L13 Exit_stop -20%** | 282,4 | **1,70** | 214 | 1,23 | +0,12 |
| L14 Exit_stop +20% | 423,5 | 1,53 | 207 | 1,11 | -0,05 |
| L15 Exit_limit -20% | 305,9 | 1,42 | 212 | 0,99 | -0,16 |
| L16 Exit_limit +20% | 458,8 | 1,43 | 205 | 0,98 | -0,15 |
| L17 TrailSL size -20% | 94,1 | 1,55 | 214 | 1,26 | -0,03 |
| L18 TrailSL size +20% | 141,2 | 1,47 | 211 | 1,04 | -0,11 |
| L19 TrailSL Start -20% | 47,1 | 1,61 | 213 | 1,28 | +0,03 |
| L20 TrailSL Start +20% | 70,6 | 1,49 | 208 | 1,01 | -0,09 |

**Leve candidate secondo la regola scritta (W >= 1,68, >= 70% operazioni, PF 2024-25 non peggiore, lato opposto non migliorativo): L04 (R +20%), L08 (MinDist +20%), L13 (Exit_stop -20%).** Guadagni +0,12 / +0,19 / +0,12 su 20 leve; il PF 2024-25 sale solo di 0,02-0,05 (1,20 / 1,21 / 1,23 contro 1,18). Il PF 2026 resta 1,64-2,27 in TUTTE le leve (il blocco che decide e sempre il 2026). Nessuna leva e adottata dal solo screening.

## 3. Previsioni: 2 su 6 giuste
P1 controlli riprodotti (90%) giusta. P2 almeno 1 candidata (40%) SBAGLIATA (ne escono 3). P3 almeno 5 leve neutre |dPF| < 0,05 (35%) SBAGLIATA (6). P4 almeno 8 leve peggiori di 0,10 (60%) SBAGLIATA (6). P5 Brent W passa il cancello (55%) SBAGLIATA (0,88). P6 Brent T passa (45%) giusta (0,67).

## 4. Lettura (onesta)
- **Il Brent boccia il set:** il PF di Oil14 su USOIL non si ripete sullo stesso mercato petrolifero con un altro feed: e specifico del WTI di BCM, o episodico del 2026 (aprile). Un vantaggio reale di tipo 'breakout sul petrolio' dovrebbe comparire almeno in parte sul Brent.
- **Le leve migliorano solo in campione:** su 25 mesi, con 20 leve (contatore 30 prove), 3 che salgono di 0,12-0,19 sono compatibili col caso, e il guadagno viene dal 2026 non dal 2024-25. 6 leve su 20 peggiorano di >= 0,10: il set non e su un altopiano largo.
- **Nessun passo a R56** (tick + plateau delle 3 candidate): non vale il costo con il Brent a 0,88 / 0,67. Se Claudio vuole comunque insistere, la prova utile non e un'altra leva ma un secondo periodo (non esiste sul BCM prima del 2024-09) o il feed FTMO `USOIL.cash` (nessuno storico nel tester).
- Petrolio: resta una gamba **non dimostrata** (Oil14 PF 1,58/1,40 su USOIL, 0,88/0,67 su UKOIL, quasi tutto nel 2026, 12-13% operazioni nel weekend). Correlazione con la flotta bassa (`CORR_OIL14_FLOTTA_2026-12-12.md`) ma non basta senza edge.

Nessun consiglio su taglie.
