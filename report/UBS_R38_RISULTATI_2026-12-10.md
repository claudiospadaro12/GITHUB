# UBS R38, risultati (10/12/2026)

**Cosa e':** i set NOSTRI PROP/MEDIO/ALTO di ReapKiraGold, TommyPhantom, MaxBotOro (oro), GinoLeoPro/GinoLeoRush (oro D1) e Daytrade Pro EuroNiky/YenStefy provati nel tester BCM (deposito 80.000). Zip `ANNO_ORO_GRADINI_UBSR38_20261210_1222` (2 parti). Parser `backtest_pipeline/ubs_r38_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R38_2026-12-10.csv`. Criteri e previsioni scritti prima: `UBS_R38_CRITERI_2026-12-07.md`.

78/78 passate valide (0 KO), qualita 98-100%. Finestre: oro 4 anni interi (2013, 2018, 2020, 2025) a 1 minuto; GinoLeo/Daytrade A 2013-15, B 2020-26 a 1 minuto, T tick 2025-26. DD = equity USD / 80.000.

## Gate 1 (DD, ordine PROP<MEDIO<ALTO, 0,5-1,6x di 3/6/10%)
Ordine rispettato in tutte le famiglie e finestre. Rapporto col DD obiettivo:
| Famiglia | rapporto (min-max) | lettura |
|---|---|---|
| GinoLeoPro | 0,45-1,06 | B/T 0,9-1,06x; A 0,46x (2013-15 piu calmo) |
| GinoLeoRush | 0,31-0,98 | B/T 0,88-0,98x; A 0,31x |
| ReapKiraGold | 0,39-1,41 | 2013 1,11/1,20/1,40x (vicino a MaxAllowedDD 3/9/15: 1,11/0,80/0,94); 2025 0,39-0,69x |
| TommyPhantom | 0,19-0,64 | quasi sempre sotto 0,5x: troppo prudente |
| MaxBotOro | 0,14-0,40 | sotto 0,5x ovunque: lotti v1 troppo bassi |
| EuroNiky | 0,10-0,12 | lotti ~8x troppo bassi |
| YenStefy | 0,07-0,09 | lotti ~11x troppo bassi |

Fattori indicativi per portare il DD peggiore all'obiettivo (NON applicati, decide Claudio): MaxBotOro x2,5-2,7; Phantom PROP x3,0 / MEDIO x1,75 / ALTO x1,55; Daytrade x8-11; Reaper x0,7-0,9 (gia al limite nel 2013).

## Gate 2 (lotto reale)
Fisso per GinoLeo (0,31/0,62/1,03 Pro; 0,14/0,27/0,45 Rush). **Scala col prezzo (cala quando l'oro sale) per Reaper (PROP 0,11 -> 0,04), Phantom (0,03 -> 0,01) e MaxBotOro (0,06 -> 0,02)**: il DD varia 2,6-3x fra 2013 e 2025, linearita non rispettata (come NasLory).

## Gate 3 (venerdi, 0 posizioni nel weekend, festivi esclusi)
Oro: solo festivi (venerdi dopo Thanksgiving 2013/2018/2020, 31/12 2020 e 2021): Reaper, Phantom, MaxBotOro e GinoLeo chiudono il venerdi. In B/T 0 casi non festivi. **Daytrade 2013-14: 1 caso EuroNiky (01/11/2013 ven 17:06 -> lun) e 2 YenStefy (01/11/2013, 28/03/2014) non festivi, 0 nel 2020-26.**

## Gate 4 (PF di riferimento, non di promozione)
GinoLeoPro B 2,08 / T 2,43 (R34A: 2,04 / 2,71); GinoLeoRush B 1,97 / T 2,12 (2,04 / 2,51): la chiusura del venerdi costa poco. Reaper PF 1,30-2,83 e Phantom 1,29-3,09 in tutti gli anni (PF piu alto nel 2025). MaxBotOro 2,61 / 1,16 / 2,52 / 2,05: **2018 debole (PF 1,16, netto +512 a PROP)**. Confronto con i conti del 09/11 non rifatto.

## Gate 5 (Daytrade, MEDIO contro MEDIO_H)
Cosi com'e scritto il confronto misura l'effetto della CHIUSURA DEL VENERDI, non dell'hard SL, e **non e neutro**: EuroNiky MEDIO PF 0,71 / 1,75 / 1,37 contro MEDIO_H 0,95 / 4,87 / 10,23 (T: 149 op contro 148); YenStefy 1,53 / 1,52 / 1,67 contro 1,22 / 2,11 / 1,49 (qui la chiusura migliora A e T). **Senza chiusura del venerdi 13-86 operazioni attraversano il weekend** (YenStefy B 86 su 336 = 26%). La neutralita dell'hard SL vero e propria resta non verificata (R11 EURUSD V2 T 12,67 contro MEDIO_H T 10,23).

## Gate 6 (giorno peggiore chiuso, ALTO < 4%, informativo)
Reaper ALTO -9,31% (2013), -4,46%, -3,50%, -4,32%; Reaper MEDIO 2013 -4,62%. GinoLeoRush ALTO -4,31/-4,32%; GinoLeoPro ALTO -3,71/-3,72%; Phantom, MaxBotOro, Daytrade sotto 3%. Giorno chiuso, senza flottante.

## Verdetti per famiglia
- **GinoLeoPro, GinoLeoRush: PASSANO** (gate 1-3 in B/T, PF 2,0-2,4, 1 solo residuo = 31/12 festivo). Set `GTP_SET_NOSTRI` utilizzabili cosi come sono; Rush ALTO oltre il 4% nel giorno peggiore.
- **ReapKiraGold: PROP e MEDIO passano i gate 1 e 3 (con lotto che scala col prezzo); ALTO NO** (giorno peggiore -9,31% e DD 14%; MEDIO borderline -4,62%).
- **TommyPhantom: gate 1 NON passa (DD troppo basso), set da rifare v2** (resto regolare, PF 1,3-3,1).
- **MaxBotOro: gate 1 NON passa (DD 0,14-0,40x), v2 necessaria**; PF 2018 1,16.
- **EuroNiky/YenStefy: lotti v1 sbagliati ~10x; con la chiusura del venerdi EuroNiky perde il vantaggio (PF 0,71 / 1,75 / 1,37), YenStefy stabile ma debole (PF 1,5-1,7)**; restano fuori flotta (regola 08/12, residui del weekend nel 2013-14).

## Previsioni P1-P7
P1 Reaper DD ~ MaxAllowedDD (70%): giusta nel 2013, non negli altri anni. P2 Phantom (55%): sbagliata (DD 0,2-0,6x). P3 Goldbot DD sotto l'obiettivo (60%): giusta. P4 GinoLeo lotto scala col prezzo (70%): sbagliata (lotto fisso); Pro DD < Rush (65%): sbagliata (Pro piu alto). P5 Reaper/Phantom tengono il weekend (50%): no, solo i festivi. P6 hard SL neutro (60%): non confermata (vedi gate 5); EURUSD PF>5 (70%): solo su MEDIO_H; USDJPY PF A<1,15 (45%): non avvenuta, giusta. P7 famiglia KO (35%): nessun KO, giusta. Punteggio circa 4 su 8.

## Limiti
Tutto oro in campione di Wim (set di terzi), 1 minuto per 2013-26 (gonfia i set veloci H1/H4), DD chiuso+equity del report (flottante dentro), giorno peggiore senza flottante, nessun consiglio su taglie. Prossimi (decide Claudio): v2 dei lotti per Phantom/MaxBotOro, decisione su Reaper ALTO, challenge con le miscele.
