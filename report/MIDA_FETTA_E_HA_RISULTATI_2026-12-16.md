# Midas: fetta oraria (mar-gio, 14:30-19:00 IT) e candele Heikin Ashi - risultati (16/12/2026)
Criteri e previsioni scritti prima: `MIDA_FETTA_CRITERI_2026-12-16.md` (+ addendum HA). Oro FTMO M1 2018-2026.11, costo 0,35 $, regole V4 invariate. Script `backtest_runner/simulatore/mida_fetta.py` e `mida_ha.py`; dati grezzi `MIDA_FETTA_RISULTATI_...txt`, `MIDA_HA_RISULTATI_...txt`.
## 1. La fetta (solo 15:30-20:00 server = 14:30-19:00 IT, solo martedi-giovedi)
V4a (con ciclo ricostruito), PF netto / LORDO, n operazioni (IS 2018-22 | OOS 2023-24 | HO 2025-26):
- R finestre originali tutti i giorni: 0,38 / 0,99 (206) | 0,42 / 0,79 (91) | 0,46 / 0,65 (48)
- B pomeriggio tutti i giorni: 0,48 / 1,17 (103) | 0,23 / 0,48 (29) | 0,80 / 1,15 (25)
- **C la regola (pomeriggio mar-gio): 0,41 / 1,09 (55) | 0,23 / 0,47 (16) | 1,95 / 2,59 (10)**
- E pomeriggio solo lun+ven: 0,56 / 1,26 (48) | 0,23 / 0,50 (13) | 0,37 / 0,61 (15)
- F mattina mar-gio: 0,34 / 0,95 (72) | 0,74 / 1,35 (35) | 0,20 / 0,32 (15)
V4c (senza ciclo): C 0,38 / 1,02 (140) | 0,39 / 0,83 (42) | 0,80 / 1,21 (49); E (lun+ven) 0,40 / 1,09 | 0,37 / 0,73 | 0,47 / 0,70.
Lettura: la fetta migliora SOLO nel 2025-26 (V4a C: 10 operazioni, lordo 2,59) e nel 2018-22 il lordo sale appena a 1,09; nel 2023-24 e' peggio di tutto (0,47). Il "venerdi giorno peggiore" non si vede: lun+ven nel pomeriggio fa meglio di mar-gio in IS (lordo 1,26 contro 1,09). La "mattina molto negativa" e' vera in IS e HO ma non nel 2023-24 (F lordo 1,35). Con 55/16/10 operazioni non e' giudicabile (cancello >= 200 op IS) e il netto resta 0,23-0,41 in IS/OOS: nessuna cella passa. Il miglioramento visto dagli utenti sugli ultimi 2 anni coincide con 10-25 operazioni del 2025-26 (oro in forte rialzo) = rumore + regime.
## 2. Heikin Ashi alla lettera
Indicatori (Supertrend 10/3,5, SAR 0,02/0,2, EMA) sulle candele HA M1; esecuzione sui prezzi veri; HAb = + 3 candele HA dello stesso colore; HAc = + candela di segnale senza ombra opposta.
- Tutti i giorni, con ciclo: HAa lordo IS/OOS/HO 0,96 / 0,80 / 0,70 (netto 0,37 / 0,42 / 0,50); HAb 0,85 / 0,91 / 1,00; HAc 0,96 / 1,29 / 1,22 con 88 / 28 / 15 operazioni (netto 0,39 / 0,75 / 0,91).
- Senza ciclo: HAa 0,95 / 0,98 / 0,90; HAb 0,89 / 1,02 / 0,97; HAc 0,87 / 1,20 / 1,03 (netto 0,34 / 0,67 / 0,79).
- HA + fetta mar-gio: lordo IS 1,05-1,27 con 27-138 operazioni, netto IS 0,40-0,55, OOS netto 0,31-0,81 (4-43 operazioni).
Lettura: le HA non cambiano il quadro (lordo IS 0,85-0,96, come standard), il filtro "corpo pieno" (HAc) migliora il lordo solo in OOS/HO con 15-28 operazioni; il costo (0,4R) resta il problema. Nessuna cella con netto IS >= 1,25.
## Verdetto e previsioni
0 candidate (nessuna cella passa i cancelli; numerosita IS < 200 nelle celle strette). Previsioni fetta 4/6 giuste (P3 e P4 sbagliate: C non migliore di B in IS, lun+ven non peggio); HA 4/4. Contatore prove Mida: 17 + 12 (fetta) + 12 (HA) = 41.
Limiti: HA calcolate da M1 standard (l'HA dell'altro utente puo avere settaggi diversi); ciclo ricostruito; "3 stoppini" interpretato in due modi; esecuzione a mercato alla barra successiva; il test dell'altro utente e' su Dukascopy 2024-26 con spread 0,12 $ e rischio 1% (il mio costo 0,35 $ e piu alto: con 0,12 il netto IS salirebbe ma il lordo resta ~1,0).
Aneddoto Alfio: nella live Paolo dice solo "Alfio ha detto che dalle 6 e mezzo di mattina secondo lui la fa verso quell'ora. Io alle 6.30 dormo" (01:44:45): nessun risultato dichiarato, e le 6:30 sono fuori dalle finestre insegnate; non misurato (potrebbe essere un test a parte).
