# Indice di autorialita degli EA nostri (08/12/2026)

**A cosa serve:** raccogliere in un posto solo le prove che gli EA della flotta sono NOSTRI (sorgente, data di creazione, criteri scritti prima, test), da mostrare se una prop chiede di spiegare la strategia. **Non e un parere legale e non garantisce nulla:** FTMO guarda copy trading, strategia unica per conto e tetto di capitale degli EA di terzi. Le date sono quelle del repository git (commit); il repository e `claudiospadaro12/github`, ramo `claude/verifica-siti-caccia-strategie-v5pzqv`.

## Come e stato scritto il codice (da dichiarare onestamente)
- Le idee, le regole, le decisioni e i nomi sono di Claudio; il codice MQL5, i simulatori Python e i test sono scritti con l'assistente Claude (Anthropic) su richiesta di Claudio: nello storico git l'autore dei commit risulta "Claude". Non va presentato come codice scritto a mano da Claudio.
- Gli EA NON usano codice, set o logica di Wim (UBS), ne di altri fornitori. I set UBS (Golden, YenZoe, DowCla, NasLory, ecc.) sono un'altra categoria e stanno sotto.

## Gli EA nostri creati da zero
| EA | File | Primo commit | Ultimo (versione) | Magic / commento | Prove di creazione e test (in `report/` salvo indicato) |
|---|---|---|---|---|---|
| **GoldenZoe** (oro H4, trend long) | `mql5/Experts/GoldenZoe_H4.mq5` | 19/11/2026 (273eb7b4) | 30/11 (v1.14, cf5296ea) | 972311-13 (v1.13), 972321-23 (venerdi) / `GoldenZoe Buy/Sell` | `GOLDENZOE_PROFILI_CRITERI_2026-11-22`, `GOLDENZOE_METALLI_*`, `GOLDENZOE_SHORT_*` (chiuso), `GOLDENZOE_VENERDI_*`; triage `ea_triage_routine/SALVATI/` |
| **GoldenArtu** (oro, breakout compressione) | `mql5/Experts/GoldenArtu.mq5` | 29/11/2026 (c995ef8c) | 01/12 (v1.03, 5095c511) | 974311 / `GoldenArtu Buy/Sell` | `MOTORE_BREAKOUT_D1_V2_*` (simulatore), `BREAKOUT_COMP_EA_CRITERI_2026-11-30`, `GOLDENARTU_TICK_RISULTATI`, `GOLDENARTU_V103_TICK_RISULTATI` |
| **ClauBigben** (GBPUSD H4, RSI pullback, Factory) | `mql5/Experts/ClauBigben.mq5` (= `ea_factory/generated/EAF_RSIPB_GBPUSD_H.mq5`) | 01/12/2026 (019ff088) | 03/12 (v1.00, 5b5b095b) | 976302 / `ClauBigben` | `ea_factory/M5_*`, `M6_*`, `M6_EA_TESTER_RISULTATI`; specifica `ea_factory/specs/EAF_RSIPB_GBPUSD_H.json` |
| **GoldichiClau** (oro H1, Ichimoku TK) | `mql5/Experts/GoldichiClau.mq5` | 02/12/2026 (a1078d39) | 05/12 (v3.11, c36a6ba3) | 979101 / `GoldichiClau Buy/Sell` | `ICHIMOKU_TICK_*`, `ICHIMOKU_ANNI_*`, `ICHIMOKU_V310_TEST_*`, `ICHIMOKU_MIGLIORA_*`, `ICHIMOKU_SET_PROFILI_*` |
| **EA della Factory** (piloti) | `ea_factory/generated/EAF_GoldenZoeF.mq5`, `EAF_IBS_D1.mq5`, `EAF_RSIPB_GBPUSD.mq5` | 01/12/2026 | — | 975001, 975002, 976301 | `ea_factory/PILOTI_CRITERI_2026-12-01.md`, `PILOTA1/2_RISULTATI`; generatore `ea_factory/mql5_generator.py` |

**ATTENZIONE su GoldichiClau:** il sorgente originale (`Gold_Ichimoku_TK_ATR_EA.mq5`, versione 3.00) e entrato nel repository il 02/12/2026 dalla cartella `TUTTI_EA.zip` (108 file `.mq5` sul PC di Claudio). **Chi lo ha scritto prima di quella data non risulta dal repository.** Claudio deve confermare l'origine (se e suo/di un suo sviluppo, quando e con chi) prima di presentarlo come "creato da zero"; la versione 3.10/3.11 (chiusura del venerdi, nome, magic) e nostra.

## Strumenti nostri (non strategie)
`ABTG_FestiviGuard.mq5` (05/12), `ABTG_PausaGuardian.mqh` (18/11), Guardian v1.18 (`mql5_patch/copia_v1_18/`), `ABTG_PosManager.mq5` (05/12), `ABTG_NotteDashboard.mq5` (07/12), `ABTG_LottoRischio.mq5` (30/11), `ABTG_ORB_Semi.mq5` (25/11), `ABTG_CpiM5.mq5` (25/11, non candidato), Shield `ea_factory/mql5/Include/EAF/PropFirmShield.mqh`.

## Set costruiti su motori di terzi (NON "creati da zero")
YenZoe (hangsan_JPYc), DowCla (g/V5 di Wim), NasLory (nas100_H1_L), i 6 Golden (Cla, Max, Tommy, Lory, Niky, Emily), GoldJack, GinoLeo: sono **set** (parametri, magic, commento, hard SL, venerdi) sul motore UBS di Wim, partiti da set di Wim o della community. Li ho rinominati e provati, ma la strategia di base non e nostra. Vanno dichiarati come tali.

## Come si dimostra (prove da conservare)
1. Il repository con le date dei commit (comando: `git log --follow --format='%ad %h %s' --date=short -- <file>`).
2. I criteri e le previsioni scritti PRIMA dei test (file `*_CRITERI_*`) e i risultati (`*_RISULTATI_*`), con il contatore prove della Factory (`ea_factory/trial_counter.json`).
3. Il codice sorgente `.mq5` e il file compilato `.ex5` dello stesso commit; l'SHA256 dei file installati e nei report di compilazione (`Desktop\ABTG_RISULTATI\*_compilazione_*.log`).
4. Gli screenshot dei grafici con gli EA attaccati e il Journal del terminale.

## Regola per ogni challenge (Claudio, 08/12)
Almeno un EA nostro tra gli expert, con la parte maggiore del rischio sugli EA nostri; per il fratello miscele diverse e, se possibile, EA nostri diversi (oggi gli EA da zero sono 4-5: da allargare con la Factory).

## Limiti
- Autore dei commit = "Claude": l'assistente ha scritto il codice su istruzione di Claudio.
- GoldichiClau: origine anteriore al 02/12 da confermare.
- Questo indice non sostituisce una risposta scritta della prop sulle sue regole.
