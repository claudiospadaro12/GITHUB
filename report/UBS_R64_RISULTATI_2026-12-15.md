# UBS R64 - 7 set di indici USA di Wim mai misurati: RISULTATI (15/12/2026)

**Cosa e:** 16 passate (zip `ANNO_ORO_GRADINI_UBSR64_20261215_0100`) su `NASUSD_T`/`SPXUSD_T`, set cosi come consegnati (Risk=0, 0,1 lotti, deposito 100.000, motore 9.5). M = 1 minuto 2024-01..2026-11-13 (di fatto da 09/2024), T = tick reali 2025-01..2026-11-13. Parser `backtest_pipeline/ubs_r64_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R64_2026-12-15.csv`. 16/16 valide, qualita storico 99-100%.

| set | M PF (op) | T PF (op) | T/M | T senza i 3 migliori | anni T | weekend % | <2 min % | cancelli 1/2/3 |
|---|---|---|---|---|---|---|---|---|
| NAS_VOL_M15_D | 1,05 (148) | 1,05 (126) | 1,00 | 0,92 | 2025 -6, 2026 +73 | 26 | 0 | NO / ok / NO |
| NAS_VOL_M15_E | 1,21 (188) | 1,04 (162) | 0,86 | 0,83 | 2025 -148, 2026 +198 | 9-11 | 0,5 | NO / ok / ok |
| VolUS500_g | 1,24 (382) | **1,14** (348) | 0,92 | 1,05 | +144 / +92 | 5 | 0,5 | NO (per 0,01) / ok / ok |
| US500d | 1,07 (169) | 0,99 (149) | 0,93 | 0,91 | +12 / -18 | 5 | 3 | NO / ok / NO |
| US100_1 | 1,41 (637) | 1,09 (553) | 0,77 | 1,05 | +158 / -41 | 1 | 12 | NO / ok / ok |
| US100_2 | 1,78 (182) | 1,25 (155) | **0,70** | 1,06 | +52 / +12 | 0 | 8-12 | ok / NO / ok |
| USTEC_M15_e versione W (tutto l'anno) | 1,11 (96) | 1,11 (88) | 1,00 | 0,88 | +75 / -49 | 1 | 8-12 | NO / ok / NO |
| USTEC_M15_e versione S (tutto l'anno) | 1,34 (189) | 1,17 (171) | 0,87 | 1,03 | +92 / -13 | 1 | 9-12 | ok / ok / ok |
| **USTEC_M15_e, versione GIUSTA per stagione** (regola scritta prima) | 1,16 (165) | **1,06 (154)** | 0,91 | - | netto T +25 | - | - | **NO / ok / NO** |

Stagione giusta = US ora legale (2a domenica di marzo-1a di novembre) -> S, ora solare -> W. La combinazione "sbagliata" (W d'estate + S d'inverno) da M 1,42 / T 1,29 (120 / 105 operazioni): ipotesi post hoc, campione piccolo, NON usata.

**Verdetto (cancelli scritti prima, nessuna soglia cambiata): 0 set su 7 passano.** Piu vicini: US100_2 (T 1,25, M 1,78 ma rapporto 0,70: il 1 minuto gonfia del 30%) e VolUS500_g (T 1,14 contro 1,15 per 0,01; PF senza i 3 migliori 1,05; netto T +236 su 100.000 a 0,1 lotti = 0,2%). USTEC_M15_e passerebbe solo con la versione S usata tutto l'anno, cioe fuori regola.

**Previsioni:** P1 (16 partono) giusta; P2 (>=1 passa, 35%) giusta; P3 (>=3 passano, 10%) giusta; **P4 (versione giusta migliore, 70%) SBAGLIATA** (1,16/1,06 contro 1,42/1,29); **P5 (>=3 set con T/M < 0,75, 55%) SBAGLIATA** (solo US100_2); P6 (>=2 Volatility con tick < 1,15, 60%) giusta (tutti e 3); P7 (>=1 Indicement passa, 30%) giusta; P8 (US100_1/2 entro 0,20, 55%) giusta (1,09 / 1,25); P9 (>5% weekend... >10% in un set, 60%) giusta (NAS_VOL_D 26%, NAS_VOL_E 11%). **7 su 9.**

**Limiti:** set di Wim, IS probabilmente 2020-23, 26 mesi con indici in rialzo e quasi tutto 2025; nessun set ha un netto significativo (+25..+236 su 100.000 a 0,1 lotti nel tick); NAS_VOL_D/E con 9-26% di posizioni nel weekend e MaxTrades 10 non sono Friday-safe; contatore prove campagna +16; PF 1 minuto da non usare per i set veloci. Nessuna correlazione ne varianti: nessun set passa. **Chiusa la famiglia 'indici USA di Wim non misurati': non c'e un terzo gamba non-oro li' (stesso esito di R30, R34B).** Nessun consiglio su taglie.
