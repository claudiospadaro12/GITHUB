# UBS R68, risultato: MEDIO e ALTO dei 3 EA Tesla con TSLAD_T a volume massimo 10.000 (15/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR68_20261215_2203`, parser `backtest_pipeline/ubs_r68_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R68_2026-12-15.csv` e `CANCELLI_R68_2026-12-15.csv`. Criteri e previsioni scritti prima: `UBS_R68_CRITERI_2026-12-15.md`. 1 minuto, deposito 80.000, set di R67 non modificati, versione per stagione come R66/R67.

**Prima:** la riga SYMBOL_VOLMAX ha portato il volume massimo di `TSLAD_T` da 100 a 10.000 (esito `VOLMAX_TSLA_20261215_214532.txt`, 0 problemi). **Verifica P/L:** il tester usa il tick value (1 lotto = 1 azione, verificato sul primo trade: 68 azioni, -2,00 USD per azione = -110,88 EUR), il "contratto 10" del simbolo non conta per il profitto.

**Esito: 27/27 passate valide (qualita 97%), 0 posizioni aperte a fine passata. I 3 EA passano TUTTI i cancelli G0-G8 e le 11 previsioni sono giuste.**

| EA | Profilo | Azioni | Volume = set | PF A / B | DD su 80k (x obiettivo) | Peggior giorno chiuso | Netto A + B |
|---|---|---|---|---|---|---|---|
| KiraTsla | MEDIO | 136 | 100% | 1,25 / 1,46 | 5,99% (1,00x) | 1,11% | 20.524 |
| KiraTsla | ALTO | 227 | 100% | 1,25 / 1,46 | 10,01% (1,00x) | 1,85% | 34.257 |
| ArtuTsla | MEDIO | 107 | 100% | 1,45 / 1,28 | 5,98% (1,00x) | 1,30% | 21.427 |
| ArtuTsla | ALTO | 179 | 100% | 1,45 / 1,28 | 10,00% (1,00x) | 2,18% | 35.844 |
| JackTsla | MEDIO | 154 | 100% | 1,88 / 1,55 | 5,98% (1,00x) | 1,59% | 24.110 |
| JackTsla | ALTO | 257 | 100% | 1,88 / 1,55 | 9,98% (1,00x) | 2,65% | 40.236 |

PROP (confronto con R67): DD 3,00 / 3,02 / 2,99%. Il rapporto DD ALTO/PROP e uguale al rapporto di azioni (3,34 / 3,31 / 3,34), il netto ALTO/PROP rapportato alle azioni vale 1,00: **tutto lineare nelle azioni** (lotto fisso, nessuna scala col prezzo).

**Cancelli:** G0 27/27 e qualita >= 95%: si. G1 controlli PROP (A, S) = R67 al centesimo (KIR 133 op +2.285,81; ART 206 op +5.234,88; JAC 120 op +6.908,22): si. G2 volume = MaxLots >= 95%: 100% in tutti. G3 DD 0,8-1,2x e ordine PROP < MEDIO < ALTO: si. G4 linearita: si. G5 giorno peggiore (MEDIO <= 3%, ALTO <= 5%): si (massimo 2,65%). G6 stesso giorno >= 99% (99,6-100%) e 0 posizioni a fine passata: si. G7 PF = PROP entro +-0,03 e MEDIO >= 1,20 in A e B: si. G8 operazioni = R67 (nessun ordine rifiutato per margine): si.

**Previsioni (11/11 giuste):** P1 si, P2 si, P3 si, P4 si, P5 si, P6 si, P7 si, P8 si, P9 si (55%), P10 no (15%: nessun ALTO supera il 3%), P11 si.

**Margine:** nessun ordine rifiutato nel tester neanche con ALTO (fino a 257 azioni, nozionale massimo 127k su 80k): nel tester il margine non e stato un limite. Su FTMO (TSLA margine 30%) il margine di una posizione ALTO e circa 33-48% di 80.000: da verificare sul conto, non provabile qui. Nozionale/margine 30% in dettaglio nell'output del parser (KiraTsla ALTO 108k / 32k, ArtuTsla ALTO 88k / 27k, JackTsla ALTO 127k / 38k).

**Altre misure:** correlazione mensile MEDIO Kira-Artu 0,52, Kira-Jack -0,02, Artu-Jack 0,17 (come R67); anni positivi Kira 5/6, Artu e Jack 6/6; posizioni a cavallo del weekend: Kira 0, Jack 0, Artu 1 operazione (contata in MEDIO e ALTO, stesso segnale che in R67 era il caso del Black Friday: FestiviGuard, magic 995xxx non ancora nei suoi default).

**Limiti (invariati):** 1 minuto non tick (il Nasdaq perde 20-25% a tick); set di terzi probabilmente in campione (IS di Wim 2020-23 per BK_TSLA/TSV07, SR_H4 non nota); un solo titolo e un solo feed Dukascopy, spread fisso 13 punti; storico del titolo con split divisi a mano; sessione FTMO 16:35-23:00 server e margine 30% non provati nel tester; DD a 1 minuto = minimo (il flottante intraminuto non si vede); 7-44% di operazioni notturne senza chiusura giornaliera erano nei set R65, nei set R66/R67/R68 la chiusura e a 20:50/21:50 BCM. Nessun consiglio su taglie.

**Prossimi (decide Claudio):** (1) FestiviGuard con 995011-995033 in `InpMagicOro`; (2) correlazione con le gambe oro (servono gli zip R25/R27/R37 da `Desktop\ABTG_RISULTATI\`); (3) tick Dukascopy 2026 per misurare il gonfiamento del 1 minuto; (4) versione FTMO dei set (`TSLA_SET_NOSTRI/FTMO/`, chiusura 22:50 server) e lettura del tab Barre/prezzo di TSLA sul terminale FTMO; (5) "si puo migliorare?" su BK_TSLA A/B, quasi passati in R66.
