# Challenge FTMO in perdita: recupero con gli EA nostri, risultati (03/12/2026)
Criteri e previsioni scritti prima: `CHALLENGE_RECUPERO_CRITERI_2026-12-03.md`. Script `backtest_runner/simulatore/challenge_recupero.py` (`START_BAL` = saldo di partenza), dati `CHALLENGE_RECUPERO_DATI_2026-12-03.csv`. 48 combinazioni x 144 partenze (118 mensili 2014-24 + 26 settimanali 2025), solo Fase 1 (obiettivo 88.000 su conto da 80.000, giornaliero 4.000, floor 72.000). **Lo stato reale del conto di Claudio NON e noto** (il conto `C:\FTMO` 1515150476 con equity 77.055,18 e il Free Trial scaduto, non la sua challenge): tre scenari.
**Regola scritta prima (fallisce <= 20%, poi passa% massimo):**
| Scenario (equity di partenza) | Combinazione (rischio % per operazione Zoe / Artu / GBPUSD_H / Ichimoku) | Passa | Fallisce | Non finite | Mediana (giorni) |
|---|---|---|---|---|---|
| A: 77.600 (-3%) | 0,5 / 0,9 / 0,5 / 0,15 | 91,7% | 1,4% | 6,9% | 531 |
| A | 0,5 / 0,9 / 0,9 / 0,15 | 91,0% | 3,5% | 5,6% | 454 |
| A | 1,3 / 0,5 / 0,5 / spento | 91,0% | 9,0% | 0% | 460 |
| A (piu veloce) | 1,3 / 0,9 / 0,9 / 0,5 | 70,1% | 29,9% | 0% | 213 |
| B: 76.000 (-5%) | 1,3 / 0,9 / 0,5 / spento | 86,1% | 13,9% | 0% | 478 |
| B | 1,3 / 0,9 / 0,9 / spento | 82,6% | 17,4% | 0% | 401 |
| B (piu veloce) | 1,3 / 0,9 / 0,9 / 0,5 | 58,3% | 41,7% | 0% | 226 |
| C: 73.600 (-8%) | 0,5 / 0,5 / 0,5 / spento | 41,7% | 18,8% | 39,6% | 1.700 |
| C (piu veloce) | 1,3 / 0,5 / 0,9 / 0,5 | 31,2% | 68,8% | 0% | 207 |
**Lettura onesta:** (1) piu il conto e sotto, meno spazio resta: con -3% esistono 31 combinazioni su 48 con fallite <= 20%; con -5% 20; con -8% UNA sola (e passa il 42%, con il 40% delle partenze non finite entro i dati). (2) **Le combinazioni sicure sono lente (circa 14-17 mesi a mediana); quelle veloci (7 mesi) falliscono il 30-45% gia a -3/-5%.** Non esiste una combinazione di questi EA che recuperi in fretta senza rischiare la challenge. (3) A -5% e peggio, Ichimoku aggiunge rischio invece di ridurlo (le migliori sicure lo hanno spento). (4) 3 EA su 4 sono oro: la protezione dal giorno-disastro e il floor statico (72.000), non la diversificazione.
**Previsioni:** P1 (A: la migliore sicura passa >= 70%) giusta (91,7%); P2 (C: nessuna con fallite <= 20% e passa >= 50%) giusta (migliore 41,7%); P3 (Ichimoku 0,15 + Zoe 0,5 + Artu 0,9 + GBPUSD_H 0,9 fra le prime 5 per sicurezza) giusta solo in A (2a); P4 (Zoe 1,3 + Ichimoku 0,5 fallisce > 30% in B) giusta (41,7-46,5%). 4/4 (P3 solo in A).
**Cosa serve da Claudio prima di scegliere:** saldo ed equity ADESSO, taglia e fase della challenge, posizioni manuali ancora aperte (flottante), data di inizio e giorni di trading gia fatti, se e Standard. **Da fare prima di accendere gli EA su FTMO (ora server FTMO = BCM + 1 h in inverno):** convertire gli orari dei set (chiusura del venerdi di Ichimoku 20:30 -> 21:30 e stop ingressi 19:30 -> 20:30; stesso per GoldenArtu; GoldenZoe: ora della candela H4 e allineamento H4 di FTMO; filtro orario di GBPUSD_H), simboli FTMO (XAUUSD, GBPUSD), Guardian/Shield attivo (Zoe e Artu non includono la pausa morbida), EA mai provati sul feed FTMO nel tester (conto trial scaduto). Nessun consiglio su taglie: decide Claudio.

## Aggiunta (03/12, domanda di Claudio: 'ieri mi avevi dato combinazioni piu rapide, 150 giorni')
I ~150 giorni di ieri (`CHALLENGE_5EA_TAGLIE_RISULTATI_2026-12-02.md`) venivano da condizioni diverse da quelle di oggi: (1) **5 EA, con il Dow g e GoldJack di Wim** (oggi avevo simulato solo i 4 EA nostri); (2) **solo le 26 partenze gen-giu 2025**, finestra con l'oro in forte rialzo; (3) **partenza da 80.000** e tutte e due le fasi; (4) taglie x1,5-x2 del mix base (Zoe 1,3 / Artu 0,9 / GBPUSD_H 0,9 / Dow 1,55 lotti / GoldJack 1,3 lotti). Rifatto da conto in perdita (`challenge_recupero_5ea.py`, dati `CHALLENGE_RECUPERO_5EA_DATI_2026-12-03.csv`, solo Fase 1 fino a 88.000, floor 72.000):
| Equity di partenza | Taglia del mix | Partenze gen-giu 2025 (26): passa / fallisce / mediana | Tutte le 90 partenze settimanali dal 26/09/2024: passa / fallisce / non finite / mediana |
|---|---|---|---|
| 77.600 (-3%) | x1,0 | 100% / 0% / 194 g | 66% / 0% / 34% / 141 g |
| 77.600 | x1,5 | 100% / 0% / **147 g** (giorno peggiore 2,88%) | 76% / 2% / 22% / 96 g |
| 77.600 | x2,0 | 100% / 0% / **117 g** (giorno peggiore 3,83%) | 77% / 8% / 16% / 78 g |
| 76.000 (-5%) | x1,5 | 100% / 0% / **154 g** | 71% / 8% / 21% / 113 g |
| 76.000 | x2,0 | 96% / 4% / 127 g | 72% / 13% / 14% / 85 g |
| 73.600 (-8%) | x1,0 | 96% / 4% / 239 g | 57% / 18% / 26% / 231 g |
| 73.600 | x1,5 | 77% / 23% / 183 g | 53% / 30% / 17% / 126 g |
**Lettura:** i ~150 giorni ESISTONO, ma solo (a) con la gamba Wim (Dow g + GoldJack), (b) nella finestra 2025 con oro in rialzo, (c) a taglie x1,5-x2; sull'insieme piu ampio di partenze (che includono quelle che non finiscono) le fallite salgono al 2-13% e, sulla storia lunga dell'oro 2014-26 (stress del 02/12), x1,75 fallisce il 22% e con oro in calo la mediana passa a 400-585 giorni. **Dow g: NON pronto per FTMO** (set di Wim, 'Invalid stops', simbolo `US30.cash` mai provato, hard SL a 0); GoldJack e un set Wim sul motore UBS (.ex5 da installare sul terminale FTMO). Nessun consiglio su taglie: decide Claudio.
