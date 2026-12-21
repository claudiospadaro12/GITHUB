# Midas V6 con finestra stagionale (02-06 UTC estate EU / 01-05 inverno) - RISULTATI (23/12/2026)
Criteri e previsioni scritti prima: `MIDA_COLLEGA_V6S_CRITERI_2026-12-23.md`. Script `backtest_runner/simulatore/mida_collega_v6s.py`, dati completi `MIDA_COLLEGA_V6S_RISULTATI_2026-12-23.txt`. Oro FTMO M1 2017.07-2026.11, ciclo RICOSTRUITO, costo 0,35 USD/oncia, cambia solo la finestra d'ingresso.

## Esito: 0 candidate (G2 fallito), contatore prove Midas 112
| Cella | IS 2017-22 netto (lordo) | OOS 2023-24 netto (lordo) | HO 2025-26 netto (lordo) | anni + | replica sua finestra netto (lordo) |
|---|---|---|---|---|---|
| V6a fedele | 0,772 (1,058), n 389 | 0,662 (0,916), n 174 | 0,816 (1,072), n 72 | 2/10 | **n 17**, PF 0,954 (1,21) |
| V6b ciclo <= 3 barre | 0,799 (1,09), n 505 | 0,628 (0,868), n 226 | 1,134 (1,448), n 86 | 2/10 | n 25, PF 1,879 (2,29) |
| V6c senza pila EMA | 0,756 (1,041) | 0,671 (0,929) | 0,700 (0,931) | 2/10 | n 17, PF 0,954 |

Gate V6a: G1 ok (n 563); G2 NO (IS 0,772 contro 1,25, OOS 0,662 contro 1,15); G3 NO (2 anni su 10); G4 IS rango 87 (NO), OOS 98; G5 x2 PF 0,556 (NO). Con costo 0,20 PF IS 0,884.

## Cosa cambia rispetto alla finestra 00-04 UTC (V6: IS 0,807, replica 8 operazioni PF 0,70)
- **La replica della sua finestra passa da 8 a 17 operazioni (lei ne ha 18)** e 11 dei suoi 18 ingressi cadono entro 3 minuti da un nostro ingresso V6a: la finestra stagionale e quella giusta.
- PF netto della replica V6a 0,954 (lordo 1,21), contro il suo 1,72: il divario resta, con 17 operazioni e costi diversi (il suo costo 0,04 USD/oncia contro i miei 0,35: a costo intermedio il PF starebbe fra 0,95 e 1,21, non misurato).
- Su 2017-2026 non cambia niente: IS 0,772, OOS 0,662, lordo IS 1,058 (nessun vantaggio lordo), nessun anno costante (2019 1,29, 2026 1,10 isolati). Nell'OOS il rango casuale e 98 ma con PF 0,66: l'ingresso batte il caso solo perche il caso e peggio (0,55).
- V6b (ciclo girato entro 3 barre invece di 2) replica 25 operazioni PF 1,88 e HO 1,13, ma IS 0,80 e OOS 0,63: variante non fedele, non selezionabile sulla replica.

## Previsioni (6 su 8 giuste)
P1 replica 12-30 operazioni 60%: 17 -> giusta. P2 PF replicato >= 1,3 35%: 0,95 -> giusta. P3 passa G2 5%: no -> giusta. P4 n >= 200 80%: 563 -> giusta. P5 IS piu alto di 0,807 50%: 0,772 -> sbagliata. P6 lordo HO > 1,0 55%: 1,072 -> giusta. P7 rango IS >= 95 15%: 87 -> giusta. P8 >= 9/18 ingressi coincidenti 40%: 11 -> sbagliata.

## Limiti
Ciclo ricostruito (segno uguale al vero nel 79-81%); preset della collega ricostruito dagli input del report e non provato in MT5; indicatori esterni non rigiocati (per un confronto fedele serve il suo EA nel tester con i suoi indicatori); nessun slippage; 18 operazioni suo campione.
