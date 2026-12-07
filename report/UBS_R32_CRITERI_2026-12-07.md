# UBS R32 - set NOSTRI di nas100_H1_L con chiusura del venerdi (07/12/2026): criteri e previsioni scritti PRIMA

**Perche:** la famiglia nas100_H1_L (USTEC H1, Nasdaq, set di Wim) e promossa in R31 (5/6) e passa il controllo con ingressi casuali (approssimato), ma il 15-19% delle operazioni attraversa il weekend e il set non ha ne hard SL ne chiusura del venerdi: per FTMO Standard non e utilizzabile cosi. R32 costruisce i set NOSTRI (provvisorio **Nas100L**, magic 985011/12/13, commento `Nas100L PROP/MEDIO/ALTO`; nome definitivo da scegliere PRIMA dell'uso) e misura cosa costa la chiusura del venerdi.

**Cosa cambia dal set originale (`NaL_N.set`):** solo magic, commento, `StartLots` v1 provvisorio 2,8 / 5,7 / 9,5 (DD obiettivo 3/6/10% su 80.000 da DD 84 USD a 0,1 lotti: 0,105%), `VirtualSL_Safety_Hardstop_dist` = 34500 punti (1,5 x Exit_stop 23000: protezione da disastro, NON stringe lo stop virtuale; lezione del Dow in R29 dove stop piu stretti peggioravano), `UseTradingTimeZones=true`, `KillOpen=true`, `FridayEnd` 20:30 server BCM (`FTMO/`: 21:30). Parametri di strategia invariati.

**Passate (7, `UBS_NOTTE/JOBS_R32.csv`, riga `RIGA_UBS_R32.txt`), deposito 80.000:** W = 1 minuto 2024.01.01-2026.11.13 su `NASUSD_T`: PROP_F, MEDIO_F, ALTO_F, MEDIO_H (solo hard SL), MEDIO_F21 (venerdi 21:30); T = tick reali 2025.01.01-2026.11.13: MEDIO_H e MEDIO_F. **Controlli = R31 non rifatti:** W 198 op PF 1,64 DD 84,24 USD; T 171 op PF 1,25 DD 84,72 USD, a 0,1 lotti.

## Cancelli (scritti prima, soglie invariate)
1. **Linearita e hard SL neutro:** MEDIO_H (W) = controllo x 57 sul netto e sul DD entro +-10%, PF entro +-0,05, operazioni entro +-3%. Se non vale (lotto che non scala, margine, ordini rifiutati) i lotti si correggono in v2 come per R23->R24.
2. **Chiusura del venerdi:** operazioni nel weekend = 0 salvo festivita (misura con la stessa definizione di R31: durata >= 2 giorni o uscita in settimana precedente); MEDIO_F: PF >= 0,80 x PF di MEDIO_H e operazioni >= 85%.
3. **DD su 80.000 (equity USD / 80.000):** PROP, MEDIO, ALTO tra 0,5x e 1,6x dell'obiettivo 3 / 6 / 10%, in ordine PROP < MEDIO < ALTO.
4. **Peggior giorno:** ALTO sotto il 5% e MEDIO sotto il 4% (limiti FTMO / Guardian).
5. **Tick MEDIO_F:** >= 50 operazioni, PF >= 1,15 e >= 0,75 x PF di MEDIO_H tick.
6. **Orario FTMO:** MEDIO_F21 vs MEDIO_F: PF e operazioni entro +-10% (se si, il set `FTMO/` vale con 21:30).

## Previsioni (prima dei numeri)
P1 hard SL neutro e linearita rispettata: 65%. P2 lotto reale = StartLots (non 0,8 x come il Dow, non scalato come K014): 55%. P3 la chiusura del venerdi costa piu del 10% di PF (PF_F / PF_H < 0,90): 60%. P4 weekend residui = 0 fuori dalle festivita: 80%. P5 DD MEDIO tra 0,5x e 1,6x: 65%. P6 peggior giorno ALTO >= 5%: 35%. P7 F21 ~ F20:30 (+-10%): 65%. P8 tick MEDIO_F passa i cancelli: 70%.

**Limiti attesi:** un solo edge (varianti di R31 non indipendenti), finestra 26 mesi con indici in rialzo, simulazione 1 minuto (il tick sul 2025-26 resta il riferimento), set di Wim, nessun feed FTMO (si provano gli orari equivalenti sul feed BCM; il simbolo FTMO e `US100.cash`, non verificato), correlazione mensile con DowCla fino a 0,64 (CORR_NAS100L_FLOTTA): non sommare Dow e Nasdaq senza simulare il giorno peggiore insieme. Nessun consiglio su taglie.
