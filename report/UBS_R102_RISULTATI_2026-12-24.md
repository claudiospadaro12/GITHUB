# R102: varianti nostre di B27 e V3h, risultati (24/12/2026)

**Cosa e: la prova di robustezza (+-20% sui parametri) dei due set di indici USA che avevano passato R100: B27 (Nasdaq H1) e V3h (Dow M15). Cosa cerchiamo: capire se il vantaggio regge quando si spostano un po' i parametri (set promosso se >= 4 varianti su 6 passano i cancelli scritti prima). NON rende i trade unici.**

Zip `ANNO_ORO_GRADINI_UBSR102_20261224_0910`: **38/38 passate valide**, qualita dello storico 98-100%. Parser `backtest_pipeline/ubs_r102_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R102_2026-12-24.csv`. Controlli M e T = valori di R100 (B27 261 op PF 1,88 / tick 234 op PF 1,58; V3h 130 op 1,77 / 116 op 1,43), non rifatti.

## Esito
| Set | Varianti utilizzabili | Verdetto (>= 4/6) |
|---|---|---|
| **B27** (ustec basa-2-7702, Nasdaq H1) | **6/6** | **PROMOSSO** |
| **V3h** (US30_VOL_M15_h, Dow M15) | **2/6** (V2, V6) | **NON promosso** |

**B27:** PF 1 minuto 1,56-1,80 (mediana 1,64), **PF tick 1,26-1,46 (mediana 1,41, nessuna sotto 1,15 e nessuna sopra il controllo 1,58)**, storico `NASUSD_F_T` 2020-23 PF 1,50-1,60 su 511-731 operazioni (controllo V0X 1,64 su 510). Il tick cala di circa 0,15-0,3 PF rispetto al controllo in tutte le varianti: il vantaggio c'e ma il controllo era il punto piu alto. 2026 >= 2025 in 4 varianti su 6. Ingressi in comune col controllo entro 5 minuti: **62-89% (mediana 73-74%)**: piu diversi dalle altre famiglie (80-99%), ma 5 varianti su 6 prendono PIU operazioni (+13/+53%), quindi si aggiungono ingressi, non si cambiano solo.

**V3h:** fragile. Cadono V1 (69 op a tick, PF 1,07; 76 op a 1 minuto), V3 e V4 (storico 2020-23 PF 0,95 e 0,85 = in perdita proprio nel periodo di Wim), V5 (85 op < 100 a 1 minuto); passano solo V2 (tick 1,80, 112 op) e V6 (1,68). Ingressi comuni 94-95% (mediana): sono quasi lo stesso set. Il controllo storico W1 (V0W1) ha PF 2,20 su 153 op.

## Previsioni (scritte prima)
P1 B27 promosso 45%: **giusta**. P2 V3h promosso 40%: **sbagliata** (2/6). P3 mediana tick sotto il controllo per entrambi 65%: meta (B27 1,41 < 1,58 si; V3h 1,56 > 1,43 no). P4 V0X PF >= 1,15 55%: **giusta** (1,64). P5 V0W1 PF >= 1,15 65%: **giusta** (2,20). P6 almeno una variante sopra il PF tick del controllo, per entrambi 80%: meta (V3h 4/6, B27 0/6). P7 ingressi comuni >= 80% 85%: meta (V3h si, B27 no). P8 >= 2 varianti B27 con PF tick < 1,15 50%: **sbagliata** (0). P9 V3h 2026 >= 2025 in maggioranza 55%: **sbagliata** (1/6). **Quadro: 3 giuste, 3 a meta, 3 sbagliate.**

## Limiti (da ricordare)
- Set di terzi con IS probabile 2020-23; il test tick e 26 mesi con indici in rialzo; la finestra X di B27 su `NASUSD_F_T` ha spread fisso 1,80 e punti non scalati al prezzo (solo riferimento relativo).
- Netti minuscoli a 0,1 lotti (B27 tick +223/+339 su 100.000 per variante); DD tick 130-185.
- Nessuna chiusura del venerdi ne hard SL nei set di prova; la quota del sabato non e stata riportata per le varianti.
- B27 e lo stesso mercato di NasLory (correlazione mensile gia misurata 0,40 con NasLory/YenZoe, `CORR_B27_V3H_2026-12-24.md`): aggiunge diversificazione parziale, non da oro. V3h correlato con DowCla (0,47 mensile a 1 minuto, 0,65 a tick): non lo proponiamo.
- Le varianti +-20% sono robustezza, non unicita (R19/R31/R61).

## Prossimo passo (decide Claudio)
B27: set PROP/MEDIO/ALTO con chiusura del venerdi 20:30 BCM / 21:30 FTMO + hard SL, magic nuovi, **nome scelto da Claudio PRIMA dell'uso**, poi riga di prova stile R62/R94 (lotto reale, DD 3/6/10%, peggior giorno, venerdi). V3h: chiuso, nessuna riga. Nessun consiglio su taglie.
