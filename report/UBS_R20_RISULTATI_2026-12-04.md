# UBS R20 RISULTATI: 32 set oro H1/H4 su 7 anni di regimi (04/12/2026)
Zip `ANNO_ORO_GRADINI_UBSR20_20261204_1307` (4 pezzi riuniti, 91,6 MB). Parser `backtest_pipeline/ubs_r20_parse.py`; dati `UBS_NOTTE/RISULTATI_R20_2026-12-04.csv` (224 passate) e `R20_PER_SET_2026-12-04.csv`. Criteri e previsioni: `UBS_R20_CRITERI_2026-12-03.md` (non modificati).
**Validita:** 224/224 passate valide, qualita storico >= 99%, nessuna con 0 operazioni. 1 minuto (Modello 1), 0,1 lotti, deposito 100.000.

## Esito sui cancelli (set cosi come sono)
- **21 set su 32 passano tutti e 4 i cancelli** (>= 100 op; PF 7 anni >= 1,30; PF anni ostili 2013/2015/2018/2022 >= 1,10; >= 5 anni su 7 positivi). Cancello 2: 23/32, cancello 3: 23/32, cancello 4: 27/32.
- **Dopo il taglio per famiglia (max 2) i primi 6 per punteggio** (min(PF ostili, PF 2020+2025)):
| Set | TF | Op | PF 7 anni | PF ostili | PF 2020+25 | Anni +/7 | DD equity max |
|---|---|---|---|---|---|---|---|
| K035 MT5_A | H1 | 676 | 3,03 | 3,08 | 5,11 | 7 | 0,74% |
| K033 MT4A | H1 | 898 | 3,00 | 2,45 | 2,82 | 7 | 0,93% |
| K064 strategy4 | H4 | 424 | 2,09 | 2,21 | 2,29 | 7 | 0,57% |
| K030 basa 2007-2023-3 | H1 | 663 | 1,75 | 1,65 | 1,78 | 7 | 0,94% |
| K015 Till H4A05 | H4 | 629 | 1,62 | 1,52 | 1,70 | 7 | 1,48% |
| K014 Till H1E04 | H1 | 737 | 1,60 | 1,61 | 1,48 | 7 | 0,91% |
Tutti e 6 hanno netto positivo in ognuno dei 7 anni, anche 2013 e 2015 (ribasso). Famiglie dei 21 passati: basa 8, MT5_longterm 7, singoli MT5/MT4 2, Till 2, strategy 1, ScalpH1 1.
- Bocciati: K037 MT5_C (PF 0,92, DD 23%), K044, K045, K047, K049, K040, K046, K048, K053, K065, K066 (PF ostili 0,87-1,13).

## Previsioni
- P1 (al massimo 40% passa il cancello 3): **SBAGLIATA** (23/32 = 72%).
- P2 (PF 2025 > PF 2013 per >= 80%): **SBAGLIATA di poco** (78%).
- P3 (PF 2025 a 1 minuto >= 1,2x il tick 2025-26 di R1b, mediana): **SBAGLIATA** (mediana 1,01; H1 1,01, H4 1,02): su questi set il 1 minuto non gonfia nel 2025 (confronto fra periodi non identici: 2025 anno intero contro 2025-26).
- P4 (al massimo 5 set dopo il taglio): **SBAGLIATA** (restano 6 per la regola 'primi 6'; i passati distinti per famiglia sono 6).
- P5 (2013: piu della meta ha netto negativo): **SBAGLIATA** (solo 25%).
Previsioni giuste 0 su 5: i set di Wim e della community reggono il ribasso molto meglio di quanto ci aspettassimo.

## Letture e limiti (importanti)
1. **NON e un fuori campione.** Dal Library pack (04/12) l'IS dichiarato per K035 (MT5_A), K033 (MT4A), K064 (strategy4), ScalpH1 e **2012-2023**; per i basa e **2007-2023**; per i Till non e dichiarato: 2013, 2015, 2018, 2020, 2021, 2022 sono DENTRO il periodo di ottimizzazione di Wim. Gli 'anni ostili' sono ostili per il mercato, non nuovi per il set. **L'unico anno fuori campione e il 2025** (PF 1,3-6,3, ma finestra di rialzo, e gia visto a tick in R1b). Il risultato mostra che i set sono stati ottimizzati per reggere tutti i regimi dentro il 2012-2023, non che reggano un regime futuro.
2. PF alti (3,0 su K035/K033) con DD 0,7-0,9% a 0,1 lotti: 1 minuto, nessuno slippage. Gli stop sono virtuali/senza hard SL nei set UBS (da impostare).
3. Una sola famiglia di mercato (oro, breakout H1/H4): correlazione con GoldenZoe/GoldJack non misurata su questi set (R3: bundle community 0,12-0,21 con i nostri).
4. Weekend/Friday-safe non verificati (FTMO Standard): da controllare dai report (durata posizioni).
5. Set di terzi: nessun magic/commento propri; varianti nostre (+-20%) e hard SL solo come passo successivo (R21).

## Prossimo (decide Claudio)
R21 = varianti nostre +-20% dei 6 finalisti (set unici, magic/commento propri), a 1 minuto 2004-2011 (periodo mai in IS: la vera prova fuori campione, 'prima dell'IS di Wim') e tick 2025-26; poi durata/weekend, correlazioni, challenge 80k. Alternativa: R22 (forex/argento/US30). Contatore campagna: R20 +224 passate.
