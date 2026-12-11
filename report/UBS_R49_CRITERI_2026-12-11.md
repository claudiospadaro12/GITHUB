# UBS R49 - ZoeNikkey (JP225 C15 nostro) nel tester con venerdi e hard SL (11/12/2026): criteri e previsioni scritti PRIMA

**Perche:** i set `ZoeNikkey_{PROP,MEDIO,ALTO}` (magic 986011-13, StartLots 7,3 / 14,6 / 24,4, venerdi 20:30 BCM, hard SL) non sono mai stati provati nel tester con questi valori. Il 11/12 ho scoperto che lo stop reale e l'**1,21% del prezzo** (472 punti-indice a 39.000, 805 a 66.000) e che l'hard SL 60000 era 60.000 punti-indice su BCM (point 1,0) e solo 600 su FTMO (point 0,01): corretto in 1200 (BCM) / 120000 (FTMO). **L'unita del parametro non e verificata**: R49 la misura con tre set di prova.

**Passate (12, `UBS_NOTTE/JOBS_R49.csv`, 225JPY H1, deposito 80.000, 2024.01.01-2026.11.13; A = 1 minuto, T = tick reali dal 2025.01.01; storico nativo BCM dal 26/09/2024):**
- PROP / MEDIO / ALTO = i set veri (venerdi 20:30 + KillOpen + hard SL 1200): 6 passate.
- N / H12 / H60 = MEDIO (14,6) **senza venerdi** (come l'originale: FridayEnd 23:59, KillOpen false) con hard SL 0 / 1200 / 60000: 6 passate.

**Riferimenti (R48, controllo C15 a StartLots 1, nessun hard SL, senza venerdi):** A PF 1,25 / 246 op, netto +335, DD 325 (0,41% di 80.000), peggior giorno -0,06%, 20-23 posizioni a cavallo del weekend; T PF 1,32 / 218 op, DD 214 (0,27%). Il lotto reale scala col prezzo (0,4-1,0 a StartLots 1).

## Cancelli (soglie scritte prima)
1. **N riproduce R48:** operazioni entro +-3% e PF entro +-0,03 (A 246, 1,25; T 218, 1,32). Se non riproduce, nessun altro cancello si legge.
2. **Hard SL neutro:** H12 e H60 contro N: operazioni e PF identici entro 1% (come DowCla in R29). Se H60 differisce da N, il parametro non e in punti del simbolo (e in unita di 0,01 di prezzo): allora l'1200 BCM taglierebbe i trade e i set vanno rifatti.
3. **DD su 80.000 (equity / 80.000) con venerdi:** A PROP / MEDIO / ALTO fra 0,8x e 1,2x di 3 / 6 / 10%; T fra 0,5x e 1,2x (finestra piu corta); ordine PROP < MEDIO < ALTO.
4. **PF con venerdi (MEDIO) contro N:** entro +-0,15, operazioni >= 90% di N; PF >= 1,15 in A e T per tutti e tre i profili.
5. **Weekend:** posizioni a cavallo del sabato <= 2 per passata e solo festivita (volume aperto, misura R33); N ne ha 20-23 (atteso).
6. **Peggior giorno chiuso:** ALTO < 4,0%, MEDIO < 3,0% (flottante escluso).

## Previsioni (prima dei numeri; <50% che e avvenuto = sbagliata)
P1 N riproduce R48 (G1) in A e T: 70%. P2 H12 e H60 identici a N (G2): 55%. P3 H60 differisce da N: 30%. P4 H12 differisce da N: 20%. P5 DD A dei tre profili in 0,8x-1,2x: 50%. P6 DD T dei tre in 0,5x-1,2x: 60%. P7 PF MEDIO con venerdi entro +-0,15 da N in A: 70%. P8 weekend <= 2 in tutte le 6 passate con venerdi: 75%. P9 peggior giorno ALTO < 4,0%: 90%. P10 tutti e tre i profili con PF >= 1,15 in A e T: 55%.

## Limiti
Set di Ba Sa in gran parte in campione (IS 2021-25), 26 mesi con Nikkei in forte rialzo (da 39.000 a 66.000), un solo edge (C15 = C11 stesso motore), il lotto scala col prezzo (il DD per lotto non e stabile), il tester BCM non prova il feed FTMO (`JP225.cash`: contratto e valore per punto uguali al BCM, point 0,01 contro 1,0). Superata R49 restano: valore per punto a mercato aperto su FTMO, magic 986011-13 in FestiviGuard, demo forward. Nessun consiglio su taglie.
