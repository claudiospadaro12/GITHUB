# UBS R59 - LoryXau: si puo migliorare? Leve una alla volta (criteri e previsioni scritti PRIMA, 14/12/2026)

**Perche:** R58 (`UBS_R58_RISULTATI_2026-12-14.md`): LoryXau (G50561, oro H1) cade sul cancello PF nel 2013-15 (1,13 contro 1,15, 368 operazioni); il blocco 2020-26 e forte (1,95), tick 1,82. Regola fissa (Claudio 02/12): per un candidato B o peggio si prova a migliorarlo, leve una alla volta, scelta su una finestra, giudizio su finestre mai viste, soglie non abbassate.

**Prova:** il set `LoryXau_MEDIO` (venerdi 20:30, hard SL 5150, StartLots 0,29, magic 993012) con UN parametro alla volta a -20% e +20% (10 parametri del motore S/R: `ST1_HL_strength_L` 36, `_R` 19, `ST1_countback` 137, `ST1_MinDist_to_HL` 134,9, `ST1_UpDiff` -60, `ST1_DownDiff` -100, `Exit_stop` 3446, `Exit_limit` 761,3, `Exit_TrailSL_size` 386,3, `Exit_TrailSL_Start` 338,2; valori in `UBS_NOTTE/LEVE_R59.csv`), XAUUSD H1, deposito 80.000, motore 9.5, 1 minuto. Finestre uguali a R58: **A 2013-01..2015-12** (la debole) e **B 2020-01..2026-10**. 20 leve x 2 + 2 controlli (C0A, C0B, devono riprodurre R58: A 368 op PF 1,13; B 819 op PF 1,95) = **42 passate, stima 4-6 ore**. Riga corta `report/RIGA_UBS_R59.txt`, lunga `backtest_pipeline/righe/RIGA_LANCIA_UBS_R59.txt`, `gen_jobs_r59.py`/`gen_riga_ubs_r59.py`, jobs `UBS_NOTTE/JOBS_R59.csv`; serve `UBS_R59_SET.zip` (1 set, `report/`) sul Desktop, principale chiuso; zip risultato `ANNO_ORO_GRADINI_UBSR59_<data>`.

## Cancelli
0. **Controlli riprodotti:** operazioni entro +-3% e PF entro +-0,03 da R58 (A e B); altrimenti la riga non vale.
1. **Leva migliorativa (candidata):** PF A >= controllo + 0,10 (>= 1,23) con >= 70% delle operazioni del controllo (>= 258) **e** PF B >= controllo - 0,10 (>= 1,85) con >= 70% delle operazioni (>= 574).
2. **Nessuna adozione dallo screening.** Le candidate vanno a una seconda riga (R60), scritta solo se ce ne sono: plateau del valore (+-10% e +-30%), blocchi MAI visti 2004-2011 e 2012-2019, tick 2025-26. Adozione = PF >= controllo + 0,05 in entrambi i blocchi nuovi, tick >= 0,90 x il controllo (1,82), operazioni >= 80%, plateau (>= 3 valori vicini su 4 migliorativi). Un set migliorato resterebbe `LoryXau` con gli stessi magic (non e ancora in uso).
3. **Contatore prove:** G50561/LoryXau 38 (R57) + 20 leve = 58 + eventuali R60; la letteratura dice che con tante prove aumentano i falsi positivi: una leva che migliora A ma non B e solo rumore finche non regge sui blocchi nuovi.
4. Un solo giro: nessuna combinazione di leve in questo giro; se una leva passa, le combinazioni solo dopo R60.

## Previsioni (probabilita che siano GIUSTE)
- P1 Almeno 1 leva su 20 e candidata (cancello 1): **50%**.
- P2 Almeno 3 leve candidate: **15%**.
- P3 Controlli riprodotti (A e B): **90%**.
- P4 Almeno 4 leve peggiorano A di piu di 0,10: **35%**.
- P5 Nessuna leva dei parametri di struttura (L, R, countback, MinDist, UpDiff, DownDiff) e candidata (solo uscite: Exit_stop, Exit_limit, trailing): **55%**.
- P6 Almeno una leva migliora A di >= 0,10 ma peggiora B di > 0,10 (scambio fra periodi): **40%**.
- P7 Almeno 5 leve inerti (|dPF| < 0,02 in A e B): **25%**.

## Limiti dichiarati
Screening su 3 anni di oro in calo (2013-15, 368 operazioni: PF con errore statistico grande, un PF 1,13 contro 1,23 non e distinguibile dal caso con questo campione); set di terzi in campione; 1 minuto (gonfia i set H1); le leve non rendono i trade unici (ingressi comuni 80-99%). Nessun consiglio su taglie.
