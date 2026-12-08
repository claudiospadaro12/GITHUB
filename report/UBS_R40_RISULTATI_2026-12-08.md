# UBS R40 — prova del generatore su YenZoe (USDJPY D1, MEDIO): risultati (08/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR40_20261208_0928`, 20/20 passate valide (qualita 99-100%), 1 minuto, deposito 80.000, finestre W1 2013-2019 e W2 2020-2026. Parser `backtest_pipeline/ubs_r40_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R40_2026-12-08.csv`.

**Controllo (V0):** W1 PF 1,83 / 124 op (= R27 al centesimo); W2 PF 2,14 / 132 op (R27: 2,10 / 131: operazioni nel +-3%, PF +0,04 contro il +-0,03 scritto: cancello superato di 0,01, dichiarato).

| Var | Cosa cambia | W1 PF / op | W1 in comune 5 min | W2 PF / op | W2 in comune 5 min |
|---|---|---|---|---|---|
| V1 | L/R x0,5 | 1,86 / 228 | 54% | 1,63 / 239 | 54% |
| V2 | L/R x1,5 | 2,51 / 88 | 100% | 2,32 / 101 | 100% |
| V3 | countback x0,5 | 1,63 / 117 | 99% | 2,17 / 127 | 99% |
| V4 | countback x1,6 | 1,96 / 127 | 98% | 2,16 / 136 | 97% |
| V5 | offset x0,5 | 1,74 / 122 | 90% | 2,25 / 125 | 78% |
| V6 | offset x2 | 1,46 / 139 | 74% | 1,64 / 147 | 58% |
| V7 | MinDist x3 | 2,31 / 100 | 100% | 2,27 / 104 | 100% |
| V8 | combinata A | 1,87 / 198 | 53% | 1,62 / 199 | 51% |
| V9 | combinata B | 1,78 / 92 | 87% | 2,40 / 90 | 70% |

**Esito: 0 su 9 varianti passano il cancello** (<= 30% ingressi in comune e PF >= 1,20 con >= 60 op in entrambe le finestre). Il PF resta alto in quasi tutte (1,46-2,51: il vantaggio e robusto alla struttura), ma gli ingressi restano condivisi: minimo 51-54% (V1, V8), e anche queste due ci arrivano aggiungendo operazioni (198-239 contro 124-132) e contengono il 77-99% degli ingressi dell'originale. V9 in W2 ritrova solo il 48% degli ingressi originali ma il 70% dei suoi sta nell'originale.

## Previsioni scritte prima (`UBS_R40_CRITERI_2026-12-08.md`)
Regola: giusta se un evento con p >= 50% avviene o uno con p < 50% non avviene.
P1 (>= 1 unica+PF, 15%): non avvenuta -> **giusta**. P2 (mediana sovrapposizione < 60%, 55%): mediane 90% (W1) e 78% (W2) -> **sbagliata**. P3 (>= 6 su 9 con PF sotto il controllo in W1, 70%): 4 su 9 -> **sbagliata**. P4 (almeno una con <= 30% ma PF < 1,20, 55%): nessuna <= 30% -> **sbagliata**. P5 (V7 inerte, 40%): non inerte (100 op contro 124, PF 2,31) -> **giusta**. P6 (controllo riprodotto, 85%): W1 si, W2 PF +0,04 contro il +-0,03 -> **al limite, non rispettato alla lettera**. Giuste 2 su 6 (P6 al limite).

## Conclusione
Seconda famiglia (D1 forex dopo il Nasdaq H1) con lo stesso verdetto: **il generatore non produce set uniformemente diversi e redditizi**; la struttura cambia i trade solo se si aggiunge rumore o si perde l'edge. Il vantaggio del set e robusto (plateau di struttura), ma e lo stesso vantaggio. Il generatore non si estende ai ~100 set; nessuna ottimizzazione sui parametri strutturali. Resta: EA nostri e miscele diverse di EA fra le challenge. Limiti: due famiglie, set di terzi, 1 minuto, sovrapposizione degli ingressi (non e la definizione di copia delle prop). Contatore campagna +20.
