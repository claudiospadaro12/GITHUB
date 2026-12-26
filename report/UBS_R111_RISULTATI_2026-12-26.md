# UBS R111 - RISULTATO: petrolio WTI su storico Dukascopy 2012-2026 (26/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR111_20261226_1206`, 30/30 passate valide (6 set x 5 blocchi, 1 minuto, deposito 100.000, 0,1 lotti = 10 barili, `USOILD_T`, spread fisso 0,049, swap disattivato). Criteri e previsioni: `UBS_R111_CRITERI_2026-12-26.md` (soglie NON modificate). Parser `backtest_pipeline/ubs_r111_parse.py`, analisi `ubs_r111_analisi.py`, controllo orologio `ubs_r111_clock.py`, costi `ubs_r111_extra.py`, dati `UBS_NOTTE/RISULTATI_R111_2026-12-26.csv`.

## 1. G0 (validita del feed su k, 09/2024-11/2026, contro i report BCM)
| set | op Duka / BCM | PF Duka / BCM | esito |
|---|---|---|---|
| P19 | 136 / 115 | 1,53 / 1,96 | NO (PF -0,43) |
| P20 | 285 / 250 | 1,41 / 1,34 | ok |
| P21 | 228 / 206 | 1,24 / 1,27 | ok |
| P24 | 229 / 204 | 1,55 / 1,38 | ok |
| P35 | 79 / 55 | 0,98 / 1,31 | NO (op +44%) |
| X2 (XT207) | 258 / 258 | 1,51 / 1,33 | ok |

**G0 passa: 4 set su 6** (soglia >= 4/6).

## 2. Regola dell'orologio (scritta prima): ALLA LETTERA SCATTA, R111 NON e giudicabile
Regola: se l'ora di ingresso media dei set H1 (P19, P20, P21, P24) su k differisce di >= 1 ora dal BCM, il feed e dichiarato sfasato.
Differenza misurata (Duka meno BCM, stessa finestra): P19 +1,54 h, P20 +0,96 h, P21 +1,34 h, P24 +1,42 h. **Tre su quattro sono >= 1 ora: alla lettera il feed e dichiarato sfasato e R111 non e giudicabile.**

Diagnosi (aggiunta dopo, NON cambia il verdetto scritto prima):
- Gli ingressi corrispondono con orologio non spostato: stesso verso entro 5 minuti 54% (P19), 48% (P20), 44% (P21), 46% (P24), 43% (X2), 36% (P35); entro 1 ora 56-70%. Se il feed fosse spostato di +-1 h le coincidenze a 5 minuti sarebbero 1-6 (misurate 1-6), quindi un offset di 1 ora non c'e.
- Gli istogrammi per ora (P19, P21, P24) hanno la stessa forma nelle ore 13-17, il picco dell'apertura americana.
- La differenza delle medie viene da ingressi alle ore 23 (10-17 per set su k, in buona parte la domenica sera: P19 8 su 10, P20 7 su 17, P21 9 su 15, P24 10 su 15) che sul BCM non esistono (l'import ha sessioni piene dom-ven, il BCM ha una sessione diversa): senza di essi Duka meno BCM scende a +0,85 (P19), +0,23 (P20), +0,64 (P21), +0,67 (P24). Escluderli e una scelta fatta dopo.
- Conclusione onesta: il feed non e sfasato di un'ora, ma ha una sessione diversa dal BCM; la regola scritta e comunque scattata. **Verdetto formale: NON GIUDICABILE. Le tabelle sotto sono INFORMATIVE.**

## 3. G1-G5 (informativi)
Blocchi a 2012-14, b 2015-17, c 2018 + 2019 + Q4 2020, d 2021-08/2024. Anni completi per G3/G4: 2012-2019 e 2021-2023 (2020 e 2024 parziali esclusi).

| set | PF a / b / c / d | aggregato (n, PF, senza top3) | anni + | PF ribasso+laterale | durata mediana |
|---|---|---|---|---|---|
| P19 | 1,17 / 1,24 / 1,34 / 1,29 | 658, 1,26, 1,25 | 8/11 | 1,44 | 1,2 h |
| P20 | 1,47 / 1,16 / 1,36 / 1,10 | 1.491, 1,23, 1,19 | 9/11 | 1,25 | 0,3 h |
| P21 | 1,28 / 1,59 / 1,51 / 1,31 | 1.152, 1,38, 1,36 | 11/11 | 1,53 | 0,6 h |
| P24 | 1,54 / 1,16 / 1,25 / 1,42 | 1.163, 1,37, 1,35 | 10/11 | 1,50 | 6,2 h |
| P35 (D1) | 1,72 / 1,46 / 1,59 / 1,14 | 406, 1,38, 1,36 | 9/11 | 1,45 | 34,2 h |
| X2 | 1,24 / 1,24 / 1,25 / 1,50 | 1.475, 1,34, 1,30 | 10/11 | 1,50 | 0,6 h |

Alla lettera dei cancelli (se il feed fosse giudicabile): **G2, G3, G4 passati da tutti e 6**; G5 (swap 10% annuo, solo P35 che tiene la notte): PF 1,26, passa. Regimi (tutti i set insieme): ribasso PF 1,46 (n 2.109), rialzo 1,21 (n 2.191). Anno peggiore per set: 2024 (P19, P21, X2), 2017 (P20), 2016 (P24), 2023 (P35); nessuno nel 2020.
Sul 2025 (k, ribasso) PF: P19 1,45, P20 0,97, P21 1,03, P24 1,14, P35 0,98, X2 1,24.

## 4. Il punto debole: il vantaggio per operazione e minuscolo
Netto medio per operazione (10 barili): P19 0,42 USD, P20 0,19, P21 0,37, P24 0,80, P35 2,31, X2 0,36 (cioe 2-8 centesimi per barile, contro uno spread fisso di 4,9 centesimi gia incluso).
PF a-d con un costo extra per operazione di 1/4, 1/2 e 1 spread (0,12 / 0,25 / 0,49 USD):
| set | +1/4 | +1/2 | +1 spread |
|---|---|---|---|
| P19 | 1,18 | 1,11 | 0,96 |
| P20 | 1,08 | 0,94 | 0,70 |
| P21 | 1,25 | 1,12 | 0,90 |
| P24 | 1,31 | 1,25 | 1,13 |
| P35 | 1,36 | 1,34 | 1,30 |
| X2 | 1,22 | 1,10 | 0,89 |
**Con uno spread reale doppio di quello assunto (o con slippage) P19, P20, P21 e X2 non reggono; resistono solo P24 e P35.** Sul blocco k (con extra costo di 1 spread): P19 1,19, P24 1,29, X2 1,15, gli altri sotto 1.
Posizioni che attraversano un sabato (a-d): P24 107, P35 122 (non Friday-safe), P19 26, P20 22, P21 26, X2 40.

## 5. Previsioni (scritte prima)
P1 G0 passa 70%: si verifica (giusta). P2 P19 passa G2 25%: si verifica (sbagliata). P3 P35 passa G2 25%: si verifica (sbagliata). P4 almeno un candidato 15%: si verificherebbe in via informativa (sbagliata). P5 PF aggregato P19 < 1,96 90%: si verifica, 1,26 (giusta). P6 >= 4/6 set con PF >= 1,00 50%: 6/6 (giusta). P7 ribasso < rialzo 40%: non si verifica, 1,46 contro 1,21 (giusta). P8 2020 peggiore per >= 3 set 35%: 0 (giusta). P9 P19 >= 100 operazioni per blocco 70%: si verifica (giusta). P10 PF ribasso >= 1,10 per almeno un set 30%: si verifica per tutti e 6 (sbagliata). P11 G0 passa e orologio coerente 60%: G0 passa ma la regola scritta dell'orologio scatta (sbagliata alla lettera). **6 giuste su 11.**

## 6. Lettura
- Il petrolio in questi set di terzi rende in positivo su 13 anni, in tutti i regimi, e meglio nei ribassi che nei rialzi: contro la previsione. Ma e la stessa famiglia di breakout (correlazione fra set non misurata) e l'edge per operazione e piccolo.
- Il feed Dukascopy ha ingressi in comune col BCM solo per meta, quindi i blocchi a-d dicono che il tipo di sistema ha funzionato in passato su un altro prezzo, non che i risultati del BCM siano replicati.
- Limiti: spread fisso, nessuno slippage, swap spento, 1 minuto (i set H1 veloci gonfiano), 2013 con ~37% di barre in meno, 2020 solo Q4 (qualita storico 63-91%), un solo feed alternativo, set di terzi con IS ignoto, nessun controllo con ingressi casuali.
- **Nessun set e promosso ne in categoria B.** Decisione di Claudio: se trattare i risultati come informativi.

## 7. Prossimi passi possibili (non preparati)
1. Misurare lo spread reale di USOIL sul BCM (script `ABTG_SpreadLog`) per sapere dove cade il costo: decide se P19, P20, P21, X2 restano vivi.
2. R112: P24 e P19 (e P35) con chiusura del venerdi + hard SL su `USOILD_T` a-d e k, costo extra 1/2 spread; P24 e P35 hanno 107-122 posizioni nel weekend, quindi cambierebbero.
3. Correlazione con la flotta (oro e indici).
Nessun consiglio su taglie.
