# EA Factory, M1 (leve su GoldenZoeF) + M2 (walk-forward): risultati (01/12/2026)
Criteri e previsioni: `M1_M2_CRITERI_2026-12-01.md`. Base `EAF_GoldenZoeF`: IS 1,26 / OOS 1,23 / HO 2,02, costi x2 1,09 (unico cancello fallito). Contatore prove 47.
## M1: 8 varianti, una leva alla volta
| Variante | IS | OOS | HO | costi x2 | Esito |
|---|---|---|---|---|---|
| V1 trail 2,0 | 1,07 | 1,19 | 1,48 | 0,96 | SCARTA (peggio) |
| V2 trail 4,0 | 1,34 | 1,13 | 1,94 | 1,09 | SCARTA (OOS) |
| V3 stop 2,0 | 1,22 | 1,23 | 1,86 | 1,07 | SCARTA |
| **V4 stop 4,0** | **1,26** | **1,26** | 2,21 | **1,10** | **PROMUOVI** (regola (a)) |
| V5 volatilita relativa | 1,38 | 1,12 | 1,87 | 1,09 | SCARTA (OOS 1,12) |
| V6 trend EMA200 D1 | 1,30 | 1,21 | 1,99 | 1,09 (appena sotto 1,10) | SCARTA |
| V7 TP 6R | 1,26 | 1,23 | 2,02 | 1,09 | identica alla base: il TP non scatta mai |
| V8 tempo 60 barre | 1,26 | 1,23 | 2,02 | 1,09 | identica alla base: l'uscita a tempo non scatta mai |
**Lettura onesta:** V4 e PROMUOVI per la regola (a) scritta prima, ma (1) la regola (b) (+0,05 su IS e OOS) NON e rispettata: IS uguale, OOS +0,03; (2) il passaggio del cancello costi x2 e di ~0,001 (1,10 contro 1,09 di V6, arrotondati): rumore; (3) il plateau dello stop e PIATTO (stop 3,2 / 4,8 / 5,6 tutti PF 1,26): lo stop non e mai il vincolo, esce il trailing; V4 e quindi la stessa strategia, non un'altra. **Nessun miglioramento reale trovato dalle leve:** trail piu stretto/largo peggiora, filtri riducono operazioni e OOS, TP e tempo non incidono. Previsioni: >= 1 PROMUOVI 30% (si, per arrotondamento); >= 1 migliorativa (b) 20% (no); V8 piu probabile (no, inattiva); V7 peggiora l'IS 70% (no, inattiva).
## M2: walk-forward (griglia N x trail, IS 3 anni / OOS 1 anno)
GoldenZoeF: **NON PASSA** (anni OOS in profitto 58% < 60%; PF OOS concatenato 1,27; n 432); la regola fissa fa meglio (PF 1,36 contro 1,27). V4: NON PASSA (58%; PF 1,30; regola fissa 1,40). Riottimizzare ogni anno peggiora: i parametri fissi reggono meglio del WFA.
**Conclusione:** GoldenZoe con chiusura del venerdi (FTMO Standard) resta al limite dei cancelli di costo (1,09-1,10), con vantaggio reale (HO 2,0-2,2) ma margine sottile; le leve non aggiungono. Lo stop 4 ATR non cambia la strategia (puo essere adottato senza svantaggio ma non e un miglioramento dimostrato).
