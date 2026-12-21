# Allineamento dei test per regime: primi risultati (21/12/2026)

Criteri e previsioni: `ALLINEA_TEST_CRITERI_2026-12-21.md` (scritti prima). Dati: 16 parti `ALLINEA_REPORT_20261221_1016_P1..P15` + ELENCO = 661 report tester, 1.836 righe (EA x anno). Parser `backtest_pipeline/allinea_parse.py` (PF come il tester), tabella `allinea_tabella.py`.

## Regimi dell'oro (rendimento annuo dai nostri M1 FTMO, regola meccanica)
Rialzo (>= +10%): 2004-07, 09-11, 17, 19, 20, 23, 24, 25. Ribasso (<= -10%): **2013 (-27,9), 2015 (-10,6)** (2026 -14% parziale, non usato). Laterale: 2008, 2012, **2014 (-4,4), 2016, 2018 (-2,3), 2021 (-3,6), 2022 (-0,3)**. La classificazione meccanica vince sulle etichette informali: il 2021 e laterale (non "calo"), il 2014 e laterale.

## Esito sui set oro
- I set oro con le finestre 2013-15 e 2020-26 (6 Golden, 6 del round 37, LoryXau/EmilyXau, GinoLeo, DtpMain) **coprono gia' i tre regimi**: ribasso 2013+2015 (n 91-317), laterale 2014+2021+2022 (n 141-475), rialzo 2020+2023-25. Nuove passate necessarie per l'oro UBS: **0**.
- Ostili (ribasso e laterale) con PF >= 1,10 e n >= 30: **17 set su 18** (unico no: GoldReap05, ribasso PF 1,03). Anni positivi >= 5/7 non ancora calcolati.
- Rialzo con PF maggiore di entrambi i regimi ostili: solo 10 su 18; maggiore di almeno uno 16 su 18: **molti set rendono PIU in ribasso che in rialzo** (es. ArtuGolden 2,30 contro 2,29, ClauOro 2,01 contro 1,29): il "regime" dell'oro non spiega da solo il PF.
- PF per anno: `ALLINEA_TABELLA_PF_PER_ANNO_2026-12-21.csv`; per regime: `ALLINEA_TABELLA_PF_PER_REGIME_ORO_2026-12-21.csv`. I K0xx (R20, v1 senza venerdi) sono la stessa strategia dei Golden con lotti v1: usati solo come controllo.

## Buchi reali
- **EA nostri da zero sull'oro (GoldenZoe, GoldichiClau, GoldenArtu):** nei report del tester il PF e' falsato dallo swap BCM di oggi su prezzi vecchi (Ichimoku 2004-14 grezzo 0,89 contro 1,42 ripesato; Zoe IS 0,55) e in ribasso hanno pochi trade (Zoe 2013: 11 op, 2015: 16; Artu solo 2024-26, 18-54 op). **Non giudicabili** con questi report: serve il PF ripesato per anno (simulatore Python sui M1 FTMO o passate con swap neutro).
- **Non oro (USDJPY, Nasdaq, Dow, Tesla, Nikkei):** mancano i rendimenti annui dei loro simboli per assegnare i regimi. YenZoe (USDJPY, 2013-26), NasLory (Nasdaq importato 2013-22 + nativo 2024-25), Tesla (2021-26) hanno finestre larghe; DowCla e ScalpTommy solo 2020-26; ZoeNikkey solo 2024-26 (non coperta). Da qui una riga di sola lettura per i rendimenti annui D1.

## Previsioni (criteri) valutabili ora
P1 (PF rialzo > ostili per >= 85% degli EA, 90%): letta come "maggiore di entrambi" 10/18 = SBAGLIATA; letta come "almeno uno" 16/18 = 89% (sotto soglia). P2 (>= 50% dei set oro con ostili >= 1,10, 60%): GIUSTA (17/18). P3 (GoldichiClau ostili < 1,10, 65%): GIUSTA ma non giudicabile (2015 PF 0,47-0,50 su 61-65 op, swap grezzo). P4 (Zoe ostili >= 1,10, 55%): NON GIUDICABILE (n < 30). P6 (nessun EA coperto senza nuovi test, 70%): SBAGLIATA per i set UBS oro (tutti coperti). P7/P8/P9: da valutare dopo i rendimenti non-oro; stima nuove passate ora 10-25, non 40-100.

## Aggiornamento: rendimenti annui dei mercati non oro (riga `RENDIMENTI_ANNUI`, stesso giorno)
Dati: `ALLINEA_RENDIMENTI_ANNUI_MERCATI_2026-12-21.csv` (BCM + simboli personalizzati); gli anni dell'oro BCM coincidono con quelli FTMO (stessa classificazione, 2014 -3,0% e 2021 -4,2% laterali). Script `backtest_pipeline/allinea_regimi.py` (PF per regime del mercato testato, solo anni di test completi; Tesla con la versione S/I giusta per stagione USA). Tabelle: `ALLINEA_REGIMI_NON_ORO_PER_REGIME/PER_ANNO_2026-12-21.csv`.

Regimi: USDJPY ribasso solo 2008 (-18,7) e 2010 (-12,7) (nessuno nel 2013-26); Nasdaq ribasso solo 2022 (-33,0); S&P 2022 (-19,5); Dow 2022 -9,0 (laterale, a meno di 1 punto dal ribasso); Tesla ribasso 2022 (-67,8), laterale 2018 (+7,0); Nikkei EXT 2022 -10,75 (a meno di 1 punto), 2021 +4,8 laterale.

| EA (mercato) | rialzo PF (n) | ribasso PF (n) | laterale PF (n) | Esito |
|---|---|---|---|---|
| YenZoe (USDJPY, 2013-26) | 2,29 (96) | **non coperta** | 1,73 (147) | NON GIUDICABILE: nessun anno di ribasso nelle finestre testate |
| NasLory (Nasdaq 2013-22 + 2025) | 1,24 (497) | 1,64 (91, solo 2022) | **1,00 (194)** | laterale sotto 1,10 (2015 0,83, 2018 1,27); 2013-15 con set in punti non scalato al prezzo: lettura prudente |
| DowCla (Dow 2020-25) | 3,48 (173) | **non coperta** | 1,82 (72) | ribasso non esiste nei dati (2022 -9,0 e laterale) |
| ScalpTommy (Dow 2020-25) | 1,20 (639) | **non coperta** | 1,68 (303) | idem |
| KiraTsla | 1,40 (227) | **0,82 (39)** | **non coperta** | ribasso sotto 1,10: non regge il 2022 |
| ArtuTsla | 1,49 (316) | 1,23 (67) | **non coperta** | ribasso ok, laterale mancante |
| JackTsla | 1,73 (158) | 1,49 (48) | **non coperta** | idem |
| ZoeNikkey (225JPY 2025) | 0,83 (91) | **non coperta** | **non coperta** | rialzo 2025 sotto 1,10; ostili assenti |
| Reaper v1 / MaxBotOro v2 / Phantom v2 (oro, 1 anno per regime) | 2,14 / 2,10 / 2,25 | 1,59 / 2,59 / 1,53 | 1,39 / 1,15 / 1,32 | coperti, ma 1 solo anno ostile (2013 e 2018) |

## Test mancanti: elenco (stima 11 passate da 1 anno, circa 30-45 minuti di PC)
1. YenZoe MEDIO_F su USDJPY 2008 e 2010 (ribasso): 2 passate. 2. KiraTsla/ArtuTsla/JackTsla MEDIO su TSLAD_T 2018 (laterale), versioni S e I: 6 passate. 3. NasLory su NASUSD_F_T 2016 (laterale, +5,8%): 1 passata. 4. ZoeNikkey su 225JPY_EXT 2021 (laterale) e 2022 (ribasso, a 0,75 dal limite): 2 passate, qualita 3% e spread 0 (solo confronto relativo). 5. GoldenZoe, GoldichiClau, GoldenArtu: PF per anno ripesati con lo swap, in cloud (nessuna passata sul PC). 6. DowCla e ScalpTommy in ribasso, DD: **non coprili**: nessuno storico Dow ribassista disponibile (Dow importato dal 2020, 2022 e a -9,0%).
Previsioni: P5 (DowCla 2022 PF >= 1,0, 55%): GIUSTA (PF 1,69 su 49 operazioni). P7 (> 25% delle celle non coperte, 70%): SBAGLIATA (circa 9-20% a seconda che si contino gli EA nostri da zero). P8 (<= 150 nuove passate, 60%): GIUSTA (11).
