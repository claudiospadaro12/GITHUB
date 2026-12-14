# R61: varianti NOSTRE dei 3 set Dow di Sander passati in R60 (criteri e previsioni scritti PRIMA, 14/12/2026)

**Origine:** R60 ha dato 3 Dow su 3 passati (US30_1H_Scalp_A, US30_1H_Scalp_D, UBS_US30_Daily_H_P006). Per ciascuno: 6 varianti congiunte +-20% (seed 20261214+indice, 10 parametri del motore S/R, almeno 5 cambiati, clampate al campo [start, stop] del set). Lista in `report/UBS_NOTTE/R61_VARIANTI_2026-12-14.csv`, passate in `JOBS_R61.csv`.

**Disegno: 54 passate** (3 set x 6 varianti x 3 finestre), 0,1 lotti, deposito 100.000, motore UBS 9.5: W1 `US30F_T` 1 minuto 2020-01..2023-12; W2 `US30F_T` 1 minuto 2024-01..2026-11-20; T tick reali `U30USD_T` 2025-01..2026-11-13. **Controlli = valori di R60 (non rifatti):** Scalp_A W1 1,21/237 op, W2 1,31, T 1,19/118; Scalp_D W1 1,26/750, W2 1,40, T 1,30/345; Daily_H W1 1,28/301, W2 1,36, T 1,21/165.

**Cancelli (variante utilizzabile, tutti insieme):** W1 PF >= 1,15 con >= 60 op (>= 30 Daily_H); W2 PF >= 1,15; T PF >= 1,15 con >= 30 op (>= 15 Daily_H) e T >= 0,75 x PF T del controllo (0,89 / 0,98 / 0,91). **Set promosso se >= 4 varianti su 6 utilizzabili.** Soglie NON abbassate. Non misura l'unicita (ingressi in comune 80-99% attesi) ma la robusta' del set a +-20%; non rende i trade diversi per la prop.

**Previsioni (scritte prima; lettura: <50% avvenuto = sbagliata, >=50% non avvenuto = sbagliata):**
- P1 tutte le 54 passate partono e restituiscono report: 85%.
- P2 Scalp_D promosso (>= 4/6): 45%.
- P3 Scalp_A promosso: 30%.
- P4 Daily_H promosso: 30% (pochi trade, 301 in 4 anni, T 165).
- P5 almeno un set promosso: 60%.
- P6 la mediana del PF W1 delle varianti e sotto il controllo in almeno 2 set su 3: 65%.
- P7 almeno una variante ha PF T sopra il controllo T: 80%.
- P8 nessuna variante supera W1 1,50 con >= 60 op: 70%.

**Limiti:** set di terzi, IS non noto; W1 e dati FTMO importati; T = 23 mesi; stesso mercato di DowCla (correlazione ancora da misurare); i set non sono Friday-safe ne hanno hard SL (da fare per i promossi, con nome di Claudio PRIMA dell'uso). Tick solo 2025-26 con Dow in rialzo. Contatore prove Dow Sander: R60 16 + R61 54.
