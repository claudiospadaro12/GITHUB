# UBS R45 - RISULTATI (10/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR45_20261210_2345`, parser `backtest_pipeline/ubs_r45_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R45_2026-12-10.csv`. Criteri e previsioni scritti prima: `UBS_R45_CRITERI_2026-12-10.md`. **26/26 passate valide.** Set v2 di TommyPhantom (oro H1, `MaxAllowedDD` 9/16/23) e MaxBotOro (oro D1, `MaxRiskPerStrategy` 0,8/1,5/2,5), deposito 80.000, 1 minuto 2013/2018/2020/2025 + MEDIO a tick 2025-01..2026-11.

## DD su 80.000 (equity, % per anno) e obiettivo 3/6/10%
| Set | 2013 | 2018 | 2020 | 2025 | peggiore / obiettivo |
|---|---|---|---|---|---|
| Phantom PROP | 3,37 | 2,35 | 1,90 | 2,40 | 1,12x |
| Phantom MEDIO | 7,11 | 4,35 | 3,57 | 5,13 | 1,18x |
| Phantom ALTO | 12,05 | 6,57 | 5,43 | 8,23 | 1,21x |
| MaxBotOro PROP | 3,09 | 3,12 | 1,69 | 1,30 | 1,04x |
| MaxBotOro MEDIO | 5,07 | 6,01 | 4,15 | 2,65 | 1,00x |
| MaxBotOro ALTO | 9,07 | 10,52 | 6,01 | 4,26 | 1,05x |

PF per anno (1 minuto): Phantom 1,31-3,09 (PF 1,32 nel 2018, 3,0 nel 2025); MaxBotOro 1,15-3,01 (2018 sempre 1,15-1,19). Tick 2025-26 MEDIO: Phantom PF 2,06 (1.236 op, DD 7,63%), MaxBotOro PF 1,39 (495 op, DD 8,85%).

## Cancelli
1. **DD peggiore anno 0,8-1,3x l'obiettivo e ordine PROP<MEDIO<ALTO: PASSA 6/6** (1,00-1,21x). La scala dei lotti ha funzionato (in R38 Phantom e MaxBotOro erano a 0,14-0,64x).
2. **Linearita (DD v2/DD v1 entro +-25% del fattore): 5/6; NON passa MaxBotOro MEDIO** (rapporto 2020 = 3,37 contro 1,88-3,13 ammessi; in questo anno anche il PF cambia 2,50 -> 2,14: il lotto del set scala col saldo e col prezzo, quindi cambiano le operazioni).
3. Lotto reale: resta variabile col prezzo (Phantom mediano 0,04-0,27 lotti, MaxBotOro 0,06-0,47 nei MEDIO/ALTO); nessun cancello.
4. **Venerdi: PASSA** per le operazioni non festive. Residui: Phantom 29/11/2013 15:19 -> 01/12 (Black Friday, 1,83 lotti), MaxBotOro 21/11 -> 27/11/2018 (settimana del Ringraziamento, 0,22 lotti): casi di Black Friday, quelli che FestiviGuard copre con la regola del venerdi dopo Thanksgiving.
5. Peggior giorno chiuso ALTO < 4% (informativo): **Phantom ALTO -6,22% (2013), MaxBotOro ALTO -4,33% (2013)**: oltre il 4%; Phantom ALTO sarebbe sopra il 5% giornaliero FTMO. MEDIO: -3,14% / -2,92% al massimo.
6. **Tick MEDIO: PF >= 1,15 con operazioni sufficienti (Phantom 2,06/1.236, MaxBotOro 1,39/495) ma rapporto col 1 minuto 2025 = 0,68 per entrambi (soglia 0,75): NON PASSA alla lettera.** Nota: il tick copre 23 mesi (2025-01..2026-11) e il riferimento a 1 minuto solo il 2025 (12 mesi): le finestre non coincidono, il cancello resta fallito come scritto.

## Previsioni (5 giuste su 9)
P1 Phantom DD 0,8-1,3x per tutti: **giusta** (55%). P2 MaxBotOro: **giusta** (60%). P3 linearita per tutti: **non avvenuta, giusta** (45%). P4 ALTO peggior giorno < 4%: **sbagliata per entrambi** (75% e 85%). P5 PF per anno entro +-0,15 da R38: **sbagliata** (Phantom si, 24 celle entro 0,14; MaxBotOro 3 celle fuori: 2013 ALTO +0,42, 2020 MEDIO -0,36, 2020 ALTO -0,34) (70%). P6 PF 2018 MaxBotOro < 1,3: **giusta** (80%, 1,15-1,19). P7 tick: Phantom PF si ma rapporto no = **sbagliata** (70%); MaxBotOro PF >= 1,15 con >= 15 op = **giusta** (60%).

## Lettura
- Il lavoro dei lotti v2 e riuscito dove contava: **DD nel peggior anno fra 1,00x e 1,21x l'obiettivo per tutti e 6 i set** (prima 0,14-0,64x). Restano fuori due cancelli: linearita di MaxBotOro MEDIO e rapporto tick/1 minuto.
- **Phantom ALTO e MaxBotOro ALTO** hanno il giorno peggiore sopra il 4% (6,2% e 4,3%): per FTMO solo PROP/MEDIO; ALTO resterebbe dipendente dal Guardian.
- Il 2018 e l'anno debole di MaxBotOro (PF 1,15-1,19) e il 2025 forte per Phantom (PF 3,0): set di Wim, in campione, stesso mercato oro (correlazioni 0,2-0,5 con gli altri oro: nessuna misura nuova qui).
- **Per le regole scritte: due cancelli non passati = v3 oppure uso con questi limiti dichiarati; nessuna soglia modificata.** Decide Claudio. Nomi e magic invariati (TommyPhantom 990011-13, MaxBotOro 988011-13), set `forward_demo/PHANTOM_SET_NOSTRI_V2/` e `GOLDBOT_SET_NOSTRI_V2/`. Nessun consiglio su taglie.
