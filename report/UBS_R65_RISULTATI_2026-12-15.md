# UBS R65, RISULTATI: 13 set Tesla su TSLAD_T (Dukascopy 2017-2026), 1 minuto (15/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR65_20261215_1629` (39/39 passate valide), parser `backtest_pipeline/ubs_r65_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R65_2026-12-15.csv`, `CANCELLI_R65_2026-12-15.csv`, `R65_MENSILI_2026-12-15.csv`, `R65_COSTI_X2_2026-12-15.csv`. Criteri e previsioni: `UBS_R65_CRITERI_2026-12-15.md`. Simbolo `TSLAD_T`: 961.885 barre M1 Dukascopy 2017-2026, split aggiustati, spread fisso 13 punti, motore UBS 9.5, deposito 100.000, lotto reale sempre **99 azioni** (StartLots 10 diventa il tetto MaxLots 99 per `LotPerBalance_step` 30: lotto fisso, PF non influenzato).

## Cancelli (G0 >= 40 operazioni in A e B, G1 PF A >= 1,20, G2 PF B >= 1,20, G3 >= 5 anni positivi su 6)

| Set | PF PRE | PF A 2021-23 | PF B 2024-26 | Operazioni A/B | vs dichiarato | Anni + | Costi x2 A/B | Esito |
|---|---|---|---|---|---|---|---|---|
| BK_TSLA_A_1H | 1,09 | 1,24 | 1,25 | 432/512 | 1,19x | 6/6 | 1,13/1,16 | passa |
| BK_TSLA_B_1H | 0,75 | 1,25 | 1,38 | 318/380 | 0,96x | 6/6 | 1,16/1,30 | passa |
| BK_TSLA_C_1H | 1,20 | 1,29 | 1,27 | 285/400 | 1,05x | 6/6 | 1,19/1,19 | passa |
| BK_TSLA_D_1H | 0,53 | 1,30 | 1,49 | 133/206 | 1,26x | 6/6 | 1,17/1,37 | passa |
| TSV01 | 1,01 | 1,65 | 1,09 | 357/492 | 0,96x | 4/6 | 1,55/1,04 | NO (G2, G3: 2025 e 2026 negativi) |
| TSV02 | 1,38 | 1,44 | 1,21 | 915/954 | 0,97x | 6/6 | 1,33/1,14 | passa (B al limite) |
| TSV07 | 1,13 | 1,58 | 1,40 | 206/250 | n/d | 6/6 | 1,45/1,30 | passa |
| TSV08 | 0,68 | 1,23 | 1,39 | 133/182 | 1,63x | 4/6 | 1,12/1,29 | NO (G3: 2022 e 2025 negativi) |
| TSV09 | 0,85 | 1,54 | 1,36 | 209/262 | 1,45x | 6/6 | 1,41/1,27 | passa |
| TSV12 | 1,39 | 1,46 | 1,26 | 1081/1183 | 0,90x | 6/6 | 1,37/1,19 | passa |
| SR_H4 | 2,44 | 2,40 | 2,43 | 186/175 | n/d | 6/6 | 2,18/2,23 | passa |
| SR_D1 | 1,89 | 3,14 | 1,54 | 51/61 | n/d | 6/6 | 2,86/1,44 | passa (51-61 operazioni) |
| VOL_M15 | 1,96 | 1,38 | 1,73 | 115/153 | n/d | 4/6 | 1,28/1,63 | NO (G3: 2022 e 2025 a pareggio) |

**10 su 13 passano a 1 minuto.** Falliscono TSV01, TSV08 e VOL_M15, tutti per il G3 (anni positivi); TSV01 anche per il PF di B.

## Cosa conferma e cosa no
- **Replica credibile:** le operazioni sono 0,9-1,6 volte il dichiarato di Zairex (9 set su 9 entro 0,5-2x). La distanza dello stop e il take profit sono **costanti in percentuale del prezzo** (BKD stop 0,86% nel 2021 e 0,85% nel 2026, TSV12 1,21% e 1,18%, VOL_M15 1,03% e 1,02%): i set UBS scalano col prezzo, quindi i set Vantage funzionano sul nuovo simbolo senza ritocchi. Stop tra 0,85% e 2,6%, take profit 2,3-12%.
- **Non e solo il rialzo di Tesla:** il titolo e quasi piatto fra 01/2021 e 12/2026 (circa +50% in 6 anni) con un -65% nel 2022. Quasi tutti i set guadagnano nel 2022 (per esempio TSV12 +37.161, TSV02 +25.087) e i **lati long e short sono entrambi positivi** nella maggior parte delle finestre (short PF 1,0-1,5; BKD short 1,12 e 1,27).
- **Costi:** con lo spread raddoppiato (altri 11,8 EUR a operazione) tutte le 20 celle A/B dei 10 set che passano restano >= 1,13; su 26 celle totali solo TSV01 B scende a 1,04. Lo swap nel tester e quello del template BCM (netto del 5-13% del profitto), non quello FTMO (-8% annuo per lato sul Tesla).
- **Una famiglia, non dieci strategie:** i 4 BK_TSLA e i 4 TSV che passano sono tutti volatility breakout H1 sullo stesso titolo; correlazione mensile fra loro 0,3-0,9 (TSV07/TSV09 0,89, TSV08/TSV09 0,80), media 0,36. **SR_H4 e SR_D1 (S/R) sono quasi scorrelati dal resto (0,0-0,3)** e fra loro 0,34.

## Previsioni (6/9 giuste)
P1 giusta (tutte le 39 passate valide, minimo 19 operazioni); P2 giusta (9/9 set entro 0,5-2x il dichiarato); P3 giusta (50%: 10 set passano); **P4 sbagliata** (15%: almeno 3 passano, ne passano 10); P5 giusta (7 set su 13 con PF B < PF A); **P6 sbagliata** (solo 4 set su 13 hanno PF PRE < 1,0, non 8); P7 giusta (stop in % costante); P8 giusta (BKD 1,30/1,49, non >= 1,5 in entrambe); **P9 sbagliata** (TSV08 ha PF 1,23 e 1,39, sopra 1,15; il dichiarato 0,97 non si ripete).

## Limiti (da non perdere di vista)
1. **1 minuto, non tick.** Sugli altri mercati il 1 minuto ha gonfiato i set veloci: Nasdaq PF tick circa 0,76-0,80 del 1 minuto (NasLory, US100_4), oro H1/H4 fino a 1,8-2,7x, Dow 0,93. Qui non e misurato. Se Tesla scende del 20-25% come il Nasdaq, BKA/BKB/BKC/BKD e V02B (PF 1,2-1,3) vanno sotto 1,0-1,05; SR_H4 (2,4), TSV07/09 (1,4-1,6) resterebbero sopra 1,15. Misurabile solo con i tick Dukascopy (scaricabili, circa mezzo gigabyte per un anno, serve un importer di tick che non abbiamo).
2. **Posizioni notturne.** 7-44% delle operazioni attraversa la notte (A e B) (TSV12 B 44%, TSV01 B 39%, SR_H4 20%) e 3-9% il weekend: **sul funded Standard FTMO non valgono** (pausa di Tesla 17,5 ore, regola > 2 ore); in Challenge/Verification si. Una versione con chiusura giornaliera (KillOpen e finestra oraria) e un'altra strategia: da provare (R66) prima di usarli.
3. **Set di terzi, in campione probabile** (Vantage 2020-26 dichiarato; A e B coincidono col periodo dichiarato), dati di un altro broker (Dukascopy), spread fisso 13 punti, nessuna commissione (FTMO 0,002%), solo sessione regolare.
4. **Prezzi 2017-2020** (12-232 USD): finestra PRE solo informativa e povera (19-178 operazioni); non si giudica.
5. **Lotto fisso 99 azioni** (nozionale 20-45.000 USD): DD per set 1-16% su 100.000; la taglia vera si decide dopo, con i set PROP/MEDIO/ALTO, e FTMO ha lotto minimo 1.
6. `SR_D1` ha solo 51-61 operazioni per finestra (sopra il cancello di 40, ma poco). Contatore campagna +39 passate.

## Prossimi passi possibili (decide Claudio)
- **R66 versione intraday** dei 10 set (chiusura giornaliera alle 20:50 BCM = 14:50-15:50 NY, `UseTradingTimeZones` con `KillOpen`), per capire se reggono senza posizioni notturne (requisito FTMO Standard).
- Correlazione dei set con la flotta (oro, Dow, Nasdaq, USDJPY): bassa per costruzione (azione singola), da misurare.
- Tick Dukascopy per il 2026 (importer da scrivere) per quantificare il gonfiamento del 1 minuto.
- Se uno o piu set reggono: set PROP/MEDIO/ALTO con hard SL (per questa famiglia ridondante) e venerdi, nome scelto da Claudio PRIMA dell'uso, versione FTMO su `TSLA` (min 1 lotto, tick size 0, contratto 1, sessione 16:35-23:00 server).
