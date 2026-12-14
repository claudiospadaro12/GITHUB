# UBS R62 — ScalpTommy PROP/MEDIO/ALTO nel tester: criteri e previsioni (scritti PRIMA, 14/12/2026)

Set: US30_1H_Scalp_D (Sander) variante V5 di R61, nome ScalpTommy, magic 994011/12/13. `UBS_R62_SET.zip` (5 file, generatore `gen_set_scalptommy_r62.py`): `PROP_F`, `MEDIO_F`, `ALTO_F` = i set consegnati in `forward_demo/SCALPTOMMY_SET` (StartLots 2,7 / 5,4 / 9,0, venerdi 20:30 + KillOpen, hard SL 3395); `MEDIO_H` = MEDIO solo con hard SL (senza venerdi); `MEDIO_N` = MEDIO senza hard SL e senza venerdi (= V5 di R61 a 5,4 lotti).
Passate: 5 set x 3 finestre = 15, deposito 80.000, lotti dei set (nessun override di StartLots; la riga forza solo Risk=0 e il simbolo): W1 `US30F_T` 1 minuto 2020-01..2023-12, W2 `US30F_T` 1 minuto 2024-01..2026-11-20, T tick reali `U30USD_T` 2025-01..2026-11-13. Stima 2-3 ore. Riferimento R61 (V5 a 0,1 lotti, deposito 100.000): W1 646 op PF 1,29 DD equity 75,92; W2 447 op PF 1,43 DD 73,45; T 279 op PF 1,39 DD 88,82; peggior giorno chiuso -10,3 / -9,9 / -10,8.

## Cancelli
1. **Riproduzione:** MEDIO_N = R61 V5: operazioni entro +-3%, PF entro +-0,03 in tutte e 3 le finestre.
2. **Lotto:** tutti gli ingressi dei set a lotto fisso = StartLots (2,7 / 5,4 / 9,0).
3. **Hard SL neutro:** MEDIO_H contro MEDIO_N: operazioni entro +-1%, PF entro +-0,03 in tutte e 3.
4. **Venerdi:** MEDIO_F contro MEDIO_H: operazioni >= 95%, PF >= 0,90x, netto >= 85%; posizioni attraversanti il weekend (aperte a cavallo del sabato) <= 2 per passata (solo festivi) in MEDIO_F.
5. **DD su 80.000** (equity, USD/80.000) PROP/MEDIO/ALTO F: 0,7-1,3x l'obiettivo 3 / 6 / 10% in tutte e 3 le finestre; ordine PROP < MEDIO < ALTO; netto MEDIO/PROP = 2,0 +-10% e ALTO/MEDIO = 1,67 +-10% (linearita).
6. **Peggior giorno chiuso:** ALTO <= 3%, MEDIO <= 2% su 80.000, in tutte le finestre.
7. **Tick:** PF MEDIO_F e ALTO_F >= 1,15 con >= 200 operazioni; rapporto tick/1 minuto sulla finestra 2025-26 solo riportato.
Se un cancello cade: lo dico, non si cambiano soglie; i lotti v2 si ricalcolano solo con una nuova riga.

## Previsioni (probabilita scritte prima)
P1 15/15 valide: 85%. P2 MEDIO_N riproduce R61: 80%. P3 lotto = StartLots ovunque: 85%. P4 hard SL neutro (cancello 3): 70%. P5 venerdi neutro, PF F entro +-0,05 da H e operazioni >= 97%: 75%. P6 weekend <= 2 in tutti i MEDIO_F: 70%; in MEDIO_H/N almeno 3 per passata a 1 minuto: 65%. P7 DD 0,7-1,3x in tutti i 9 casi F: 80%. P8 peggior giorno ALTO <= 3%: 85%. P9 linearita del netto +-10% in tutte le finestre: 80%. P10 PF tick MEDIO_F >= 1,25: 65%. P11 tutti i cancelli 1-7 passati: 45%.
Limiti dichiarati: set di terzi, V5 scelta dopo i risultati di R61; 9-22% di operazioni sotto i 2 minuti; il tester non misura slippage ne richieste/giorno; il simbolo provato ha punto 0,01 (come US30.cash); la versione FTMO (21:30) non e provata sul feed FTMO.
