# Piloti della Factory: criteri scritti PRIMA dei risultati (01/12/2026)

## Pilota 1: la Factory riproduce GoldenZoe? (parita)
**Domanda:** `EAF_GoldenZoeF` (generato) si comporta come `GoldenZoe_H4` v1.14 (scritto a mano)? Stessi parametri: XAUUSD H4, canale 55, SL 3 ATR, trail 3 ATR, solo long, chiusura venerdi 20:00, rientro solo su nuovo breakout, rischio 0,5%.
**Passate (6, modello 1 minuto, deposito 80.000):** IS 2004-2014, OOS 2015-2022, hold-out 2023-01..2026-11-01, una per ciascun EA. Lo Shield della Factory ha i limiti DD al 99% (spenti) solo per questo confronto di parita.
**Differenze note attese:** (1) lotto: GoldenZoe usa l'equity, lo Shield il saldo; (2) arrotondamento del lotto; (3) la Factory prima di entrare controlla che il rischio entri nei limiti.
**Esito PARITA:** per ciascun periodo numero di operazioni entro +-5% e PF entro +-5% e stesse date di ingresso nel 90% dei casi. **Esito DIVERSO:** si cerca la causa (Engine contro codice a mano) prima di fidarsi della Factory.
**Previsione (scritta prima):** parita al 75%: il rischio maggiore e il rientro dopo il venerdi e l'attesa di una barra dopo l'uscita.
**Poi, tribunale (stessi cancelli di `ea_triage_routine/config/soglie.json`):** il generato deve essere PROMOSSO come GoldenZoe (PF IS >= 1,25, OOS >= 1,15, >= 200 operazioni, >= 60% anni positivi, costi x2 PF >= 1,1).

## Pilota 2: la Factory sa dire di no? (IBS D1 su indice)
**Domanda:** `EAF_IBS_D1` (acquisto se IBS < 0,2 con chiusura sopra EMA200 D1, uscita dopo 1 barra, SL 2 ATR) su `NASUSD_EXT` D1 2010-2026 passa il tribunale?
**Passate (da fare dopo il pilota 1):** IS 2010-2017, OOS 2018-2022, HO 2023-2026, modello 1 minuto, deposito 80.000. Costi: il simbolo custom ha spread 0, quindi i costi si aggiungono in Python (proporzionali al prezzo, come nelle altre prove).
**Previsione:** SCARTATO (nel test del 28/11 le celle IBS erano al 72-91% del controllo con ingressi casuali). Se la Factory lo PROMUOVE, il tribunale ha un buco e si corregge prima di andare oltre.

## Cosa dimostra la coppia
Un tribunale che promuove GoldenZoe e scarta IBS (e che al tempo stesso li misura con un EA generato) e una macchina che sa dire sia si sia no. Se promuove entrambi o nessuno, non e ancora pronta.
