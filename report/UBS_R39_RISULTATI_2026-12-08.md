# R39 — pilota NasLory, 12 varianti STRUTTURALI (08/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR39_20261208_0810`, 13/13 passate valide (qualita 100%), XAUUSD no: NASUSD_T 1 minuto 2024-26, deposito 80.000, set NasLory MEDIO.
Parser `backtest_pipeline/ubs_r39_parse.py`. Controllo V0: PF 1,56, 184 op, DD 5,02%.

| Var | Cosa cambia | PF | Op | DD% | Ingressi comuni 5 min | 1 h | Esito |
|---|---|---|---|---|---|---|---|
| V1 | L/R x0,5 | 1,41 | 524 | 7,26 | 38% | 44% | PF ok, non unica (il controllo e ritrovato al 100%) |
| V2 | L/R x1,5 | 1,24 | 116 | 6,75 | 100% | 100% | non unica |
| V3 | countback 100 | 1,56 | 159 | 5,10 | 100% | 100% | non unica |
| V4 | countback 300 | 1,35 | 198 | 5,48 | 94% | 96% | non unica |
| V5 | struttura H2 | 1,04 | 97 | 7,39 | 82% | 87% | ne unica ne PF |
| V6 | struttura H4 | 1,97 | 55 | 3,75 | 62% | 71% | ne unica ne PF (55 op) |
| V7 | offset x0,5 | 1,68 | 185 | 5,70 | 82% | 92% | non unica |
| V8 | offset x2 | 1,37 | 200 | 5,87 | 68% | 90% | non unica |
| V9 | MinDist x3 | 1,56 | 184 | 5,02 | 100% | 100% | inerte (identica) |
| V10 | combinata A (L/R x0,6, cb 100, offset x0,6) | 1,47 | 397 | 8,29 | 37% | 45% | PF ok, non unica (il controllo e ritrovato al 74%) |
| V11 | combinata B | 1,05 | 139 | 8,42 | 74% | 89% | ne unica ne PF |
| V12 | combinata C (H2) | 1,08 | 144 | 8,17 | 75% | 86% | ne unica ne PF |

**Cancello (unica = <= 30% ingressi comuni entro 5 min E PF >= 1,20 con >= 100 op): 0 su 12.**

## Lettura
- Le due piu vicine, V1 e V10, scendono al 37-38% e tengono il PF (1,41 / 1,47): ma lo fanno **aggiungendo operazioni** (524 e 397 contro 184). Contengono ancora gli ingressi dell'originale (100% / 74%): non sono un'altra strategia, sono la stessa piu del rumore.
- Le varianti che cambiano davvero la struttura (H2/H4, combinate B/C) perdono il vantaggio (PF 1,04-1,08) oppure restano con troppo poche operazioni (V6: PF 1,97 su 55 op, non giudicabile).
- V9 e inerte. Il PF alto di V7 (1,68) sta con l'82% di ingressi uguali: e lo stesso edge.
- Un set di Wim con PF decente non diventa "unico" cambiando la sua struttura: l'edge sta nei livelli che il mercato offre, e chi li cambia o perde l'edge o resta sovrapposto.

## Previsioni scritte prima (`UBS_R39_CRITERI_2026-12-07.md`)
P1 (>= 1 variante <= 30%) 55%: **sbagliata** (minimo 37%). P2 (>= 1 unica+PF) 30%: **giusta** (non e avvenuto; corretto il 08/12: prima l'avevo contata sbagliata). P3 (H2/H4 le meno sovrapposte) 60%: **sbagliata** (V1, V10 piu basse). P4 (V1, V10 PF sotto il controllo) 65%: **giusta**. P5 (mediana sovrapposizione < 60%) 70%: **sbagliata** (mediana 78,5%). P6 (>= 6 varianti con op +-25%) 60%: **sbagliata** (5). Regola di conteggio: giusta se un evento con p >= 50% avviene o se uno con p < 50% non avviene. **Giuste 2 su 6** (P2 e P4).

## Conclusione e limiti
- Il generatore di varianti strutturali NON produce set "unici e redditizi" su NasLory: non si estende ai ~100 set (nessuna ottimizzazione corta di parametri strutturali giustificata da questo pilota).
- Una sola famiglia, un solo periodo (26 mesi con Nasdaq in rialzo), 1 minuto, controllo con PF 1,56 (il tick era 1,25). Il PF delle varianti e in campione.
- Non e una misura di cosa le prop considerano copia: e una misura della sovrapposizione degli ingressi.
- **Strada che resta: spina dorsale di EA NOSTRI (Zoe, Artu, ClauBigben, GoldichiClau, YenZoe, DowCla...) e miscele DIVERSE di EA fra una challenge e l'altra (= portafogli unici, il criterio di Wim); set di terzi solo come complemento.** Contatore prove campagna +13.
