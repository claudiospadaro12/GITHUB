# Midas V6 con FINESTRA STAGIONALE (comportamento reale del sorgente su BCM) - criteri e previsioni scritti PRIMA (23/12/2026)

## Perche
La verifica del sorgente v5.10 (zip `MIDAS_5_Asia_verifica`, `Confronto_orari.csv`) mostra che l'EA calcola utc = ora server - (2 + 1 se estate europea), ma BCM e UTC+1 fisso. La finestra "Asia 00-04 UTC" dell'EA cade quindi, in UTC reale, alle **02:00-06:00 in estate europea e 01:00-05:00 in inverno** (11/18 ingressi del suo report fuori da 00-04 UTC reale). Il V6 del 23/12 usava 00-04 UTC reale: questa e la ripetizione con la finestra che l'EA applica davvero.

## Cosa cambia (UNA sola cosa)
`inwin` (barre M3 che aprono entro la finestra, ultima apertura = fine finestra - 3 minuti): UTC reale in [60, 297) minuti d'inverno, [120, 357) d'estate; estate = ora legale EUROPEA (ultima domenica di marzo - ultima domenica di ottobre, UTC 01:00), non quella USA. Tutto il resto identico a `mida_collega_v6.py` (oro FTMO M1 2017.07-2026.11, orologio FTMO -> UTC con ora legale USA, ciclo RICOSTRUITO [concordanza col vero 79-81%], costo 0,35 USD/oncia a giro, chiusura 16:00 NY, tetto stop 4 / minimo 0,5 USD scalati sul prezzo).
3 celle (V6a fedele; V6b ciclo cambiato entro 3 barre; V6c senza pila EMA): contatore prove Midas 109 -> 112.

## Cancelli (invariati)
G1 n IS+OOS >= 200 (altrimenti NON GIUDICABILE); G2 PF netto IS 2017.07-2022 >= 1,25 e OOS 2023-24 >= 1,15; G3 >= meta degli anni positivi; G4 controllo ingressi casuali a stato uguale, rango >= 95; G5 PF a costo x2 >= 1,10. HO 2025-26 solo riportato. In piu, riportato (non cancello): quanti dei suoi 18 ingressi (`Confronto_orari.csv`, ora server) cadono nella stessa barra M3 di un nostro ingresso V6a (+-1 barra), con tolleranza di +-3 minuti.

## Previsioni (probabilita che sia vero)
P1 La replica della sua finestra (11/02-17/12/2026, 3 luglio escluso) da 12-30 operazioni: 60%. P2 PF netto replicato >= 1,3: 35%. P3 V6a passa G2: 5%. P4 n IS+OOS >= 200: 80%. P5 PF netto IS V6a piu alto di quello con 00-04 (0,807): 50%. P6 PF lordo HO 2025-26 > 1,0: 55%. P7 rango casuale >= 95 in IS: 15%. P8 almeno 9 dei 18 ingressi suoi coincidono con un nostro ingresso: 40%.

## Limiti
Ciclo ricostruito (segno uguale al vero nel 79-81%); il suo preset e ricostruito dagli input del report, non provato in MT5; indicatori esterni (ciclo, supertrend) non rigiocati; 18 operazioni suo campione; nessun slippage.
