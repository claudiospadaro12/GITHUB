# GoldJack: i 3 set PROP / MEDIO / ALTO (28/11/2026)
File: `forward_demo/GoldJack_set_PROP.set`, `_MEDIO.set`, `_ALTO.set` (UTF-16 come gli altri). Derivati dal set n. 4 `O04_XAUUSD_D1_GVD_SEL_p233` (motore UBS 9.5 di Wim, oro D1): **cambiano solo 3 righe** (verificato riga per riga): `StartLots`, `EA_MagicNumber`, `EA_Comment`. Nessun altro parametro toccato; Risk=0 (lotto fisso, scalato sul prezzo dall'EA).

| Profilo | StartLots | Magic | Commento | DD equity per profilo, conto 80.000: 2025-26 / hold-out 2023-24 / 2004-12 |
|---|---|---|---|---|
| PROP | 0,4 | 973311 | GoldJack PROP | 801 EUR (1,0%) / 1.468 (1,8%) / 2.997 (3,7%) |
| MEDIO | 0,9 | 973312 | GoldJack MEDIO | 1.803 (2,3%) / 3.303 (4,1%) / 6.743 (8,4%) |
| ALTO | 1,3 | 973313 | GoldJack ALTO | 2.604 (3,3%) / 4.771 (6,0%) / 9.740 (12,2%) |

**Come ho scelto i lotti (la scelta e' mia, decide Claudio):** DD equity per StartLots misurato: 7.492 EUR (2004-12), 3.670 (hold-out 2023-24), 2.003 (2025-26). Ho dimensionato sul periodo piu' sfavorevole del regime di prezzo recente (2023-24) puntando a circa 2% / 4% / 6% del conto da 80.000 (come ordine di grandezza dei profili di GoldenZoe: 2,9 / 6,0 / 9,5%).
**Perche' il DD per lotto cambia fra i periodi:** l'EA scala il lotto sul prezzo dell'oro (dai report: 0,99 lotti reali per StartLots 0,1 a oro 431). Piu' l'oro sale, piu' i lotti reali e il DD per StartLots calano; se l'oro tornasse a prezzi molto piu' bassi, lotti e DD per StartLots salirebbero (nello scenario 2004-12 ALTO supererebbe 8-10%). Questa e' una spiegazione coerente coi numeri, non verificata sul codice (.ex5 di terzi).
Limiti prop FTMO 2-Step (letti): giornaliera 5%, totale 10% statico. DD sulle chiusure e su equity del report, non include GoldenZoe; DD insieme a GoldenZoe: `UBS_TERZO_EA_DD_PORTAFOGLIO_2026-11-28.md`. Set di Wim (fuori flotta fino a decisione di Claudio); forward demo non partito; i set non sono stati provati nel tester con i nuovi lotti (il lotto scala linearmente in teoria, non misurato su GoldJack).
