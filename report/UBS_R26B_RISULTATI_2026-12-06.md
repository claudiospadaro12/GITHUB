# UBS R26b - plateau di C10 e C37 (EURUSD M15 VolBrk di Wim): RISULTATO (06/12/2026)

Zip `ANNO_ORO_GRADINI_UBSR26B_20261206_1423`, 48/48 passate valide (qualita 99-100%, tick reali nelle T). Parser `backtest_pipeline/ubs_r26b_parse.py`, dati `report/UBS_NOTTE/RISULTATI_R26B_2026-12-06.csv`. Cancelli e previsioni scritti prima: `UBS_R26B_CRITERI_2026-12-06.md` (soglie non modificate).

## Verdetto pre-registrato
- **C10: 1/6 varianti utilizzabili (solo N2) = NON promosso.**
- **C37: 3/6 (N2, N4, N5) = NON promosso (servono 4).** Famiglia R26 invariata: nessun set di Wim EURUSD VolBrk promosso.

| variante | A 2004-11 | B 2012-19 | C 2020-26 | T tick 2025-26 | esito |
|---|---|---|---|---|---|
| C10 N1 | 1,64 | 1,28 | 1,38 | **0,93** (27) | cade sul tick |
| C10 N2 | 1,60 | 1,31 | 1,30 | 1,26 (37) | **utilizzabile** |
| C10 N3 | 1,62 | 1,38 | 1,27 | **0,95** (45) | cade sul tick |
| C10 N4 | 1,92 | 1,27 | 1,18 | **0,79** (25) | cade sul tick |
| C10 N5 | 1,69 | 1,20 | 1,48 | **1,10** (34) | cade sul tick |
| C10 N6 | 1,52 | 1,21 | **1,13** | **0,84** (64) | cade su C e tick |
| C37 N1 | 3,41 | 1,33 | 1,28 | **0,52** (18) | cade sul tick |
| **C37 N2** | 1,67 | 1,23 | 1,24 | 1,16 (36) | **utilizzabile** |
| C37 N3 | 2,21 | 1,22 | 1,33 | **1,12** (28) | cade sul tick |
| **C37 N4** | 1,56 | 1,44 | 1,18 | 1,34 (26) | **utilizzabile** |
| **C37 N5** | 1,87 | 1,41 | 1,19 | 1,30 (31) | **utilizzabile** |
| C37 N6 | 1,72 | 1,37 | **1,14** | 1,18 (32) | cade su C (di 0,01) |
(Controlli R26: C10 1,79 / 1,27 / 1,48 / 1,32; C37 1,95 / 1,43 / 1,41 / 1,42.)

## Letture
- Il **tick 2025-26 e' il blocco che boccia**: 7 delle 8 varianti cadute lo hanno come motivo (C10 mediana tick 0,94 contro controllo 1,32; C37 mediana 1,17 contro 1,42). Nei blocchi storici le varianti reggono (A/B/C quasi sempre >= 1,15, mediane A 1,68 e C 1,25): l'edge dichiarato da Wim si riproduce nel passato ma **decade nel presente**, e C10 non lo regge piu.
- C37 e' piu robusto di C10 (3/6, tick mediano 1,17) ma resta sotto il cancello; N6 manca di un solo 0,01 (C 1,14).
- Ogni variante e' sensibile a +-20%: set fragili, non un plateau.
- Previsioni: P1 sbagliata (C10 1/6, C37 3/6, attesi >= 4/6); P2 giusta (tick = motivo di 7/8); P3 giusta (A mediana 1,68 > 1,50, C 1,25 < 1,40); P4 in parte (mediana sotto il controllo in 3 blocchi su 4; C10 B 1,275 contro 1,27); P5 giusta (varianti con PF < 1,0). Circa 3,5 su 5.
- Limiti: set di Wim ottimizzati su 2004-2026 (nessun blocco fuori campione); tick con 18-64 operazioni (rumore alto); EURUSD con stop virtuali e posizioni nel weekend, non Friday-safe.

## Stato
Nessun set EURUSD VolBrk di Wim promosso, nessun terzo giro con soglie cambiate (regola scritta). C10/C37 restano repliche del passato, non candidati. Non entrano in nessuna lista flotta/osservazione senza decisione di Claudio. Contatore campagna: R26b +48 passate.
