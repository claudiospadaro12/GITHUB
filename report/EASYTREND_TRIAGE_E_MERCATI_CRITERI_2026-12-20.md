# Easy Trend: triage "si puo migliorare?" e prova su 4 mercati nuovi (20/12/2026)

Regola fissa del 01/12 e 02/12: un candidato B-o-peggio passa dal triage. Dati: i 279 trade di S0 (IS+OOS+HO su EURUSD H1, tester BCM, `EASYTREND_V101_RISULTATI_2026-12-20.md`), adattatore `ea_triage_routine/adapters/easytrend_trades.py` (R = pnl / 1% del saldo all'ingresso; costi = commissioni+swap, lo spread NON e in cost_R; MAE/MFE non disponibili: la leva TP non e calcolabile).

## STEP 1 + STEP 2 (soglie di `config/soglie.json`, non cambiate)
- Baseline 279 operazioni: PF 1,15 (R-based), IS 1,13 (167 op, fino al 12/11/2016) / OOS 1,17 (112 op). Lordo 1,19, costo medio 0,020 R (23% del lordo medio +0,087 R). Test di inversione non indicato (PF invertito 0,80).
- Long: IS 0,99 / OOS 1,38; short: IS 1,28 / OOS 0,94: i lati si scambiano, nessuna asimmetria stabile.
- **Esito STEP 2: SCARTA** ("nessuna leva porta il PF OOS a >= 1,05 con almeno 100 operazioni OOS"). 6 leve testate, scelte su IS e valutate su OOS. La migliore, **"togliere le ore server 9 e 10"**: IS 131 op PF 1,34 / OOS 89 op PF 1,26: coerente, ma 89 < 100 operazioni (cancello non superato, soglia non abbassata).

## Lettura delle ore 9-10 (post hoc, informativa)
- Ore di ENTRATA in ora server BCM (GMT+1 fisso). Solo ore 9-10: 59 operazioni, PF 0,70, R medio -0,17. Per periodo: IS 2005-14 33 op PF 0,62; OOS 2015-22 19 op PF 0,44; HO 2023-26 7 op PF 5,91.
- Senza le ore 9-10: IS 1,29 (114) / OOS 1,27 (73) / HO 1,46 (33); anni positivi 15 su 22 (con tutte le ore 12 su 22).
- Contro: l'ora 10 pesa quasi tutta (IS PF 0,44, OOS 0,92 su 6 operazioni); scelta fra 45 coppie di ore; una coppia casuale di ore da' un miglioramento OOS uguale o maggiore nel **21%** dei casi (5.000 estrazioni): NON significativo. Le ore 14 (PF 0,74) e 16 (PF 3,89) sono altrettanto estreme. Nessuna spiegazione economica nota.

## Prova su dati nuovi (decisa con Claudio, 20/12: "proviamo a migliorarlo")
**Ipotesi congelata L:** "niente ingressi alle ore server 9 e 10". Nessun'altra ora, nessun altro valore.
Riga `RIGA_TESTER_EASYTREND_MERCATI.txt`: EA v1.01 S0 (default, nessuna modifica all'EA) su GBPUSD, USDJPY, EURGBP, EURCAD, H1, 1 minuto, IS 2005-2014 / OOS 2015-2022 / HO 2023-2026.11, deposito 80.000, = 12 corse. La leva si applica DOPO, sui trade (nessun cambio dell'EA); le ore sono quelle di entrata (ora server).

### Cancelli (scritti prima dei numeri)
- C0: qualita storico >= 90% per mercato (altrimenti il mercato non conta).
- C1 (confermata sul mercato): PF senza ore 9-10 >= PF con tutte le ore + 0,05 E PF delle sole ore 9-10 < 1,00 con >= 15 operazioni in quel gruppo.
- C2 (confermata in generale): C1 in >= 3 mercati su 4, E PF aggregato dei 4 mercati senza ore 9-10 >= 1,15 con >= 200 operazioni, E rango del miglioramento (PF senza 9-10 meno PF con tutte) contro 2.000 coppie casuali di ore (con >= 8 operazioni per ora) >= 90% sull'aggregato.
- Solo se C2 passa: la leva diventa un input dell'EA (v1.02, `InpSkipHours`), e l'EURUSD con la leva e un candidato B da misurare in forward; non entra nella flotta.
- Per i 4 mercati si riportano anche i cancelli del piano A3 (G1-G3, G6) del default, senza leva; un mercato che passa G1 senza leva e un fatto separato (e non lo e la leva).

### Previsioni (prima dei numeri)
- P1. La leva e confermata (C2): 10%.
- P2. Il PF aggregato dei 4 mercati nelle sole ore 9-10 e < 1,00: 45%.
- P3. Almeno 1 dei 4 mercati passa G1 (PF >= 1,20 in IS e OOS) col default: 6%.
- P4. PF aggregato del default sui 4 mercati fra 0,95 e 1,12: 70%.
- P5. Il win rate aggregato del default e fra 48% e 56%: 80%.
- P6. Operazioni per mercato in IS+OOS (18 anni): fra 150 e 330: 75%.

Contatore prove Easy Trend: 6 (EURUSD) + 4 mercati + 1 leva (+ le 6 leve del triage) = 17.
