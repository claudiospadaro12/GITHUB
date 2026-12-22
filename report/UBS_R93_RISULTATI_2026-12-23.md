# R93 risultato: varianti nostre di UBS-US30-D1-IU03_Short-1 (zip `ANNO_ORO_GRADINI_UBSR93_20261222_0752`)

Parser `backtest_pipeline/ubs_r93_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R93_2026-12-23.csv`. Criteri e previsioni scritti prima: `UBS_R93_CRITERI_2026-12-23.md`. Set di terzi, 6 varianti +-20% (seed 20261223), 0,1 lotti, deposito 100.000. **24/24 valide** (qualita 98-100%). Controlli = R92: W1 1,49/90 op, W2 1,41/61, T 6,01/32, T1 6,51/32.

| Variante | W1 PF/op | W2 PF/op | T PF/op | T1 PF | T/T1 | Esito |
|---|---|---|---|---|---|---|
| V1 | 1,54 / 83 | 1,93 / 57 | 2,87 / 31 | 3,41 | 0,84 | utilizzabile |
| V2 | 1,61 / 95 | 1,54 / 63 | 2,09 / 32 | 2,00 | 1,05 | utilizzabile |
| V3 | **1,15** / 87 | 1,68 / 60 | 6,18 / 32 | 6,67 | 0,93 | utilizzabile **al limite** (W1 1,15 = soglia) |
| V4 | 1,33 / 110 | 1,07 / 78 | 1,35 / 42 | 1,84 | 0,73 | NO (W2 1,07; anche T/T1) |
| V5 | 1,54 / 85 | 1,45 / 60 | 2,23 / 31 | 2,12 | 1,05 | utilizzabile |
| V6 | 1,12 / 76 | 0,84 / 47 | 1,18 / 26 | 1,33 | 0,89 | NO (W1 1,12, W2 0,84) |

**Verdetto scritto prima: famiglia promossa se >= 4/6 varianti utilizzabili = 4/6 (V1, V2, V3, V5) ALLA LETTERA, ma V3 passa W1 a 1,15 esatto (display a 2 decimali) e V4/V6 cadono.** Soglie non modificate.

**Letture:**
- Il controllo T 6,01 era fortuna su 32 operazioni: le varianti hanno T mediano ~2,2 (V3 6,18 e identico al controllo, quindi un solo livello con lo stesso pattern); nessuna variante sotto 1,15 a tick (minimo 1,18).
- **Non sono set unici:** ingressi del controllo ritrovati nella variante entro 5 minuti, mediana 92,5% (W1) / 93,5% (W2) / 95,5% (T); minimo 75% (V6). Come R19/R31/R57: robustezza, non unicita.
- **Il vantaggio e quasi tutto 2026:** nel 2024 W2 negativo in 5 varianti su 6 (-6/-35/-60/+8/-49/-72), nel 2025 misto, il 2026 pesa il grosso (T: 2026 +77..+118 contro 2025 da -44 a +28). Netto a tick +14..+146 su 100.000 a 0,1 lotti: edge piccolo.
- 21-28% delle operazioni dura meno di 2 minuti (durata mediana circa mezz'ora su un set D1: da capire); a cavallo del sabato 0-7%.

**Previsioni (6 giuste su 8):** P1 24 passate valide: giusta. P2 famiglia promossa (40%): SBAGLIATA (4/6, al limite). P3 mediana T sotto il controllo: giusta. P4 almeno una T < 1,15 (50%): SBAGLIATA (minimo 1,18). P5 mediana W1 sotto 1,49 (60%): giusta (1,43). P6 >= 4 varianti entro +-30% di operazioni W1: giusta (6/6). P7 ingressi comuni >= 70%: giusta. P8 nessuna variante W1 > 1,80 (65%): giusta (max 1,61).

**Stato:** IU03_Short-1 e promosso come famiglia dai cancelli (4/6), non una promozione a flotta: un solo mercato (Dow, scorrelato da DowCla, NasLory, ScalpTommy 0,03-0,09 mensile), 2026 dominante, non Friday-safe, senza hard SL, durata mediana breve con 21-28% sotto 2 minuti (Upcomers vieta il tick scalping < 2 minuti). Prossimi se Claudio vuole: set PROP/MEDIO/ALTO con hard SL + venerdi (variante da scegliere con regola scritta: V1/V2/V5 = max del PF minimo fra W1/W2/T, V2 1,54/1,61 piu equilibrata) e nome suo PRIMA dell'uso; prova nel tester dei set nostri; DD per lotto. Contatore prove Dow: R92 32 + R93 24.
