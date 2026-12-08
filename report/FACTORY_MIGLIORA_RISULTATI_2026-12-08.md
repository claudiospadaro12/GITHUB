# Factory: "si puo migliorare?" sui 4 candidati deboli: risultati (08/12/2026)

Criteri e previsioni scritti prima: `FACTORY_MIGLIORA_CRITERI_2026-12-08.md` (incluso l'addendum sulla specificita delle leve di uscita, scritto prima di lanciare). Codice: `ea_factory/migliora.py` (screening, scelta sull'IS, specificita), cifre complete in `ea_factory/migliora_out.json`, specifiche delle leve scelte in `ea_factory/specs/migliora/`, verdetti del tribunale in `ea_factory/verdetti/*_A2|_B2|_C1|_D4_2026-12-08.md`. Contatore prove aggiornato (`ea_factory/trial_counter.json`: 93 nel file, riallineato a 138 dei documenti + 20 leve + 2 vicini + 4 tribunali = 165). **Nessuna soglia modificata.**

## Esito in una riga

**0 miglioramenti reali su 4 candidati (20 leve).** Le due leve che hanno alzato l'IS di piu (C1 +0,20, D4 +0,16) non superano la regola scritta: C1 non migliora l'OOS e non e specifica, D4 non passa i cancelli duri del tribunale. ClauBigben e USDCAD restano scartati, GBPJPY Donchian resta com'era (gia PROMUOVI su IS/OOS, HO < 1).

## Tabella (PF IS / OOS / HO, n operazioni; la leva scelta sull'IS e in grassetto)

| Cand. | Leva | IS | OOS | HO | Ritenzione IS+OOS |
|---|---|---|---|---|---|
| **A** baseline (ClauBigben, filtro 12:00) | | 1,26 (176) | 1,40 (139) | 1,33 (57) | |
| A1 | niente venerdi | 1,22 | 1,34 | 1,50 | 84% |
| **A2** | **volrel 0,8-2,0** | **1,29 (171)** | **1,35 (131)** | 1,29 (56) | 96% |
| A3 | EMA D1 100 | 1,24 | 1,38 | 1,16 | 83% |
| A4 | stop 1,5 ATR | 1,06 | 1,45 | 1,33 | 110% |
| A5 | tempo 30 barre | 1,25 | 1,25 | 1,16 | 100% |
| **B** baseline (USDCAD) | | 1,36 (163) | 1,05 (136) | 0,76 (70) | |
| B1 | niente barra 12:00 | 1,36 | 1,02 | 0,71 | 90% |
| **B2** | **niente venerdi** | **1,36 (145)** | **1,12 (115)** | 0,83 (58) | 87% |
| B3 | volrel | 1,32 | 1,08 | 0,77 | 97% |
| B4 | EMA D1 100 | 1,23 | 0,98 | 0,77 | 86% |
| B5 | stop 1,5 ATR | 1,19 | 1,01 | 0,79 | 115% |
| **C** baseline (GBPJPY Donchian 55 H4) | | 1,35 (298) | 1,42 (258) | 0,94 (118) | |
| **C1** | **trend EMA D1 200** | **1,55 (197)** | **1,39 (166)** | 0,95 (79) | 65% |
| C2 | volrel | 1,34 | 1,42 | 1,10 | 96% |
| C3 | compressione D1 | 1,01 | 1,45 | 0,61 | 58% (non ammissibile) |
| C4 | niente venerdi | 1,35 | 1,46 | 0,84 | 90% |
| C5 | trail 4 ATR | 1,15 | 1,57 | 0,84 | 83% |
| **D** baseline (Nasdaq RSI pullback long) | | 1,30 (126) | 1,09 (73) | 0,94 (62) | |
| D1 | volrel | 1,30 | 1,18 | 0,97 | 96% |
| D2 | EMA D1 100 | 1,19 | 1,02 | 0,88 | 88% |
| D3 | stop 3 ATR | 1,35 | 0,86 | 1,28 | 84% |
| **D4** | **tempo 30 barre** | **1,46 (123)** | **1,29 (73)** | 1,01 (61) | 98% |
| D5 | RSI p1 35 | 1,09 | 0,97 | 1,40 | 168% |

## Giudizio sulle 4 leve scelte (regola R1-R4)

| Leva | R1 IS +0,10 | R2 OOS >= base e >= 1,15 | R3 specificita | R4 tribunale | Lettura |
|---|---|---|---|---|---|
| A2 volrel (ClauBigben) | no (+0,03) | no (1,35 < 1,40) | rango sottoinsiemi 47 (< 99) | SCARTA: rango casuale IS/OOS 98/99 contro 99 | **rumore**: il filtro toglie il 4% delle operazioni, PF pooled invariato (1,32); DD PROP 5,4 -> 5,0% |
| B2 niente venerdi (USDCAD) | no (0,00) | OOS 1,12 < 1,15 | sottoinsiemi 70; 0 di 4 giorni alternativi > meta guadagno (irrilevante, guadagno IS nullo) | SCARTA: OOS 1,12, rango 99/93 | **rumore**; l'ipotesi "barra 12:00" si trasferisce male (B1 OOS 1,02 < 1,05) |
| C1 trend EMA200 (GBPJPY) | si (+0,20) | **no (1,39 < 1,42)** | **rango sottoinsiemi 77,6 (< 99)** | PROMUOVI (come la baseline), bandiera rango 82/98 | **rumore**: l'IS sale togliendo il 35% delle operazioni ma non e piu specifico di una potatura casuale; HO 0,95 (invariato, solo riportato); DD PROP 5,9 -> 4,2% (effetto meno operazioni) |
| D4 tempo 30 (Nasdaq) | si (+0,16) | si (1,29) | si: i due vicini 24/36 tengono (IS 1,43/1,50; pooled 1,37/1,40 > 1,22) | **SCARTA**: n 196 < 200; rango casuale 99/**67** | **non e un EA**: gli ingressi non battono i casuali nell'OOS (67); l'allungare l'uscita avvicina l'EA al buy-and-hold di un indice in rialzo (HO 1,01); DD PROP 6,9 -> 4,9% |

Specificita delle uscite (R3 per le leve non-filtro) verificata solo per la leva scelta: D4 ok (altopiano 24/36 barre).

## Previsioni verificate

- P1 (almeno una leva ammissibile con IS +0,10) 85%: **si** (C1, D4).
- P2 (almeno un miglioramento reale) 15%: **no (0)**.
- P3 (PROMUOVI via leva: ClauBigben 12% / USDCAD 4% / Nasdaq 3% / GBPJPY reale 15%): **tutti no**.
- P4 (>= 3 candidati su 4 perdono piu di meta del guadagno IS nell'OOS) 65%: **no** (2 su 4: A2 e C1; D4 anzi guadagna di piu in OOS).
- P5 (GBPJPY HO >= 1,00) 35%: **no** (0,95).
- P6 (le 5 esclusioni alternative non battono B1) 25%: non valutabile, B1 non e stata scelta e non guadagna nulla su USDCAD.
- P7 (<= 4 leve con IS +0,10 e OOS >= base) 70%: **si** (1: D4).

## Onesta e limiti

- **Nulla e davvero migliorato.** Le "vittorie" in campione (C1, D4) sono compatibili con rumore da 20 leve sugli stessi dati: la scelta sul massimo IS e un filtro di selezione, e i test di specificita e i cancelli duri lo confermano. Come V4 del 01/12.
- ClauBigben: il collo di bottiglia e il rango degli ingressi casuali sull'IS (98 contro 99): nessuna leva lo sposta senza prove nuove o dati indipendenti; resta categoria B per decisione di Claudio.
- GBPJPY Donchian non ha bisogno di leve per i cancelli (il rango e bandiera); il suo problema e il regime (HO 0,94), che nessun filtro testato sposta. La variante C1 ha DD PROP piu basso ma solo perche opera meno.
- Candidati NON provati: argento/rame D1 e Ichimoku (motivo nel file dei criteri).
- Limiti generali: motore a barre, costi fissi, swap forex non modellato, un solo feed, campioni piccoli, 20 leve + vicini sugli stessi dati. Nessuna correlazione con GoldenZoe calcolata (nessuna leva reale), nessun test MT5.
- **Problema d'ambiente:** durante il lavoro un altro processo ha modificato `ea_factory/tribunale.py` (aggiunti `zscore`/`thrust` come sistemi a pattern) lasciando `fam = ...` dentro un commento: il tribunale va in `NameError: fam` su qualunque specifica. Ho eseguito C1 e D4 con una copia temporanea della versione di HEAD (poi cancellata) e non ho toccato il file. Va corretto da chi lo sta modificando. Anche `fastsim.py` e `trial_counter.json` sono stati toccati in parallelo (nuovi mercati FXD/CMD, swap_short): non cambiano i numeri dei miei mercati; il contatore e condiviso, il numero finale (165) include anche prove altrui eventuali.
