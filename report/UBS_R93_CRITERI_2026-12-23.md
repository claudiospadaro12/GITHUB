# R93: varianti NOSTRE di UBS-US30-D1-IU03_Short-1 (criteri e previsioni scritti PRIMA, 23/12/2026)

**Origine:** R92 (`UBS_R92_RISULTATI_2026-12-23.md`): `UBS-US30-D1-IU03_Short-1` (Till, D1, solo short) e l'unico dei 8 Dow che passa i cancelli (W1 1,49/90 op, W2 1,41/61, tick 6,01/32 op, T/T1 0,92). Resta un candidato debole (netto tick +141 su 100.000 a 0,1 lotti, 88% vincenti con target piccoli, senza i 3 migliori PF tick 3,78, 2024 negativo). Correlazione con la flotta gia misurata sui report (`CORR_IU03_2026-12-23.md`): scorrelato da DowCla (mensile 0,04 su 2020-26, 0,09 tick), NasLory (mensile -0,22/-0,26, settimanale 0,05-0,08), ScalpTommy 0,03/0,06; unica correlazione apprezzabile con Daily_H di Sander (0,21 mensile / 0,31 settimanale, stessa famiglia D1).

**Disegno: 24 passate** (6 varianti x 4 finestre), 0,1 lotti, deposito 100.000, motore UBS 9.5, stesso `UBS_R92_SET.zip` gia sul Desktop (nessun file nuovo). Varianti congiunte +-20% (seed 20261223) sui 10 parametri del motore S/R (stessa lista di R61/R57), clampate al campo [start, stop] del set, almeno 5 parametri cambiati: `report/UBS_NOTTE/R93_VARIANTI_2026-12-23.csv`, passate `JOBS_R93.csv`. Limite dichiarato: `ST1_HL_strength_L` (campo 1-2, valore 1) e `Exit_limit` (valore 14000 = minimo del campo) non possono scendere, quindi l'esplorazione e asimmetrica; alcune variazioni sono minime (es. TrailSL_size +0,5%). Finestre come R92: W1 `US30F_T` 1 minuto 2020-01..2023-12; W2 `US30F_T` 1 minuto 2024-01..2026-11-20; T tick reali `U30USD_T` 2025-01..2026-11-13; T1 stessa finestra a 1 minuto. **Controlli = valori di R92 (non rifatti):** W1 1,49/90 op; W2 1,41/61; T 6,01/32; T1 6,51/32.

**Cancelli (variante utilizzabile, tutti insieme):** (1) W1 PF >= 1,15 con >= 30 op; (2) W2 PF >= 1,15; (3) T PF >= 1,15 con >= 15 op; (4) T/T1 >= 0,75. **Deviazione dichiarata PRIMA di vedere i risultati: il cancello relativo "T >= 0,75 x PF del controllo" delle serie R31/R57/R61 NON si applica** perche il controllo (6,01) poggia su 32 operazioni con 4 perdenti: 0,75 x 6,01 = 4,5 renderebbe il cancello una misura di rumore, non di robustezza. Set promosso (famiglia robusta a +-20%) se >= 4 varianti su 6 utilizzabili. Soglie assolute NON abbassate. Informativi: PF senza i 3 migliori, quota a cavallo del sabato, anni positivi, ingressi in comune col controllo (entro 5 minuti, W1 e W2).

**Previsioni (scritte prima; lettura: <50% avvenuto = sbagliata, >=50% non avvenuto = sbagliata):**
- P1 tutte le 24 passate partono e restituiscono report: 85%.
- P2 famiglia promossa (>= 4/6 varianti utilizzabili): 40%.
- P3 la mediana del PF T delle varianti e sotto il controllo (6,01): 90%.
- P4 almeno una variante ha PF T < 1,15: 50%.
- P5 la mediana del PF W1 delle varianti e sotto il controllo (1,49): 60%.
- P6 almeno 4 varianti su 6 hanno un numero di operazioni W1 entro +-30% del controllo (63-117): 60%.
- P7 la mediana degli ingressi in comune col controllo (W1, entro 5 minuti) e >= 70%: 65%.
- P8 nessuna variante supera W1 1,80: 65%.

**Limiti:** set di terzi, IS non noto; tick = 32 operazioni e 23 mesi con indici USA in rialzo; solo short; durata mediana di circa 35 minuti con 25-28% sotto 2 minuti (non verificato il motivo); nessuna chiusura del venerdi ne hard SL (da fare per un eventuale set nostro: 1-3% a cavallo del sabato); le varianti non rendono i trade unici (ingressi comuni attesi 80-99%). Contatore prove Dow: R92 32 + R93 24. Passare = candidato per set PROP/MEDIO/ALTO nostri con nome di Claudio prima dell'uso, NON promozione.
