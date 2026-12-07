# UBS R39 PILOTA - unicita dei trade, NasLory (criteri e previsioni scritti PRIMA, 07/12/2026)

**Perche:** le varianti +-20% (R19, R22d, R31, R35) NON rendono unici i trade: sui tick 2025-26 gli ingressi di NasLory coincidono con quelli dell'originale per l'80-99% (stessa direzione, entro 1 ora; 82-97% entro 5 minuti; `report/UBS_R31_*` rianalizzato il 07/12). Per ridurre il rischio ban (copia di trade identici di altri utenti) serve variare la STRUTTURA. **Pilota su NasLory prima di estendere agli altri set.** **PRIORITA (Claudio 07/12: 'prima di lanciare le prossime righe dobbiamo vedere sul NAS come va'): e la PRIMA riga da lanciare appena finisce R35A (in corso); R35B/C, R36, R34B/C, R38 e R37 aspettano il suo risultato.**

**Cosa:** NasLory MEDIO v2 (`forward_demo/NASLORY_SET_NOSTRI/NasLory_MEDIO.set`, gia in `UBS_R33_SET.zip` sul Desktop) = controllo V0 + 12 varianti strutturali via `-Imposti`, una sola finestra W: 1 minuto 2024-01-01..2026-11-13 su `NASUSD_T`, deposito 80.000 = 13 passate, stima 1-2 ore. Elenco in `report/UBS_NOTTE/R39_VARIANTI_2026-12-07.csv`, jobs `JOBS_R39.csv`.

Varianti (parametri originali: pivot L 27 / R 25, countback 190, MinDist 60, UpDiff 1640, DownDiff -760, timeframe struttura H1 = 16385):
V1 L/R x0,5; V2 L/R x1,5; V3 countback 100; V4 countback 300; V5 struttura su H2; V6 struttura su H4; V7 offset ingresso x0,5; V8 offset x2; V9 MinDist x3; V10 combinata A (L/R x0,6, countback 100, offset x0,6); V11 combinata B (L/R x1,4, countback 300, offset x1,5, MinDist x2); V12 combinata C (H2, L/R x0,7, offset x1,3). Le uscite (stop, limite, trailing) restano quelle del set. Alcuni valori (countback 300, L/R 40/37) sono oltre l'intervallo di ottimizzazione del set (200 / 30): se l'EA li limita, la variante coincide con il bordo (lo si vede dal risultato).

## Misure e cancelli (scritti prima)
1. **Sovrapposizione**: quota degli ingressi della variante che hanno un ingresso del controllo (stessa direzione) entro 5 minuti; **unica = <= 30%**. Si riporta anche entro 1 ora e il verso inverso. (`backtest_pipeline/ubs_r39_parse.py`)
2. **PF**: variante utilizzabile = PF >= 1,20 con >= 100 operazioni sulla finestra W (stesso cancello di R31). Nessuna soglia abbassata.
3. **Esito del pilota** = numero di varianti "unica + PF". Se 0 su 12: la strada strutturale su questo set non regge e lo dico. Se >= 1: passo a validare quella variante a tick e sulle altre finestre prima di qualunque uso.
4. Si sceglie fra le varianti con regola fissa (PF minimo fra le finestre / non il PF massimo); nessuna scelta sull'unica finestra del pilota.
5. Il contatore delle prove aumenta di 12; piu varianti = piu falsi positivi: una singola variante che passa NON e una conferma.

## Previsioni (probabilita che siano GIUSTE)
- P1 Almeno 1 variante su 12 ha sovrapposizione <= 30% (5 min): **55%**.
- P2 Almeno 1 variante su 12 e "unica + PF": **30%**.
- P3 Le varianti con struttura su H2/H4 (V5, V6, V12) hanno la sovrapposizione piu bassa fra le singole: **60%**.
- P4 Le varianti L/R x0,5 e combinata A (V1, V10) hanno PF sotto il controllo: **65%**.
- P5 La sovrapposizione mediana delle 12 varianti e sotto il 60% (contro 80-99% delle +-20%): **70%**.
- P6 Il numero di operazioni cambia di piu del 25% in almeno 6 varianti su 12: **60%**.

## Limiti
Una sola finestra (26 mesi, Nasdaq in rialzo, simbolo `NASUSD_T`); set di Wim, finestra W dentro la scelta di Claudio; nessuna prova che le prop confrontino i trade in questo modo (la misura e un proxy); le prop possono valutare anche taglia, tempi di uscita e simbolo; nessuna garanzia contro il ban. Nessun consiglio su taglie.
