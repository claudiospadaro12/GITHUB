# UBS R79: GinoLeoPro con KillPending=true (criteri e previsioni, scritti PRIMA del test, 19/12/2026)

**Perche:** sul conto reale 10105439 due pendenti di GinoLeoPro sono rimasti nel weekend. Il set aveva `KillPending=false` (ereditato dal GTP): il venerdi 20:30 chiude le posizioni (`KillOpen=true`) ma non cancella i pendenti. Corretto nel repo (una riga). Qui si misura nel tester che (a) il problema si riproduce con `false`, (b) sparisce con `true`, (c) la correzione non rovina i risultati.

## Passate (8, un tester alla volta, motore UBS 9.5, XAUUSD D1)
| job | set | finestra | deposito |
|---|---|---|---|
| MK0A / MK1A | GinoLeoPro MEDIO (R38) KP0 / KP1 | A 2013-01..2015-12, 1 minuto | 80.000 |
| MK0B / MK1B | idem | B 2020-01..2026-10, 1 minuto | 80.000 |
| MK0T / MK1T | idem | T tick reali 2025-01..2026-11-13 | 80.000 |
| RK0B / RK1B | GinoLeoPro REALE (lotto 0,02, set vivo) KP0 / KP1 | B 2020-01..2026-10, 1 minuto | 1.409 |

KP0 = set byte-identico a quello gia provato (R38 / R77, `KillPending=false`); KP1 = set attuale del repo (`KillPending=true`). Tra KP0 e KP1 cambia UNA riga (verificato col diff).

## Misure
Dal report: PF, operazioni, netto, DD equity, qualita; **pendenti vivi a cavallo di un sabato** (ordine con apertura prima del sabato e fine dopo; dalla tabella Ordini), quanti di questi si **riempiono** dopo il weekend; posizioni aperte a cavallo del sabato (come R78).

## Cancelli (affinati prima di vedere R79, dopo aver provato il parser sui report di R78 [ScalpTommy, KillPending=true]: restano pendenti nel weekend solo ai FESTIVI e in 2 venerdi del feed US30F_T con buchi; quindi si contano le DATE e i festivi si escludono)
Festivi esclusi dal conteggio: Venerdi Santo, Black Friday, 3-4 luglio, 19 giugno, dal 23 dicembre al 3 gennaio, 10/01/2025 (caso osservato in R78). Si conta il numero di sabati DISTINTI con almeno un pendente vivo (non festivi).
- **G0 controllo:** KP0 su M riproduce R38 (A 172 op PF 1,85; B 348 / 2,08; T 82 / 2,43): operazioni +-3%, PF +-0,03.
- **G1 meccanismo:** KP0 ha >= 10 sabati non festivi con pendenti vivi in ognuna delle 4 finestre (A, B, T, RK0B).
- **G2 correzione:** KP1 ha <= 2 sabati non festivi con pendenti vivi per finestra (con le date elencate) e almeno 80% in meno di KP0.
- **G3 posizioni:** KP1 ha 0 posizioni a cavallo del weekend non festive.
- **G4 nessun danno:** KP1 contro KP0 su ogni coppia: operazioni >= 90%, PF >= KP0 - 0,10, netto >= 85%, DD <= 1,15x.
Esito: correzione CONFERMATA se G0-G3 passano; SENZA COSTO se passa anche G4 (altrimenti si riporta il costo e decide Claudio). Nessuna soglia modificata dopo i risultati.

## Previsioni (probabilita scritte prima)
- P1 KP0 riproduce R38 in tutte e 3 le finestre (G0): 90%
- P2 KP0 ha >= 10 sabati non festivi con pendenti vivi in tutte e 4 le finestre (G1): 85%
- P3 KP1 rispetta G2 (<= 2 sabati non festivi per finestra) in tutte e 4: 75%
- P4 KP1 mantiene >= 90% delle operazioni in tutte e 4 le coppie: 65%
- P5 KP1 PF entro +-0,10 da KP0 in tutte e 4 le coppie: 45%
- P6 KP1 netto >= 90% di KP0 in tutte e 4 le coppie: 50%
- P7 almeno 1 pendente non festivo vivo nel weekend si riempie dopo il weekend in KP0 nella finestra B: 55%

## Limiti
Il tester non conosce i gap reali del broker; 1 minuto non e tick (T serve a questo); finestra REALE solo 2020-26 (oro in rialzo); un solo set. Se KP0 non mostra il problema, la causa dei pendenti del reale e un'altra (es. fuso orario delle finestre) e si riapre. Contatore prove: +8.
