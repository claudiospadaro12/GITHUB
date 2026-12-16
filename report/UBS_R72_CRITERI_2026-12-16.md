# R72: i 3 EA Tesla (MEDIO) con lo spread reale di FTMO, criteri e previsioni scritti PRIMA (16/12/2026)

**Perche:** R65-R68 usavano uno spread di 13 punti FISSI (0,13 USD). Il 16/12 lo spread di TSLA misurato in sessione sul conto FTMO e stato: mediano 30 punti = 0,0825% del prezzo (364 USD), 90 percentile 44 punti = 0,1216% (`report/FTMO_SPREAD_TSLA_20261216_2059.txt`, un solo giorno, senza apertura 16:35-16:54 e senza 22:00-22:50). Stima fatta a mano: il guadagno per operazione calerebbe del 22% (Kira), 14% (Artu), 12% (Jack) al mediano. R72 la misura nel tester.

**Simboli (script `ABTG_ImportM1NY.mq5` v1.01, riga `IMPORTA_TSLA_SPREAD`, 1 volta):** cloni di `TSLAD_T` (stessi CSV Dukascopy, stesso contratto 1 e tick 0,01, volume massimo 10.000): `TSLA13_T` = 13 punti fissi (controllo), `TSLAS83_T` = spread PROPORZIONALE 0,0825% della chiusura di ogni barra, `TSLAS122_T` = 0,1216%. **Proporzionale e non 30/44 punti fissi** perche il prezzo storico (adattato agli split) nel 2021-23 era ~200-410 USD contro ~364-490 oggi: 30 punti fissi sarebbero 0,07-0,15% nel 2021 e non rappresenterebbero lo spread di oggi in percentuale.

**Passate (27):** KiraTsla (BK_TSLA D), ArtuTsla (TSV07), JackTsla (SR_H4) MEDIO cosi come consegnati (`UBS_R67_SET.zip`, StartLots/MaxLots NON sovrascritti; unici override Risk=0 e simbolo) x finestre A (2021.01.01-2024.01.01) e B (2024.01.01-2026.12.14) x versioni S e I x 2 spread = 24, piu 3 CONTROLLI PROP (finestra A, versione S) su `TSLA13_T` che devono riprodurre R67/R68 al centesimo. 1 minuto, deposito 80.000. Selezione per stagione come R67/R68 (S in ora legale USA, I in ora solare; parser da `ubs_r68_parse.py`).

**Cancelli (per ciascun EA MEDIO):**
- G0: 27/27 partenze, qualita >= 95%, >= 40 operazioni in A e B.
- G1 (controllo): i 3 PROP su `TSLA13_T` = R67: KIR 133 op +2.285,81; ART 206 op +5.234,88; JAC 120 op +6.908,22.
- G2 (volume): volume = MaxLots del MEDIO (136 / 107 / 154) in >= 95% delle operazioni (se no, il clone ha il volume massimo sbagliato).
- G3 (spread mediano 0,0825%): PF >= 1,20 in A e in B.
- G4 (spread al 90 percentile 0,1216%): PF >= 1,20 in A e in B.
Un EA "regge lo spread reale" se passa G3 (G4 e la prova di stress). Soglie invariate rispetto a R66-R68.

**Informativi:** PF e netto contro R68 (stessi set a 13 punti), prezzo medio d'ingresso e spread medio in punti per finestra, guadagno medio per operazione in % del prezzo contro la stima a mano (0,126 / 0,232 / 0,278% al mediano), anni positivi, DD.

**Previsioni (scritte prima):**
- P1 27/27 passate partono e aprono operazioni: 85% (rischio: template personalizzato non copiato bene).
- P2 G1 (3 controlli identici a R67): 85%.
- P3 G2 (volume = MaxLots) per tutti e 3: 85%.
- P4 il PF cala rispetto a R68 in ogni finestra e per ogni EA al mediano: 85%.
- P5 KiraTsla ha PF < 1,20 in A al mediano (era 1,25): 55%.
- P6 ArtuTsla e JackTsla passano G3: 75%.
- P7 tutti e 3 passano G3: 40%.
- P8 tutti e 3 passano G4: 20%.
- P9 JackTsla passa G4: 75%.
- P10 prezzo medio d'ingresso in A tra 200 e 320 USD: 70%.

**Limiti dichiarati:** spread misurato in un solo giorno e solo dalle 16:54; il tester usa lo stesso % per tutte le ore (a inizio sessione e piu largo: 33-34 punti contro 24 alle 21:30); slippage sugli stop non incluso; 1 minuto non tick; commissione FTMO (0,002% per lato) non inclusa (trascurabile); set di terzi in campione; margine 30% e sessione non provati. Nessun consiglio su taglie; nomi e magic congelati (995xxx).
