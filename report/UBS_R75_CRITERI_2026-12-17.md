# UBS R75 - ORB Master (DAX, US500, USTEC) con l'OROLOGIO CORRETTO: criteri e previsioni scritti PRIMA (17/12/2026)

**Perche:** in R30 le finestre orarie dei 4 set ORB Master erano state tradotte male (spiegazione e prove in `DAX_R30_DIVERGENZA_SPIEGAZIONE_2026-12-17.md`: i loro ingressi su IC sono 08:00-09:29 CET, i nostri 09:00-10:29 CET). R75 rifa lo stesso test con l'orologio giusto. Nessun cancello e' cambiato rispetto a R30.

**Orologio:** i set sono scritti per un server tipo IC/FTMO (GMT+2 con ora solare USA, GMT+3 con ora legale USA = New York +7). Il BCM e GMT+1 fisso. Versione **A = tutti gli orari -1 h** (vale con ora solare USA), versione **B = -2 h** (vale con ora legale USA). Ogni versione gira su tutto il periodo; in analisi si tengono le operazioni della versione giusta per data d'ingresso (ora legale USA 2024: 10/03-03/11; 2025: 09/03-02/11; 2026: 08/03-01/11).

**Set (V9.8_5, parametri uguali a R30, solo finestre cambiate; `UBS_R75_SET.zip`, 8 file):** `DAXa_A/B` (DAX_M15_a, 09:00-10:30 originale), `DAXc_A/B` (DAX_M15_c), `US5c_A/B` (US500_M15_c, 15:30-17:00 originale), `UTEa_A/B` (USTEC_M15_a). Simboli: `D30EUR_T`, `SPXUSD_T`, `NASUSD_T`. Lotto 0,1, deposito 80.000 (come R30).
**Passate (16, `UBS_NOTTE/JOBS_R75.csv`):** per ogni set e versione 1 minuto 2024.01.01-2026.11.13 (dati dei cloni dal 26/09/2024) e tick reali 2025.01.01-2026.11.13.

## Cancelli (soglie invariate; sulle operazioni unite per data)
0. **Controllo dell'orologio (nuovo, diagnostico):** >= 95% degli ingressi dentro la finestra di IC: DAX tra 08:00 e 09:30 CET, USA tra 08:30 e 10:00 New York. Se fallisce, il test non e' valido.
1. >= 50 operazioni a tick 2025-26 e >= 100 a 1 minuto 2024-26.
2. PF tick >= 1,15; PF 1 minuto 2024-26 >= 1,20; rapporto PF tick / PF 1 minuto (stessa finestra 2025-26) >= 0,75.
3. DD equity a tick <= 1,5 x il DD a 1 minuto.
4. Candidato = tutti i cancelli. Un candidato resta da confermare (periodo corto 26 mesi, set di Wim con IS 2020-2023, nessun hold-out lungo: lo storico DAX e' solo FTMO GER40.cash, feed del tester non utilizzabile).

## Riferimenti esterni (non sono cancelli)
IC Markets (tick reali 2025-01..09): DAX_a PF 2,59 su 73 op, DAX_c 1,66 su 71; 2018-2025 per anno PF 1,55-2,10 (DAX_a). R30 (orologio sbagliato): DAX_a tick 1,07 (209 op), DAX_c 0,98, US500_c 0,82, USTEC_a 0,75.

## Previsioni (prima dei numeri)
P1 il controllo dell'orologio passa per tutti e 4 i set: 85%. P2 DAX_a tick 2025-01..09 con orologio giusto ha PF >= 2,0: 45%. P3 DAX_a supera il PF tick >= 1,15 su tutto 2025-01..2026-11: 45%. P4 DAX_c supera il PF tick >= 1,15: 35%. P5 almeno 1 dei 4 set supera tutti i cancelli: 45%. P6 DAX_a 2025-10..2026-11 resta sotto PF 1,0: 55%. P7 US500_c o USTEC_a raggiunge PF tick >= 1,0: 50%. P8 il PF tick di DAX_a con orologio giusto e' maggiore di quello di R30 (1,07): 70%. P9 rapporto tick/1 minuto >= 0,75 per il DAX: 80%.
Limiti attesi: 26 mesi, un solo regime; set ottimizzati da Wim su altri periodi/broker (su IC); i cloni BCM hanno spread BCM; contatore prove: famiglia ORB Master +8 set-versione (16 passate).
