# Challenge 80k con l'oro al ribasso (stress), 02/12/2026
**Domanda di Claudio:** se l'oro scende invece di salire, quanto diventano i 154 giorni del mix x1,75? **Metodo (scritto prima di vedere i risultati):** i set di Wim (GoldJack, Dow) hanno storia solo dal 2024, quindi lo stress si fa sui 3 EA NOSTRI (Zoe venerdi + Artu + GBPUSD_H, storia 2014-12..2026-11): 279 partenze ogni 14 giorni (2014-12..2025-07), classificate dal rendimento dell'oro nei 154 giorni dopo la partenza (cala > 5% / piatto +-5% / sale > 5%), stesse regole FTMO (+10% / +5%, 5% giornaliero, 10% statico). Script `challenge_oro_ribasso.py`, dati `CHALLENGE_ORO_RIBASSO_2026-12-02.csv`.

| Mix | Oro nei 154 gg | Partenze | Complete | Fallite | Mediana giorni | 75° perc. |
|---|---|---|---|---|---|---|
| x1,0 (Zoe 1,3 / Artu 0,9 / GBP 0,9) | cala >5% | 45 | 38 | 7 | 734 | 882 |
| | piatto | 97 | 80 | 17 | 694 | 1082 |
| | sale >5% | 137 | 131 | 6 | 424 | 526 |
| | TUTTE | 279 | 249 | 30 | 491 | - |
| x1,75 (Zoe 2,27 / Artu 1,57 / GBP 1,57) | cala >5% | 45 | 31 | **14** | 585 | 725 |
| | piatto | 97 | 64 | **33** | 434 | 860 |
| | sale >5% | 137 | 122 | 15 | 228 | 376 |
| | TUTTE | 279 | 217 | **62 (22%)** | 312 | - |

**Lettura:** con l'oro in salita il mix x1,75 dei 3 EA nostri ci mette 228 giorni; con l'oro in calo 585 (2,6 volte) e fallisce il 31% delle partenze (14/45); con l'oro piatto fallisce il 34%. Sull'intera storia 2014-26 il x1,75 fallisce il 22% delle partenze contro l'11% del x1,0. **Stima grezza** per il mix da 5 EA (154 giorni nel 2025-26 con oro in salita): 154 x 585/228 = circa 400 giorni (13 mesi), con una quota di fallite a due cifre; e solo una stima, perche GoldJack e il Dow non hanno storia in un oro al ribasso (non provati).
**Limiti:** 3 EA invece di 5; partenze sovrapposte (279 non sono indipendenti); 1 minuto; il flottante di GBPUSD e stimato; ``fallite`` = perdita giornaliera 5% o totale 10%.

## Con il guardiano (ABTG_Guardian v1.18), aggiunta del 02/12
**Domanda di Claudio:** 'se supera il 5% abbiamo il guardiano'. Il guardiano (set FTMO 4,5/9,5) a -4,5% giornaliero CHIUDE TUTTO e blocca fino al reset; a -9,5% totale blocca in modo definitivo; la pausa morbida a -4% blocca solo i nuovi ingressi e la leggono solo gli EA con `ABTG_PausaGuardian.mqh` (GoldenZoe_H4 e GoldenArtu NON lo includono: per loro vale solo il lockdown). Simulato in `challenge_oro_ribasso_guardiano.py` (stesse 279 partenze).
**Risultato 1: nello stress NESSUNA partenza fallisce per il 5% giornaliero.** Tutte le fallite (x1,0: 30; x1,75: 62, di cui 41 in fase 1 e 21 in fase 2) sono per il 10% TOTALE statico: perdita che si accumula in settimane, non una giornata. Il guardiano giornaliero non ha niente da bloccare.
**Risultato 2:** con il guardiano a 4,5% le fallite del x1,75 salgono da 62 a 89 su 279 (mediana dei completati 256 giorni contro 312): chiudere tutto realizza perdite che sarebbero rientrate. A 9,5% totale il blocco salva il conto dalla violazione ma la prova non si passa (stesso esito). Lo slittamento fino a 4,9% non cambia nulla (nessun caso fra 4,5 e 5%). **Il guardiano protegge dal giorno-disastro (gap, notizie) che il simulatore a 1 minuto non vede; non protegge dal logoramento.**

## Guardiano a 4,7% e taglie piu alte (02/12, domanda di Claudio 'come diminuire i giorni; guardiano al 5% messo a 4,7%')
`challenge_guardiano_47_taglie.py`, `CHALLENGE_GUARDIANO_47_TAGLIE_2026-12-02.csv`. Mix 5 EA (con GoldJack e Dow g), finestra 2025-26 (oro in rialzo), fallite su 90 partenze, giorni su partenze gen-giu 2025 (26/26 complete in tutte le righe). **Correzione:** nella simulazione del guardiano a 4,5% il controllo del 5% giornaliero scattava PRIMA del guardiano (errore d'ordine; le conclusioni di quel test restano valide perche nessuna partenza arrivava al 5% a x1,75, ma non valgono per taglie piu alte): qui il guardiano agisce prima.
| Taglia | Senza guardiano: fallite / giorni | Guardiano 4,7% ideale: fallite / giorni | Guardiano che non ferma oltre -6% |
|---|---|---|---|
| x1,75 | 0 (2 con guard) / 154 | 2 / 154 | 2 / 154 |
| x2,0 | 3 / 150 | 3 / 150 | 3 / 150 |
| x2,25 | 31 (26 giornaliere) / 124 | **6 / 124** | 6 / 124 |
| x2,5 | 31 / 93 | **7 / 105** | 7 / 105 |
| x3,0 | 51 / 124 | **13 / 87** | 29 / 87 |
| x3,5 | 51 / 113 | 13 / 78 | 51 / 113 |
**Lettura:** il guardiano a 4,7% trasforma le fallite per il 5% giornaliero in giorni di blocco: a x2,5 i giorni scendono a circa 105 con 7 fallite su 90 (contro 31), a x3 a 87 con 13 su 90. Resta la parte per il 10% totale (7-13 su 90) e il guardiano ideale assume che chiuda a 4,7% senza slittamento: se il prezzo salta oltre -6% prima che reagisca (gap), a x3 le fallite tornano 29 e a x3,5 51. **Limiti:** una finestra con oro in rialzo (nello stress 2014-26 le fallite sono per il 10% totale e il guardiano non le evita); 1 minuto, nessun slittamento reale; il guardiano ha una reazione al secondo non misurata; 4,7% lascia 0,3% (circa 240 EUR su 80k) di margine dal limite FTMO. Per mettere 4,7%: set `ABTG_Guardian_v118_FTMO_4_5_9_5.set`, input `InpDailyLossPct=4.7` (oggi 4,5), `InpTotalDDPct=9.5`.
